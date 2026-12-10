# Website PT Ratu Bumi Sejahtera

Situs profil resmi **PT Ratu Bumi Sejahtera** — penyedia jasa keamanan,
kebersihan, dan parkir untuk perkantoran dan kawasan komersial.

- **Live:** https://rbsguard.github.io/
- **Stack:** HTML/CSS/JS statis murni (tanpa build tool, tanpa database)
- **Hosting:** GitHub Pages — biaya Rp0, SSL otomatis

## Data perusahaan di situs

| Item | Nilai |
|---|---|
| Alamat | Jl. Bukit Duri Utara Raya No. 8, Tebet, Jakarta Selatan |
| WhatsApp/Telepon | +62 856-9721-4864 |
| Email | ratubumisejahtera@gmail.com |
| Jam operasional | Senin–Jumat 09.00–16.00 WIB |

## Struktur

```
index.html                  Beranda
tentang.html                Profil, visi & misi
layanan-keamanan.html       Jasa keamanan
layanan-kebersihan.html     Jasa kebersihan
layanan-parkir.html         Jasa parkir
kontak.html                 Kontak, peta, formulir WhatsApp, FAQ
404.html                    Halaman tidak ditemukan
css/styles.css              Seluruh gaya (palet teal logo + aksen emas)
js/scripts.js               Menu mobile, tahun otomatis, animasi, formulir WA
assets/logo/                Turunan logo (teal, putih, ikon, favicon, og-image)
assets/img/                 Foto ilustrasi layanan (Pexels)
tools/make_logo_assets.py   Regenerasi turunan logo: python tools/make_logo_assets.py
tools/fetch_photos.py       Unduh ulang foto ilustrasi terpilih dari Pexels
```

Dokumen legalitas **sengaja tidak ditampilkan** di situs; dokumen dapat
dibagikan privat pada tahap kontak/penawaran.

## Menjalankan lokal

```bash
python -m http.server 8000
# buka http://localhost:8000
```

## Deploy

Push ke branch `main` pada repo ini — GitHub Pages menyajikan dari root repo.

## Mengubah nomor WhatsApp / kontak

Cari dan ganti teks `6285697214864`, `+62 856-9721-4864`, dan
`ratubumisejahtera@gmail.com` pada seluruh file `.html`, serta konstanta
`WA_NUMBER` di `js/scripts.js`.

## Catatan foto

Foto pada situs adalah **ilustrasi** dari Pexels (lisensi Pexels — gratis
dipakai), bukan foto personel/klien perusahaan:

- `hero.jpg` — Pexels photo 40431415
- `security.jpg` — Pexels photo 430208
- `cleaning.jpg` — Pexels photo 38767972
- `parking.jpg` — Pexels photo 5231181
- `gedung.jpg` — Pexels photo 11576307

Disarankan bertahap mengganti dengan foto asli petugas dan kegiatan
perusahaan. Jangan menyajikan foto ilustrasi sebagai portofolio.

## Lisensi

Kode dan teks situs dilisensikan MIT (lihat `LICENSE`), kecuali logo
(merek PT Ratu Bumi Sejahtera) dan foto Pexels (lisensi masing-masing).
