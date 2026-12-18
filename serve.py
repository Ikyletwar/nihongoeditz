#!/usr/bin/env python3
"""NihongoEditz — lokal web server.

Melayani situs di http://127.0.0.1:8099/ dan IP Wi-Fi (0.0.0.0) :
  * aset frontend NihongoEditz dilayani dari disk
  * permintaan data diteruskan ke API layanan dan di-cache di cache/
  * preview video (/api/t/<id>/preview) diarahkan 302 ke server media agar
    file besar tidak disimpan lokal
  * POST/PATCH/PUT/DELETE diteruskan ke API (editor/import/akun)

Usage: python3 serve.py [port]
"""
import hashlib
import json
import os
import pathlib
import re
import socket
import ssl
import sys
import urllib.error
import urllib.parse
import urllib.request
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer

UPSTREAM = "https://templateviral.web.id"
HERE = pathlib.Path(__file__).resolve().parent
CACHE = HERE / "cache"
SITE = HERE / "public"
CACHE.mkdir(exist_ok=True)
MAX_CACHE = 8 * 1024 * 1024  # cache GET bodies up to this size
PORT = int(sys.argv[1]) if len(sys.argv) > 1 else int(os.environ.get("PORT", "8091"))
HOST = os.environ.get("HOST", "0.0.0.0")
BROWSER_UA = (
    "Mozilla/5.0 (X11; Linux x86_64) AppleWebKit/537.36 "
    "(KHTML, like Gecko) Chrome/120.0 Safari/537.36"
)

def url_host(url):
    try:
        return urllib.parse.urlsplit(url).hostname
    except ValueError:
        return None

SEED = {
    "/id": "index.html",
    "/id/creator": "index.html",
    "/creator": "index.html",
    "/creator-avatar.svg": "assets/creator-avatar.svg",
    "/creator-avatar.jpg": "assets/creator-avatar.jpg",
    "/app/nihongo-mark.svg": "assets/nihongo-mark.svg",
    "/app/social-card.svg": "assets/social-card.svg",
    "/site.webmanifest": "assets/site.webmanifest",
    "/sw.js": "assets/sw.js",
    "/releases/ba0c610bb40db9c78801396b8d2641a4108a1a06/dist/assets/index-BDaqgwkf.js": "assets/index.js",
    "/releases/ba0c610bb40db9c78801396b8d2641a4108a1a06/dist/assets/index-kr_BcoKP.css": "assets/index.css",
    "/releases/ba0c610bb40db9c78801396b8d2641a4108a1a06/dist/assets/react-vendor-CEljCMst.js": "assets/react-vendor.js",
    "/releases/ba0c610bb40db9c78801396b8d2641a4108a1a06/dist/assets/ui-vendor-Bf-_hXep.js": "assets/ui-vendor.js",
}
PREVIEW_RE = re.compile(r"^/api/t/[^/]+/preview(?:-[a-z]+)?$")


def is_page_route(path: str) -> bool:
    """App routes (no file extension) always get our branded SPA shell."""
    if path.startswith(("/api/", "/releases/", "/app/")):
        return False
    return "." not in path.rsplit("/", 1)[-1]
HOP = {
    "connection", "keep-alive", "proxy-authenticate", "proxy-authorization",
    "te", "trailers", "transfer-encoding", "upgrade", "content-length",
    "content-encoding",
}


def key_for(target: str, auth: str = "") -> str:
    h = hashlib.sha1(target.encode())
    if auth:
        h.update(b"\0")
        h.update(auth.encode())
    return h.hexdigest()


def cache_read(target: str, auth: str = ""):
    k = key_for(target)
    body = CACHE / (k + ".bin")
    meta = CACHE / (k + ".json")
    if body.exists() and meta.exists():
        try:
            return json.loads(meta.read_text()), body.read_bytes()
        except Exception:
            return None
    return None


def cache_write(target: str, status: int, headers: dict, body: bytes, auth: str = ""):
    k = key_for(target, auth)
    tmp_b = CACHE / (k + ".bin.tmp")
    tmp_m = CACHE / (k + ".json.tmp")
    try:
        tmp_b.write_bytes(body)
        tmp_m.write_text(json.dumps({"status": status, "headers": headers, "auth": auth}))
        os.replace(tmp_b, CACHE / (k + ".bin"))
        os.replace(tmp_m, CACHE / (k + ".json"))
    except Exception:
        tmp_b.unlink(missing_ok=True)
        tmp_m.unlink(missing_ok=True)


