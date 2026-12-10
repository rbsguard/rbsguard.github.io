# Website PT Ratu Bumi Sejahtera

Situs profil resmi **PT Ratu Bumi Sejahtera** — penyedia jasa keamanan,
kebersihan, dan parkir untuk perkantoran dan kawasan komersial.

- **Live:** https://ratubumisejahtera.pages.dev/
- **Stack:** HTML/CSS/JS statis murni (tanpa build tool, tanpa database)
- **Hosting:** Cloudflare Pages (kode sumber tetap di repo GitHub ini) — biaya Rp0, SSL otomatis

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
assets/img/                 Foto ilustrasi AI layanan dengan logo ditimpa
tools/make_logo_assets.py   Regenerasi turunan logo: python tools/make_logo_assets.py
tools/apply_photos.py       Pasang foto baru + timpa logo: python tools/apply_photos.py <folder-foto>
```

Dokumen legalitas **sengaja tidak ditampilkan** di situs; dokumen dapat
dibagikan privat pada tahap kontak/penawaran.

## Menjalankan lokal

```bash
python -m http.server 8000
# buka http://localhost:8000
```

## Deploy

Repo ini adalah sumber kode; hostingnya Cloudflare Pages (terhubung Git):

1. Di Cloudflare Dashboard → **Workers & Pages → Create → Pages → Connect to Git**,
   hubungkan repo `rbsguard/rbsguard.github.io`.
2. Nama project: `ratubumisejahtera` (menghasilkan alamat
   `https://ratubumisejahtera.pages.dev`).
3. Production branch: `main`. Build command: kosongkan. Build output
   directory: `/` (root repo, situs statis tanpa build).
4. Push ke `main` berikutnya akan otomatis ter-deploy.

Alamat lama `rbsguard.github.io` dialihkan ke alamat baru memakai branch
`pengalih-alamat` (isi repo: halaman pengalihan). Setelah situs di
Cloudflare terkonfirmasi live, ubah sumber GitHub Pages di
**Settings → Pages** ke branch tersebut.

## Mengubah nomor WhatsApp / kontak

Cari dan ganti teks `6285697214864`, `+62 856-9721-4864`, dan
`ratubumisejahtera@gmail.com` pada seluruh file `.html`, serta konstanta
`WA_NUMBER` di `js/scripts.js`.

## Catatan foto

Foto pada situs adalah **ilustrasi hasil AI** yang dibuat khusus untuk
perusahaan (tanpa logo di dalam gambar; logo RBS ditimpa secara digital di
sudut kanan bawah sebagai watermark branding). Foto-foto ini adalah
ilustrasi suasana layanan, bukan dokumentasi personel/klien asli — jangan
disajikan sebagai portofolio. Disarankan bertahap mengganti dengan foto
asli petugas dan kegiatan perusahaan.

## Lisensi

Kode dan teks situs dilisensikan MIT (lihat `LICENSE`), kecuali logo
(merek PT Ratu Bumi Sejahtera) dan foto ilustrasi (milik perusahaan).
