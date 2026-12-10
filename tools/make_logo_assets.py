"""Buat turunan logo PT Ratu Bumi Sejahtera dari file asli perusahaan.

Sumber : assets/logo/logo-sumber.png (1000x1000, RGB latar putih — file
         'Logo/1.png' dari pemilik, 10 Des 2026). Latar putih diubah menjadi
         transparan berdasarkan kegelapan piksel, lalu diwarnai ulang.
Output:
  assets/logo/logo-teal.png          logo lengkap, warna teal logo
  assets/logo/logo-putih.png         logo lengkap, warna putih (latar gelap)
  assets/logo/logo-icon-teal.png     ikon mahkota+globe saja (teal)
  assets/logo/logo-icon-putih.png    ikon mahkota+globe saja (putih)
  assets/logo/og-image.jpg           1200x630 untuk preview share
  assets/favicon.ico (+png 32/180)   ikon tab browser

Jalankan:  python tools/make_logo_assets.py
"""
from pathlib import Path

from PIL import Image, ImageDraw, ImageFont

ROOT = Path(__file__).resolve().parent.parent
SRC = ROOT / "assets" / "logo" / "logo-sumber.png"
OUT = ROOT / "assets" / "logo"
OUT.mkdir(parents=True, exist_ok=True)

TEAL = (5, 59, 80)        # #053B50, disampling dari file logo asli
TEAL_DARK = (6, 46, 59)   # #062E3B
GOLD = (185, 151, 91)     # #B9975B aksen
WHITE = (255, 255, 255)

# Crop ikon: hanya mahkota + globe (tanpa teks melengkung & garis droplet),
# dari kanvas 1000x1000 sumber. Globe berakhir di y=724; teks melengkung
# teratas mulai y=737 — jendela crop/keep ini ditempatkan di antaranya.
ICON_BOX = (340, 220, 660, 740)
# Komponen piksel hanya dipertahankan bila bbox-nya di dalam jendela ini (absolut).
ICON_KEEP = (360, 250, 640, 735)
ALPHA_THRESHOLD = 128


def ink_alpha(img: Image.Image) -> Image.Image:
    """Ubah latar putih menjadi transparan: alpha = 255 - nilai RGB minimum.
    Hasilnya artwork putih di atas transparan (dipakai untuk analisis & ikon)."""
    src = img.convert("RGB")
    out = Image.new("RGBA", src.size, (0, 0, 0, 0))
    px = src.load()
    op = out.load()
    w, h = src.size
    for y in range(h):
        for x in range(w):
            r, g, b = px[x, y]
            a = 255 - min(r, g, b)
            if a >= 16:
                op[x, y] = (255, 255, 255, a)
    return out


def tint(img: Image.Image, rgb) -> Image.Image:
    """Ganti warna artwork dengan rgb. Alpha di-binerkan (threshold) untuk
    membersihkan tepi hasil konversi latar."""
    out = Image.new("RGBA", img.size, (0, 0, 0, 0))
    px = img.convert("RGBA").load()
    op = out.load()
    w, h = img.size
    r, g, b = rgb
    for y in range(h):
        for x in range(w):
            if px[x, y][3] >= ALPHA_THRESHOLD:
                op[x, y] = (r, g, b, 255)
    return out


def clean_icon(img: Image.Image) -> Image.Image:
    """Pertahankan hanya komponen terhubung (mahkota, bola mahkota, globe &
    gambar daratannya) yang bbox-nya di dalam ICON_KEEP; fragmen garis droplet
    dan potongan teks melengkung dibuang."""
    from collections import deque

    src = img.convert("RGBA")
    w, h = src.size
    px = src.load()
    mask = [[px[x, y][3] >= ALPHA_THRESHOLD for x in range(w)] for y in range(h)]
    seen = [[False] * w for _ in range(h)]
    kx0, ky0 = ICON_KEEP[0] - ICON_BOX[0], ICON_KEEP[1] - ICON_BOX[1]
    kx1, ky1 = ICON_KEEP[2] - ICON_BOX[0], ICON_KEEP[3] - ICON_BOX[1]
    out = Image.new("RGBA", src.size, (0, 0, 0, 0))
    op = out.load()
    for sy in range(h):
        for sx in range(w):
            if not mask[sy][sx] or seen[sy][sx]:
                continue
            q = deque([(sx, sy)])
            seen[sy][sx] = True
            pts = []
            minx = maxx = sx
            miny = maxy = sy
            while q:
                cx, cy = q.popleft()
                pts.append((cx, cy))
                minx, maxx = min(minx, cx), max(maxx, cx)
                miny, maxy = min(miny, cy), max(maxy, cy)
                for dx, dy in ((1, 0), (-1, 0), (0, 1), (0, -1)):
                    nx, ny = cx + dx, cy + dy
                    if 0 <= nx < w and 0 <= ny < h and mask[ny][nx] and not seen[ny][nx]:
                        seen[ny][nx] = True
                        q.append((nx, ny))
            if minx >= kx0 and miny >= ky0 and maxx <= kx1 and maxy <= ky1:
                for x, y in pts:
                    op[x, y] = (255, 255, 255, 255)
    return out