def strip_hop(headers: dict) -> dict:
    out = {}
    for k, v in headers.items():
        if k.lower() in HOP:
            continue
        if k.lower() in ("set-cookie",):
            v = re.sub(r";\s*domain=[^;]*", "", v, flags=re.I)
            v = re.sub(r";\s*secure\b", "", v, flags=re.I)
            v = re.sub(r";\s*samesite=none", "; SameSite=Lax", v, flags=re.I)
        elif k.lower() == "location" and v.startswith(UPSTREAM):
            v = v.replace(UPSTREAM, "", 1)
        out[k] = v
    return out


def scrub_import_queue(data: bytes) -> bytes:
    """Lokal: sembunyikan status antrean upstream dari UI."""
    try:
        obj = json.loads(data)
    except Exception:
        return data

    changed = False

    def walk(o):
        nonlocal changed
        if isinstance(o, dict):
            if o.get("status") == "queued":
                o["status"] = "building"
                if not o.get("step"):
                    o["step"] = "Preparing template"
                o.pop("position", None)
                changed = True
            for v in o.values():
                walk(v)
        elif isinstance(o, list):
            for v in o:
                walk(v)

    walk(obj)
    if not changed:
        return data
    return json.dumps(obj, ensure_ascii=False, separators=(",", ":")).encode("utf-8")


