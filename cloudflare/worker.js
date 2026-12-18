// NihongoEditz — Cloudflare Worker
// Static UI dilayani lewat aset (ASSETS); API + cookie + redirect preview diproksi ke layanan data.

const UPSTREAM = "https://templateviral.web.id";
const BROWSER_UA =
  "Mozilla/5.0 (X11; Linux x86_64) AppleWebKit/537.36 " +
  "(KHTML, like Gecko) Chrome/120.0 Safari/537.36";

// path di situs -> path file di folder aset
const SEED = {
  "/creator-avatar.svg": "/assets/creator-avatar.svg",
  "/creator-avatar.jpg": "/assets/creator-avatar.jpg",
  "/app/nihongo-mark.svg": "/assets/nihongo-mark.svg",
  "/app/social-card.svg": "/assets/social-card.svg",
  "/site.webmanifest": "/assets/site.webmanifest",
  "/sw.js": "/assets/sw.js",
  "/releases/ba0c610bb40db9c78801396b8d2641a4108a1a06/dist/assets/index-BDaqgwkf.js": "/assets/index.js",
  "/releases/ba0c610bb40db9c78801396b8d2641a4108a1a06/dist/assets/index-kr_BcoKP.css": "/assets/index.css",
  "/releases/ba0c610bb40db9c78801396b8d2641a4108a1a06/dist/assets/react-vendor-CEljCMst.js": "/assets/react-vendor.js",
  "/releases/ba0c610bb40db9c78801396b8d2641a4108a1a06/dist/assets/ui-vendor-Bf-_hXep.js": "/assets/ui-vendor.js",
};

const PREVIEW_RE = /^\/api\/t\/[^/]+\/preview(?:-[a-z]+)?$/;
const HOP = new Set([
  "connection", "keep-alive", "proxy-authenticate", "proxy-authorization",
  "te", "trailers", "transfer-encoding", "upgrade", "content-length",
  "content-encoding",
]);

function scrubImportQueue(data) {
  try {
    const obj = JSON.parse(data);
    let changed = false;
    const walk = (o) => {
      if (Array.isArray(o)) {
        for (const v of o) walk(v);
      } else if (o && typeof o === "object") {
        if (o.status === "queued") {
          o.status = "building";
          if (!o.step) o.step = "Preparing template";
          delete o.position;
          changed = true;
        }
        for (const v of Object.values(o)) walk(v);
      }
    };
    walk(obj);
    return changed ? JSON.stringify(obj) : data;
  } catch (_) {
    return data;
  }
}

function isPageRoute(path) {
  if (path.startsWith("/api/") || path.startsWith("/releases/") || path.startsWith("/app/")) {
    return false;
  }
  const name = path.slice(path.lastIndexOf("/") + 1);
  return !name.includes(".");
}

function cleanCookie(cookie) {
  return cookie
    .replace(/;\s*domain=[^;]*/gi, "")
    .replace(/;\s*secure\b/gi, "")
    .replace(/;\s*samesite=none/gi, "; SameSite=Lax");
}

function getSetCookies(headers) {
  if (typeof headers.getSetCookie === "function") return headers.getSetCookie();
  if (typeof headers.getAll === "function") return headers.getAll("Set-Cookie");
  const value = headers.get("Set-Cookie");
  return value ? [value] : [];
}

function rewriteReferer(referer, selfOrigin) {
  try {
    const parsed = new URL(referer);
    if (parsed.origin === selfOrigin) return UPSTREAM + parsed.pathname + parsed.search;
    if (parsed.hostname === "127.0.0.1" || parsed.hostname === "localhost") return UPSTREAM + "/";
  } catch (_) {}
  return referer;
}

function rewriteOrigin(origin, selfOrigin) {
  try {
    const parsed = new URL(origin);
    if (parsed.origin === selfOrigin) return UPSTREAM;
    if (parsed.hostname === "127.0.0.1" || parsed.hostname === "localhost") return UPSTREAM;
  } catch (_) {}
  return origin;
}