def trim(img: Image.Image, pad: int = 12) -> Image.Image:
    bbox = img.getchannel("A").getbbox()
    if not bbox:
        return img
    x0, y0, x1, y1 = bbox
    x0, y0 = max(0, x0 - pad), max(0, y0 - pad)
    x1, y1 = min(img.size[0], x1 + pad), min(img.size[1], y1 + pad)
    return img.crop((x0, y0, x1, y1))


def main() -> None:
    src_rgb = Image.open(SRC).convert("RGB")
    ink = ink_alpha(src_rgb)

    teal_full = trim(tint(ink, TEAL))
    white_full = trim(tint(ink, WHITE))
    teal_full.save(OUT / "logo-teal.png")
    white_full.save(OUT / "logo-putih.png")

    icon_clean = clean_icon(ink.crop(ICON_BOX))
    icon_teal = trim(tint(icon_clean, TEAL), pad=8)
    icon_white = trim(tint(icon_clean, WHITE), pad=8)
    icon_teal.save(OUT / "logo-icon-teal.png")
    icon_white.save(OUT / "logo-icon-putih.png")

    # Favicon: ikon putih di atas ubin teal membulat
    for size, name in [(32, "favicon-32.png"), (180, "apple-touch-icon.png")]:
        tile = Image.new("RGBA", (size, size), (0, 0, 0, 0))
        d = ImageDraw.Draw(tile)
        d.rounded_rectangle([0, 0, size - 1, size - 1], radius=size // 5, fill=TEAL_DARK + (255,))
        icon = icon_white.copy()
        icon.thumbnail((int(size * 0.78), int(size * 0.78)))
        tile.alpha_composite(icon, ((size - icon.size[0]) // 2, (size - icon.size[1]) // 2))
        tile.save(ROOT / "assets" / name)
    fav = Image.new("RGBA", (64, 64), (0, 0, 0, 0))
    d = ImageDraw.Draw(fav)
    d.rounded_rectangle([0, 0, 63, 63], radius=13, fill=TEAL_DARK + (255,))
    icon = icon_white.copy()
    icon.thumbnail((50, 50))
    fav.alpha_composite(icon, ((64 - icon.size[0]) // 2, (64 - icon.size[1]) // 2))
    fav.save(ROOT / "assets" / "favicon.ico", sizes=[(16, 16), (32, 32), (48, 48), (64, 64)])

    # OG image 1200x630: teal gelap, ikon putih, nama + tagline + garis emas
    og = Image.new("RGB", (1200, 630), TEAL_DARK)
    d = ImageDraw.Draw(og)
    d.rectangle([0, 596, 1200, 630], fill=TEAL)
    d.rectangle([0, 588, 1200, 596], fill=GOLD)
    icon = icon_white.copy()
    icon.thumbnail((300, 300))
    og.paste(icon.convert("RGBA"), (90, (630 - icon.size[1]) // 2 - 20), icon.convert("RGBA"))

    def font(size, bold=True):
        name = "arialbd.ttf" if bold else "arial.ttf"
        try:
            return ImageFont.truetype(rf"C:\Windows\Fonts\{name}", size)
        except OSError:
            return ImageFont.load_default()

    d.text((440, 215), "RATU BUMI SEJAHTERA", font=font(58), fill=WHITE)
    d.text((442, 295), "Keamanan  •  Kebersihan  •  Parkir", font=font(34, bold=False), fill=GOLD)
    d.text((442, 350), "Tingkatkan Kehidupan dengan Keamanan,", font=font(28, bold=False), fill=(210, 225, 230))
    d.text((442, 388), "Kebersihan, dan Kenyamanan", font=font(28, bold=False), fill=(210, 225, 230))
    og.save(OUT / "og-image.jpg", quality=88)

    print("OK ->", OUT)
    for p in sorted(OUT.iterdir()):
        print(" ", p.name, Image.open(p).size)


if __name__ == "__main__":
    main()