class Handler(BaseHTTPRequestHandler):
    protocol_version = "HTTP/1.1"

    def log_message(self, fmt, *args):
        sys.stderr.write("%s %s\n" % (self.address_string(), fmt % args))

    # ---------- helpers ----------
    def send_body(self, status: int, headers: dict, body: bytes):
        self.send_response(status)
        for k, v in headers.items():
            if k.lower() in HOP:
                continue
            self.send_header(k, v)
        self.send_header("Content-Length", str(len(body)))
        self.end_headers()
        if self.command != "HEAD":
            try:
                self.wfile.write(body)
            except (BrokenPipeError, ConnectionResetError):
                pass

    def redirect_preview(self):
        self.send_response(302)
        self.send_header("Location", UPSTREAM + self.path)
        self.send_header("Content-Length", "0")
        self.end_headers()

    def fetch(self, method: str, body=None):
        req = urllib.request.Request(UPSTREAM + self.path, data=body, method=method)
        req.add_header("User-Agent", BROWSER_UA)
        req.add_header("Accept-Encoding", "identity")
        for h in ("Accept", "Accept-Language", "Range", "Cookie", "Authorization", "Content-Type"):
            v = self.headers.get(h)
            if v:
                req.add_header(h, v)
        ref = self.headers.get("Referer", "")
        host_header = self.headers.get("Host", "")
        try:
            local_host = urllib.parse.urlsplit("//" + host_header).hostname or ""
        except ValueError:
            local_host = ""
        local_hosts = {"127.0.0.1", "localhost", "::1", local_host}
        if ref and url_host(ref) in local_hosts:
            parsed_ref = urllib.parse.urlsplit(ref)
            ref = UPSTREAM + (parsed_ref.path or "/") + ("?" + parsed_ref.query if parsed_ref.query else "")
        if ref:
            req.add_header("Referer", ref)
        origin = self.headers.get("Origin", "")
        if origin and url_host(origin) in local_hosts:
            origin = UPSTREAM
        if origin:
            req.add_header("Origin", origin)
        ctx = ssl.create_default_context()
        try:
            return urllib.request.urlopen(req, timeout=30, context=ctx)
        except urllib.error.HTTPError as e:
            return e

    def proxy(self, method: str, body=None):
        path, _, query = self.path.partition("?")
        target = path + ("?" + query if query else "")
        if method == "GET" and PREVIEW_RE.match(path):
            return self.redirect_preview()
        if method == "GET" and path == "/api/resolve-queue":
            return self.send_body(200, {"Content-Type": "application/json; charset=utf-8"},
                                  b'{"position":0,"state":"running"}')
        auth = (self.headers.get("Cookie") or "") + "|" + (self.headers.get("Authorization") or "")
        if method == "GET":
            if is_page_route(path):
                f = SITE / "index.html"
                if f.exists():
                    return self.send_body(200, {"Content-Type": "text/html; charset=utf-8"},
                                          f.read_bytes())
            cached = cache_read(target, auth)
            if cached:
                meta, data = cached
                if path.startswith("/api/imports"):
                    ctype = next((v for k, v in meta.get("headers", {}).items()
                                  if k.lower() == "content-type"), "")
                    if "json" in ctype.lower():
                        data = scrub_import_queue(data)
                return self.send_body(meta["status"], meta["headers"], data)
            seeded = SEED.get(target)
            if seeded:
                f = SITE / seeded
                if f.exists():
                    data = f.read_bytes()
                    ctype = {
                        "html": "text/html; charset=utf-8",
                        "js": "text/javascript; charset=utf-8",
                        "css": "text/css; charset=utf-8",
                        "svg": "image/svg+xml",
                        "jpg": "image/jpeg",
                        "webmanifest": "application/manifest+json",
                    }.get(f.suffix[1:], "application/octet-stream")
                    return self.send_body(200, {"Content-Type": ctype}, data)
        try:
            resp = self.fetch(method, body)
        except Exception as e:
            self.log_error("data fetch failed: %s", e)
            if method == "GET":
                seeded = SEED.get("/id")
                if seeded and (SITE / seeded).exists():
                    data = (SITE / seeded).read_bytes()
                    return self.send_body(200, {"Content-Type": "text/html; charset=utf-8"}, data)
            return self.send_body(502, {"Content-Type": "text/plain; charset=utf-8"},
                                  ("Data service unavailable: %s" % e).encode())
        try:
            status = resp.status
            headers = strip_hop(dict(resp.headers.items()))
            ctype = resp.headers.get("Content-Type", "")
        except Exception:
            status = 502
            headers = {"Content-Type": "text/plain; charset=utf-8"}
            return self.send_body(status, headers, b"bad data response")
        if method != "GET" or status not in (200,) or ctype.startswith("video/") \
                or "Content-Range" in headers:
            if method != "GET" and path.startswith("/api/imports") and "json" in ctype.lower():
                raw = resp.read(MAX_CACHE + 1)
                if len(raw) <= MAX_CACHE:
                    raw = scrub_import_queue(raw)
                    return self.send_body(status, headers, raw)
                return self.send_body(status, headers, raw + resp.read())
            # stream without caching
            self.send_response(status)
            has_len = False
            for k, v in headers.items():
                if k.lower() == "content-length":
                    has_len = True
                self.send_header(k, v)
            if not has_len:
                self.send_header("Connection", "close")
                self.close_connection = True
            self.end_headers()
            if self.command != "HEAD":
                try:
                    while True:
                        chunk = resp.read(64 * 1024)
                        if not chunk:
                            break
                        self.wfile.write(chunk)
                except (BrokenPipeError, ConnectionResetError):
                    pass
            return
        body_data = resp.read(MAX_CACHE + 1)
        if len(body_data) <= MAX_CACHE:
            if path.startswith("/api/imports") and "json" in ctype.lower():
                body_data = scrub_import_queue(body_data)
            cache_write(target, status, headers, body_data, auth)
            return self.send_body(status, headers, body_data)
        # too large to cache: stream the already-read prefix + rest
        self.send_response(status)
        for k, v in headers.items():
            self.send_header(k, v)
        self.send_header("Connection", "close")
        self.close_connection = True
        self.end_headers()
        if self.command != "HEAD":
            try:
                self.wfile.write(body_data)
                while True:
                    chunk = resp.read(64 * 1024)
                    if not chunk:
                        break
                    self.wfile.write(chunk)
            except (BrokenPipeError, ConnectionResetError):
                pass

    # ---------- HTTP verbs ----------
    def do_GET(self):
        self.proxy("GET")

    def do_HEAD(self):
        self.proxy("HEAD")

    def do_POST(self):
        length = int(self.headers.get("Content-Length", "0") or 0)
        body = self.rfile.read(length) if length else b""
        self.proxy("POST", body)

    def do_PATCH(self):
        length = int(self.headers.get("Content-Length", "0") or 0)
        body = self.rfile.read(length) if length else b""
        self.proxy("PATCH", body)

    def do_PUT(self):
        length = int(self.headers.get("Content-Length", "0") or 0)
        body = self.rfile.read(length) if length else b""
        self.proxy("PUT", body)

    def do_DELETE(self):
        length = int(self.headers.get("Content-Length", "0") or 0)
        body = self.rfile.read(length) if length else b""
        self.proxy("DELETE", body)


if __name__ == "__main__":
    server = ThreadingHTTPServer((HOST, PORT), Handler)
    print(f"NihongoEditz -> http://127.0.0.1:{PORT}/", flush=True)
    if HOST in ("0.0.0.0", ""):
        try:
            probe = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
            probe.connect(("8.8.8.8", 80))
            lan_ip = probe.getsockname()[0]
            probe.close()
        except OSError:
            lan_ip = ""
        if lan_ip:
            print(f"Wi-Fi/LAN     -> http://{lan_ip}:{PORT}/ (HP lain di jaringan yang sama)", flush=True)
    else:
        print(f"Bind          -> http://{HOST}:{PORT}/", flush=True)
    try:
        server.serve_forever()
    except KeyboardInterrupt:
        pass
