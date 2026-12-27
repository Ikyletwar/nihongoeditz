# NihongoEditz

Platform template CapCut dan preset Alight Motion karya Hizkia Letwar. Pilih template, tempel link, ganti dengan foto sendiri, edit di browser, lalu ekspor menjadi video MP4.

## Live Demo

- Aplikasi (Cloudflare Workers): https://nihongoeditz.ikyletwar.workers.dev/id
- Showcase (GitHub Pages): https://ikyletwar.github.io/nihongoeditz/

## Preview

![Preview NihongoEditz](assets/preview.png)

## Fitur Utama

- Koleksi 200+ template CapCut dan Alight Motion dengan cover, durasi, dan rasio
- Pencarian dan filter koleksi (Semua, Alight Motion, CapCut, Template saya)
- Import template dari link CapCut, Alight Motion, TikTok, dan YouTube
- Preview video hemat bandwidth melalui redirect 302
- Editor: ganti foto, atur teks, dan ekspor MP4 di browser
- Dwibahasa: rute Indonesia (`/id`) dan Inggris (`/`)
- Halaman Creator dengan profil, sekolah, dan tautan sosial
- Cache lokal auth-aware dan service worker pembersih cache
- Responsif untuk desktop, tablet, dan mobile

## Tech Stack

- Server lokal Python (standard library) dengan cache dan proxy
- Cloudflare Worker untuk deployment
- React SPA (bundle statis) di sisi klien
- HTML, CSS, dan JavaScript

## Cara Menjalankan

```bash
git clone https://github.com/Ikyletwar/nihongoeditz.git
cd nihongoeditz
python3 serve.py 8099
# buka http://127.0.0.1:8099/id
```
