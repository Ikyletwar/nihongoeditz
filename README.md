# NihongoEditz

[![GitHub Pages](https://img.shields.io/badge/GitHub%20Pages-aktif-d7ff3a?style=for-the-badge&logo=github&logoColor=09090a)](https://ikyletwar.github.io/nihongoeditz/)
[![Cloudflare Workers](https://img.shields.io/badge/Cloudflare%20Workers-aktif-f38020?style=for-the-badge&logo=cloudflare&logoColor=white)](https://nihongoeditz.ikyletwar.workers.dev/id)
[![Repository](https://img.shields.io/badge/GitHub-Ikyletwar%2Fnihongoeditz-181717?style=for-the-badge&logo=github)](https://github.com/Ikyletwar/nihongoeditz)
[![Python](https://img.shields.io/badge/Python-3.9%2B-3776AB?style=for-the-badge&logo=python&logoColor=white)](https://www.python.org/)
[![License](https://img.shields.io/badge/License-MIT-d7ff3a?style=for-the-badge)](LICENSE)

> **NihongoEditz** — platform template **CapCut** & preset **Alight Motion** karya **Hizkia Letwar**. Pilih template, tempel link, ganti dengan fotomu sendiri, edit di browser, lalu simpan jadi video MP4.

- 🌐 **Live Showcase (GitHub Pages):** https://ikyletwar.github.io/nihongoeditz/
- 📦 **Repository:** https://github.com/Ikyletwar/nihongoeditz
- 👤 **Creator:** Hizkia Letwar (aka “Nihongo?”) — SMK Negeri 1 Maluku Tengah, TJKT, Kelas XI
- 📱 **Sosial:** [TikTok @ikyletwar](https://www.tiktok.com/@ikyletwar) · [Instagram @ikyletwar](https://www.instagram.com/ikyletwar) · [GitHub @ikyletwar](https://github.com/ikyletwar)

---

## 📸 Screenshot & Demo

### Beranda

![Beranda NihongoEditz — hero, pencarian, grid template](docs/home.png)

### Halaman Creator

![Halaman Creator — Hizkia Letwar, sekolah, sosial media](docs/creator.png)

### Demo animasi

![Demo animasi NihongoEditz](docs/demo.gif)

> GIF menampilkan perpindahan halaman **Beranda** → **Creator**. Screenshot diambil dari aplikasi yang berjalan lokal di `http://127.0.0.1:8099/id`.

---

## 📚 Daftar Isi

- [Tentang Proyek](#-tentang-proyek)
- [Fitur](#-fitur)
- [Demo Langsung](#-demo-langsung)
- [Arsitektur](#-arsitektur)
- [Struktur Repositori](#-struktur-repositori)
- [Menjalankan Secara Lokal](#-menjalankan-secara-lokal)
- [Deploy ke Cloudflare Workers](#-deploy-ke-cloudflare-workers)
- [Daftar Rute](#-daftar-rute)
- [Identitas & Branding](#-identitas--branding)
- [Konfigurasi & Kustomisasi](#-konfigurasi--kustomisasi)
- [GitHub Pages](#-github-pages)
- [Troubleshooting](#-troubleshooting)
- [Keamanan & Batasan](#-keamanan--batasan)
- [Kredit](#-kredit)
- [Lisensi](#-lisensi)

---

## 🎯 Tentang Proyek

**NihongoEditz** adalah web app untuk menemukan dan memakai template video CapCut serta preset Alight Motion langsung dari browser. Pengguna bisa memilih template yang sudah tersedia, mencari berdasarkan judul/teks, menempel link share template, mengganti foto dengan milik sendiri, mengatur teks, melihat preview, lalu mengekspor hasilnya menjadi video MP4.

Proyek ini berisi:

- **Frontend SPA React** yang sudah di-branding penuh sebagai **NihongoEditz** (HTML, CSS, JS, vendor, manifest, logo, service worker).
- **Server aplikasi `serve.py`** berbasis **Python standard library** untuk menyajikan frontend, mengelola cache, meneruskan permintaan data/API, dan melayani preview video.
- **Halaman Creator** dengan profil, foto, data sekolah, dan tautan sosial media.
- **GitHub Pages showcase** di folder `docs/` untuk dokumentasi, screenshot, dan demo GIF.

---

## ✨ Fitur

| Fitur | Keterangan |
|---|---|
| 🏠 **Halaman utama** | Hero “Pake template dengan fotomu sendiri”, input link, pencarian, filter koleksi, grid template 200+. |
| 🎬 **Template CapCut & Alight Motion** | Cover, durasi, jumlah foto, rasio, tab **Semua**, **Alight Motion**, **CapCut**, dan **Template saya**. |
| 🔗 **Import dari link** | Tempel link CapCut, Alight Motion, atau video TikTok/YouTube yang punya link template. |
| ▶️ **Preview video** | Preview dialirkan hemat bandwidth lewat redirect 302 ke server data; tidak memenuhi cache lokal. |
| 🖼️ **Editor & ekspor** | Ganti foto, atur teks, dan ekspor ke MP4 langsung di browser. |
| 🌐 **Dwibahasa** | Rute Indonesia (`/id`) dan Inggris (`/`), termasuk halaman Creator. |
| 👤 **Halaman Creator** | Profil Hizkia Letwar, foto bundar, badge Creator, data sekolah/jurusan/kelas, dan tautan TikTok, Instagram, GitHub. |
| 🏷️ **Branding penuh** | Judul, meta, OG/Twitter, JSON-LD, manifest, favicon, logo, footer, subtitle, dan teks bermerek NihongoEditz. |
| 🔓 **Tanpa login** | Tombol **Sign in** Google dihapus — situs langsung dapat dipakai tanpa akun. |
| 🧹 **Service worker bersih** | `sw.js` membersihkan cache identitas lama pada kunjungan pertama, lalu halaman dimuat ulang bersih. |
| 💾 **Cache lokal** | Cache GET disimpan di `cache/` dengan key yang sudah memasukkan cookie/Authorization (auth-aware). |
| 📱 **Responsif** | Layout menyesuaikan desktop, tablet, dan mobile. |

---

## 🚀 Demo Langsung

### 1. GitHub Pages (showcase statis)

Halaman showcase (dokumentasi + screenshot + GIF + fitur + profil Creator) tersedia di:

👉 **https://ikyletwar.github.io/nihongoeditz/**

> GitHub Pages hanya menyajikan file statis, jadi halaman Pages difungsikan sebagai showcase. Untuk aplikasi penuh, jalankan server lokal di bawah.

### 2. Aplikasi penuh (lokal)

Jalankan server lokal, lalu buka `http://127.0.0.1:8099/id`:

```bash
git clone https://github.com/Ikyletwar/nihongoeditz.git
cd nihongoeditz
/usr/bin/python3 serve.py 8099
```

### 3. Aplikasi penuh di Cloudflare Workers (gratis, selalu aktif)

👉 **https://nihongoeditz.ikyletwar.workers.dev/id**

Frontend ada di `public/` (diunggah sebagai **Workers Static Assets**), sedangkan API, cookie, dan redirect preview diproksi oleh `cloudflare/worker.js`. Cocok untuk pemakaian jangka panjang: tidak tidur seperti hosting gratis lain, tanpa kartu kredit, dan tersedia HTTPS.

```bash
npm install -g wrangler   # sekali saja
wrangler login            # buka browser, izinkan akun Cloudflare
wrangler dev --port 8787  # uji lokal di http://127.0.0.1:8787/id
wrangler deploy           # terbit ke https://nihongoeditz.ikyletwar.workers.dev/id
```

> Plan **Cloudflare Workers Free**: 100.000 request/hari, 10 ms CPU/request, aset statis gratis. Kuota API upstream tetap mengikuti layanan data yang dipakai. `.wrangler/` dan `cache/` tidak di-commit.

---

## 🏗️ Arsitektur

```
┌──────────────────────────────┐
│            Browser           │
│  http://127.0.0.1:8099/id    │
└──────────────┬───────────────┘
               │ HTTP
               ▼
┌────────────────────────────────────────────────────────────┐
│                  serve.py (ThreadingHTTPServer)             │
│                  Python stdlib, bind 0.0.0.0                │
├────────────────────────────────────────────────────────────┤
│ 1. Page route (tanpa ekstensi)                             │
│    /id, /id/creator, /creator, /id/t/123, ...              │
│        └──► public/index.html (SPA shell)                  │
│                                                            │
│ 2. Aset aplikasi (path release → file lokal)               │
│    /releases/.../index-BDaqgwkf.js  → public/assets/index.js│
│    /releases/.../index-kr_BcoKP.css → public/assets/index.css│
│    /releases/.../react-vendor-*.js  → public/assets/react-vendor.js│
│    /releases/.../ui-vendor-*.js     → public/assets/ui-vendor.js│
│    /app/nihongo-mark.svg, /creator-avatar.jpg, dsb.        │
│                                                            │
│ 3. Preview video                                            │
│    GET /api/t/<id>/preview[...]  ──► 302 ke server data     │
│                                                            │
│ 4. GET lain                                                 │
│    cache/ (key = sha1(target + auth)) ──► hit? sajikan    │
│    miss ──► fetch data (timeout 30s, maks cache 8 MB)      │
│              ├── 200 non-video ≤ 8MB → simpan ke cache     │
│              ├── video / > 8MB / Content-Range → stream    │
│              └── error → 502 / fallback public/index.html  │
│                                                            │
│ 5. POST / PUT / PATCH / DELETE                             │
│    ──► diteruskan ke server data (body diteruskan)         │
└──────────────────────────┬─────────────────────────────────┘
                           │ HTTPS
                           ▼
              ┌──────────────────────────────┐
              │   API data & layanan media   │
              │  (template, preview, import, │
              │   editor, ekspor)            │
              └──────────────────────────────┘
```

### Detail penting server

- **Base API** diatur oleh konstanta `UPSTREAM` di bagian atas `serve.py`.
- **Header hop-by-hop** (`Connection`, `Transfer-Encoding`, `Content-Length`, dll.) dibuang sebelum respons dikirim ke browser.
- **Set-Cookie** dari API dibersihkan dari atribut `Domain` dan `Secure` agar cookie dapat dipakai di `127.0.0.1`.
- **Referer/Origin** lokal (`127.0.0.1`, `localhost`, atau IP LAN saat diakses lewat `Host`) ditulis ulang agar sesuai dengan API.
- **Cache key**: `sha1(target)` ditambah `sha1(cookie|authorization)` — respons untuk sesi berbeda tidak saling menimpa.
- **Batas cache**: `MAX_CACHE = 8 * 1024 * 1024` (8 MB). Respons lebih besar dialirkan langsung tanpa disimpan.
- **Cache file**: `cache/<sha1>.bin` (body) dan `cache/<sha1>.json` (status + headers + auth).
- **Port**: argumen pertama atau env `PORT`; default `8099`.
- **File lokal yang di-serve**: `public/index.html`, `public/assets/index.js`, `public/assets/index.css`, `public/assets/react-vendor.js`, `public/assets/ui-vendor.js`, `public/assets/creator-avatar.jpg`, `public/assets/creator-avatar.svg`, `public/assets/nihongo-mark.svg`, `public/assets/social-card.svg`, `public/assets/site.webmanifest`, `public/assets/sw.js`.

---

## 📁 Struktur Repositori

```text
nihongoeditz/
├── assets/                     # Frontend & aset NihongoEditz
│   ├── index.js                # Bundle utama (React SPA)
│   ├── index.css               # Bundle CSS
│   ├── react-vendor.js         # Vendor React
│   ├── ui-vendor.js            # Vendor UI
│   ├── creator-avatar.jpg      # Foto profil Creator
│   ├── creator-avatar.svg      # Fallback avatar SVG
│   ├── nihongo-mark.svg        # Logo/favicon NihongoEditz
│   ├── social-card.svg         # OG/Twitter card
│   ├── site.webmanifest        # Manifest PWA
│   └── sw.js                   # Service worker pembersih cache
├── docs/                       # Sumber GitHub Pages (showcase statis)
│   ├── index.html              # Landing showcase NihongoEditz
│   ├── home.png                # Screenshot beranda
│   ├── creator.png             # Screenshot halaman Creator
│   ├── demo.gif                # GIF demo
│   ├── creator-avatar.jpg      # Avatar untuk halaman showcase
│   ├── nihongo-mark.svg        # Logo untuk halaman showcase
│   └── .nojekyll               # Nonaktifkan pemrosesan Jekyll
├── public/                     # Frontend yang dilayani server & Worker
│   ├── index.html              # SPA shell
│   └── assets/                 # Bundle JS/CSS, logo, avatar, manifest, sw.js
├── cloudflare/worker.js        # Worker: aset statis + proxy API & cookie
├── wrangler.toml               # Konfigurasi deploy Cloudflare Workers
├── serve.py                    # Server lokal & cache (Python stdlib)
├── README.md                   # Dokumentasi ini
├── LICENSE                     # MIT
└── .gitignore                  # cache/, backup/, __pycache__/, dll.
```

> `cache/` dan `backup/` tidak di-commit. `cache/` bisa berisi respons API dan cookie sesi — jangan pernah commit isinya.

---

## 🧰 Menjalankan Secara Lokal

### Prasyarat

- Python **3.9+** (hanya standard library — tanpa dependensi pip).
- Browser modern (Chrome/Edge/Firefox/Safari).
- Koneksi internet untuk data template & fitur API.

### Langkah

```bash
# 1. Unduh repositori
git clone https://github.com/Ikyletwar/nihongoeditz.git
cd nihongoeditz

# 2. Jalankan
/usr/bin/python3 serve.py 8099
# atau: PORT=8099 python3 serve.py
# atau: python3 serve.py          (default 8099)

# 3. Buka
# http://127.0.0.1:8099/id
# http://127.0.0.1:8099/          (English)
# http://127.0.0.1:8099/id/creator
# http://<IP-WiFi-kamu>:8099/id    (HP di Wi-Fi yang sama)
```

Output saat server aktif:

```text
NihongoEditz -> http://127.0.0.1:8099/
Wi-Fi/LAN     -> http://192.168.x.x:8099/ (HP lain di jaringan yang sama)
```

Hentikan server dengan `Ctrl+C`.

### Menjalankan di background

```bash
nohup /usr/bin/python3 serve.py 8099 >serve.log 2>&1 &
# cek: curl -s -o /dev/null -w '%{http_code}\n' http://127.0.0.1:8099/id
```

### Catatan lingkungan

- Di sebagian sistem, `python3` default (mis. dari uv) bisa bermasalah. Gunakan interpreter sistem **`/usr/bin/python3`**.
- `serve.py` bind ke `0.0.0.0` secara default agar bisa diakses HP di Wi-Fi yang sama. Untuk mode lokal saja: `HOST=127.0.0.1 /usr/bin/python3 serve.py 8099`.

---

## 🗺️ Daftar Rute

| Rute | Isi |
|---|---|
| `/id` | Beranda versi Indonesia (semua template) |
| `/id/alight-motion` | Koleksi preset Alight Motion |
| `/id/capcut` | Koleksi template CapCut |
| `/id/how-it-works` | Panduan cara pakai |
| `/id/creator` | Halaman Creator (Hizkia Letwar) |
| `/id/privacy` | Kebijakan privasi |
| `/id/terms` | Ketentuan layanan |
| `/id/t/<id>` | Detail/editor template |
| `/creator` | Halaman Creator versi Inggris |
| `/` | Beranda versi Inggris |
| `/app/nihongo-mark.svg` | Logo & favicon |
| `/creator-avatar.jpg` | Foto profil Creator |
| `/site.webmanifest` | Manifest PWA |
| `/sw.js` | Service worker pembersih |
| `/releases/ba0c610bb40db9c78801396b8d2641a4108a1a06/dist/assets/index-BDaqgwkf.js` | Bundle utama lokal |
| `/releases/ba0c610bb40db9c78801396b8d2641a4108a1a06/dist/assets/index-kr_BcoKP.css` | CSS lokal |
| `/releases/ba0c610bb40db9c78801396b8d2641a4108a1a06/dist/assets/react-vendor-CEljCMst.js` | Vendor React lokal |
| `/releases/ba0c610bb40db9c78801396b8d2641a4108a1a06/dist/assets/ui-vendor-Bf-_hXep.js` | Vendor UI lokal |
| `/api/*` | Endpoint data & layanan (template, preview, import, editor, dll.) |

Semua path yang bukan `/api/*`, `/releases/*`, `/app/*` dan tidak memiliki ekstensi dianggap page route SPA dan dilayani dengan `index.html` lokal.

---

## 🎨 Identitas & Branding

| Item | Nilai |
|---|---|
| Nama situs | **NihongoEditz** |
| Creator | **Hizkia Letwar** |
| Alias | **“Nihongo?”** |
| Sekolah | **SMK Negeri 1 Maluku Tengah** |
| Jurusan | **TJKT** |
| Kelas | **XI** |
| TikTok | [@ikyletwar](https://www.tiktok.com/@ikyletwar) |
| Instagram | [@ikyletwar](https://www.instagram.com/ikyletwar) |
| GitHub | [@ikyletwar](https://github.com/ikyletwar) |

### Cakupan branding

- **Judul & meta:** `<title>`, description, OG/Twitter, JSON-LD → NihongoEditz.
- **Manifest & ikon:** `site.webmanifest`, favicon, logo (`nihongo-mark.svg`), social card → NihongoEditz.
- **Teks UI:** seluruh teks bermerek sudah memakai **NihongoEditz**.
- **Footer:** nama brand, tagline, dan tautan TikTok, Instagram, GitHub.
- **Halaman Creator:** `/id/creator` dan `/creator` — foto bulat, badge Creator, fakta sekolah, chip sosial media.
- **Menu navigasi:** header dan footer memiliki menu **Creator**.
- **Login:** tombol **Sign in** (Google) di header dihapus.
- **Service worker:** `public/assets/sw.js` melakukan unregister + hapus cache lama, lalu halaman fallback statis memuat ulang bersih.
- **Cache:** file cache identitas lama dibersihkan.

> Identifier internal (key `localStorage`, event kustom, dan properti internal lainnya) dipertahankan agar mesin preview/editor tetap berfungsi. Identifier ini tidak tampil di UI.

---

## ⚙️ Konfigurasi & Kustomisasi

### Mengganti foto Creator

1. Siapkan foto persegi (disarankan minimal 512×512, JPG/PNG).
2. Timpa file `public/assets/creator-avatar.jpg` (dan `docs/creator-avatar.jpg` untuk halaman showcase).
3. Refresh dengan `Ctrl+Shift+R`.

### Mengubah tautan media sosial

Tautan ada di `public/assets/index.js` (cari string `tiktok.com`, `instagram.com`, `github.com`) untuk situs utama, dan di `docs/index.html` untuk halaman showcase.

### Mengubah data sekolah / bio Creator

Cari komponen `NeCreator` di `public/assets/index.js` dan ubah teks fakta (Sekolah, Jurusan, Kelas, alias).

### Mengubah base API

Edit baris berikut di `serve.py`:

Konstanta `UPSTREAM` di `serve.py` berisi alamat endpoint API data yang dipakai server.

### Mengubah branding lain

- `public/index.html` — title, meta, manifest, logo, CSS halaman Creator.
- `public/assets/site.webmanifest` — nama & ikon PWA.
- `public/assets/nihongo-mark.svg` — logo/favicon.
- `public/assets/social-card.svg` — kartu sosial.
- `public/assets/index.js` — teks di dalam SPA (minified; setelah edit, validasi sintaks dengan `node --check` pada salinan `.mjs`).

> Setelah mengubah `public/assets/index.js`, wajib cek sintaks:
> ```bash
> cp public/assets/index.js /tmp/check.mjs && node --check /tmp/check.mjs
> ```

---

## 🌍 GitHub Pages

Repo ini sudah dikonfigurasi untuk **GitHub Pages dari folder `/docs`**:

1. Buka **Settings → Pages** di repo GitHub.
2. **Build and deployment → Source:** *Deploy from a branch*.
3. **Branch:** `main`, **Folder:** `/docs`.
4. Simpan. Halaman tersedia di:
   **https://ikyletwar.github.io/nihongoeditz/**

Isi `docs/`:

- `index.html` — landing showcase (hero, screenshot, demo GIF, fitur, quick start, profil Creator, tautan sosial).
- `home.png`, `creator.png`, `demo.gif` — aset visual.
- `creator-avatar.jpg`, `nihongo-mark.svg` — aset brand.
- `.nojekyll` — agar file statis tidak diproses Jekyll.

**Mengapa Pages berisi showcase?** GitHub Pages hanya menyajikan file statis. Data template, cache, cookie sesi, preview, import link, dan editor memerlukan `serve.py` yang berjalan lokal.

Perintah CLI untuk mengaktifkan:

```bash
gh api -X POST repos/Ikyletwar/nihongoeditz/pages \
  -f 'source[branch]=main' -f 'source[path]=/docs'
```

Atau jika Pages sudah ada:

```bash
gh api -X PUT repos/Ikyletwar/nihongoeditz/pages \
  -f 'source[branch]=main' -f 'source[path]=/docs'
```

Uji keluaran Pages setelah beberapa menit:

```bash
curl -sI https://ikyletwar.github.io/nihongoeditz/ | head -5
```

---

## 🛠️ Troubleshooting

| Masalah | Penyebab & solusi |
|---|---|
| `python3` gagal dengan error `127.0.0.1/16 has host bits set` / modul `ipaddress` | Interpreter `python3` default berasal dari environment uv yang bermasalah. Jalankan `/usr/bin/python3 serve.py 8099`. |
| Halaman masih menampilkan identitas lama | Service worker/browser cache lama. Tekan `Ctrl+Shift+R` (hard reload), atau DevTools → Application → Service Workers → Unregister, lalu reload. |
| Server mulai tapi halaman kosong/502 | Cek koneksi internet dan akses ke API data. Server akan 502 jika API tidak dapat dijangkau. |
| Port 8099 sudah dipakai | Jalankan di port lain: `/usr/bin/python3 serve.py 8100`, lalu buka `http://127.0.0.1:8100/id`. |
| Import link gagal | Pastikan link share CapCut/Alight Motion/TikTok/YouTube valid. |
| Data template tidak berubah | Hapus folder `cache/` lalu restart server. Folder ini dibuat otomatis dan tidak di-commit. |
| Preview video tidak mau play | Preview di-redirect ke server data; pastikan tidak ada blocker yang memblokir request tersebut. |
| Perubahan `public/assets/index.js` membuat halaman putih | Cek sintaks dengan `node --check` (salin dulu ke `.mjs`). Kembalikan versi terakhir lalu ulangi patch. |
| Ingin mulai bersih | Hapus `.ffprof*`, `cache/`, `__pycache__/`, `backup/` (tidak diperlukan untuk runtime). |

Log server ditulis ke stderr; setiap request terlihat seperti `127.0.0.1 "GET /id HTTP/1.1" 200 -`.

---

## 🔒 Keamanan & Batasan

- **Tidak ada kredensial yang disimpan di repo.** Folder `cache/` (yang bisa memuat cookie sesi) dan `backup/` dikecualikan lewat `.gitignore`.
- **Server lokal** default bind ke `0.0.0.0` (bisa diakses perangkat di Wi-Fi yang sama); gunakan `HOST=127.0.0.1 /usr/bin/python3 serve.py 8099` jika ingin lokal saja, dan jangan diekspos ke internet tanpa autentikasi/rate limit.
- **Cookie** dari API diteruskan oleh server; atribut `Secure`/`Domain` disesuaikan agar dapat dipakai di loopback. Jangan gunakan dengan akun sensitif.
- **Keterbatasan:** fitur yang memerlukan backend bergantung pada ketersediaan API data; jika API berubah/mati, sebagian fitur dapat gagal.
- **Login** dihapus dari UI; alur yang membutuhkan sesi akun tidak disediakan.

---

## 🙏 Kredit

- **Creator / pemilik:** Hizkia Letwar (aka “Nihongo?”)
  - Sekolah: SMK Negeri 1 Maluku Tengah
  - Jurusan: TJKT, Kelas XI
  - [TikTok @ikyletwar](https://www.tiktok.com/@ikyletwar) · [Instagram @ikyletwar](https://www.instagram.com/ikyletwar) · [GitHub @ikyletwar](https://github.com/ikyletwar)
- **Tools:** Python standard library (`http.server`, `urllib`), React, Firefox headless (pengambilan screenshot), ImageMagick (GIF), GitHub Pages.

---

## 📄 Lisensi

- **NihongoEditz** — kode, dokumentasi, dan aset visual proyek ini dilisensikan di bawah **[MIT License](LICENSE)**.
- **Foto profil Creator** disediakan oleh pemilik foto; dokumentasi ini tidak mengklaim hak atas foto tersebut.

---

## 📝 Changelog

### v1.0.0 — 2026-12-18
- NihongoEditz SPA + server aplikasi/cache Python stdlib.
- Branding penuh **NihongoEditz** (judul, meta, manifest, logo, favicon, footer, teks UI).
- Halaman **Creator** (`/id/creator` & `/creator`) dengan foto profil, fakta sekolah, dan sosial media.
- Tautan TikTok `@ikyletwar`, Instagram `@ikyletwar`, GitHub `@ikyletwar`.
- Foto profil Creator memakai foto pemilik.
- Tombol **Sign in** (Google) dihapus dari header.
- Service worker & cache lama dibersihkan.
- Screenshot, GIF demo, README lengkap, dan showcase GitHub Pages di `docs/`.

---

<p align="center"><strong>NihongoEditz</strong> — dibuat dengan ❤️ oleh <strong>Hizkia Letwar</strong> · SMK Negeri 1 Maluku Tengah · TJKT · XI</p>