async function serveAsset(env, request, assetPath) {
  const target = new URL(assetPath, request.url);
  try {
    const asset = await env.ASSETS.fetch(new Request(target, { method: "GET" }));
    if (asset.status !== 200) return null;
    if (request.method === "HEAD") {
      return new Response(null, { status: 200, headers: asset.headers });
    }
    return asset;
  } catch (_) {
    return null;
  }
}

export default {
  async fetch(request, env) {
    const url = new URL(request.url);
    const path = url.pathname;
    const method = request.method;

    // Preview: arahkan langsung ke server media, jangan lewat Worker.
    if (method === "GET" && PREVIEW_RE.test(path)) {
      return Response.redirect(UPSTREAM + path + url.search, 302);
    }

    // Lokal tanpa antrean: jawab instan tanpa menunggu queue upstream.
    if (method === "GET" && path === "/api/resolve-queue") {
      return new Response(JSON.stringify({ position: 0, state: "running" }), {
        status: 200,
        headers: { "Content-Type": "application/json; charset=utf-8" },
      });
    }

    // Semua rute halaman memakai shell SPA NihongoEditz.
    if ((method === "GET" || method === "HEAD") && isPageRoute(path)) {
      const shell = await serveAsset(env, request, "/index.html");
      if (shell) return shell;
    }

    // Aset lokal yang dipetakan (bundle, ikon, manifest, service worker).
    if (method === "GET" || method === "HEAD") {
      const mapped = SEED[path];
      if (mapped) {
        const asset = await serveAsset(env, request, mapped);
        if (asset) return asset;
      }
    }

    // Teruskan sisanya (API, /app/, /releases/ lain) ke layanan data.
    const headers = new Headers();
    headers.set("User-Agent", BROWSER_UA);
    headers.set("Accept-Encoding", "identity");
    for (const name of ["Accept", "Accept-Language", "Range", "Cookie", "Authorization", "Content-Type"]) {
      const value = request.headers.get(name);
      if (value) headers.set(name, value);
    }
    const referer = request.headers.get("Referer");
    if (referer) headers.set("Referer", rewriteReferer(referer, url.origin));
    const origin = request.headers.get("Origin");
    if (origin) headers.set("Origin", rewriteOrigin(origin, url.origin));

    const init = { method, headers, redirect: "manual" };
    if (method !== "GET" && method !== "HEAD") init.body = request.body;

    let resp;
    try {
      resp = await fetch(UPSTREAM + path + url.search, init);
    } catch (error) {
      if (method === "GET" || method === "HEAD") {
        const shell = await serveAsset(env, request, "/index.html");
        if (shell) return shell;
      }
      return new Response("Data service unavailable: " + (error && error.message ? error.message : String(error)), {
        status: 502,
        headers: { "Content-Type": "text/plain; charset=utf-8" },
      });
    }

    const outHeaders = new Headers();
    for (const [key, value] of resp.headers) {
      const lower = key.toLowerCase();
      if (HOP.has(lower) || lower === "set-cookie") continue;
      if (lower === "location" && value.startsWith(UPSTREAM)) {
        outHeaders.set(key, value.slice(UPSTREAM.length) || "/");
      } else {
        outHeaders.set(key, value);
      }
    }
    for (const cookie of getSetCookies(resp.headers)) {
      outHeaders.append("Set-Cookie", cleanCookie(cookie));
    }

    let body = method === "HEAD" ? null : resp.body;
    const ctype = (resp.headers.get("Content-Type") || "").toLowerCase();
    if (method !== "HEAD" && path.startsWith("/api/imports") && ctype.includes("json")) {
      const raw = await resp.text();
      body = scrubImportQueue(raw);
      outHeaders.set("Content-Type", "application/json; charset=utf-8");
    }
    return new Response(body, { status: resp.status, headers: outHeaders });
  },
};
