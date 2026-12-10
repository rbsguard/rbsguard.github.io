"""Pasang foto ilustrasi AI baru (dari pemilik) ke situs + timpa logo RBS.

Sumber foto : folder foto-rbs dari pemilik (default: %USERPROFILE%\\Downloads\\foto-rbs,
              dapat ditimpa via argumen: python tools/apply_photos.py <folder>)
Output      : assets/img/{hero,security,cleaning,parking,gedung}.jpg (versi web)

Proses per foto: resize (maks 1600px), khusus hero di-crop 16:9, lalu ikon logo
putih ditimpa di sudut kanan bawah di atas backing teal gelap semi-transparan.
"""
import sys
from pathlib import Path

from PIL import Image, ImageDraw

ROOT = Path(__file__).resolve().parent.parent
SRC_DIR = Path(sys.argv[1]) if len(sys.argv) > 1 else Path.home() / "Downloads" / "foto-rbs"
OUT_DIR = ROOT / "assets" / "img"
ICON = ROOT / "assets" / "logo" / "logo-icon-putih.png"

SLOTS = ["hero", "security", "cleaning", "parking", "gedung"]
BACKING = (6, 46, 59, 165)  # teal gelap semi-transparan


def overlay_logo(img: Image.Image) -> Image.Image:
    base = img.convert("RGBA")
    w, h = base.size
    icon = Image.open(ICON).convert("RGBA")
    target_h = max(40, int(h * 0.14))
    icon.thumbnail((int(w * 0.30), target_h))
    pad = max(8, int(target_h * 0.16))
    margin = max(10, int(w * 0.022))
    bw, bh = icon.size[0] + pad * 2, icon.size[1] + pad * 2
    x0, y0 = w - margin - bw, h - margin - bh
    layer = Image.new("RGBA", base.size, (0, 0, 0, 0))
    d = ImageDraw.Draw(layer)
    d.rounded_rectangle([x0, y0, x0 + bw, y0 + bh], radius=max(6, pad), fill=BACKING)
    layer.alpha_composite(icon, (x0 + pad, y0 + pad))
    base.alpha_composite(layer)
    return base.convert("RGB")


def main() -> None:
    icon_check = Image.open(ICON)
    print("ikon logo:", icon_check.size)
    for slot in SLOTS:
        src = None
        for ext in (".jpeg", ".jpg", ".png", ".webp"):
            cand = SRC_DIR / f"{slot}{ext}"
            if cand.exists():
                src = cand
                break
        if src is None:
            print(f"LEWATI {slot}: file tidak ditemukan di {SRC_DIR}")
            continue
        im = Image.open(src).convert("RGB")
        if slot == "hero":
            # Crop 16:9 dari 4:3 (fokus tengah: langit kiri + gedung kanan)
            target_h = int(im.size[0] * 9 / 16)
            y0 = (im.size[1] - target_h) // 2
            im = im.crop((0, y0, im.size[0], y0 + target_h))
        if im.size[0] > 1600:
            im = im.resize((1600, round(im.size[1] * 1600 / im.size[0])), Image.LANCZOS)
        im = overlay_logo(im)
        dest = OUT_DIR / f"{slot}.jpg"
        im.save(dest, quality=82, optimize=True)
        print(f"{dest.name:15s} {im.size[0]}x{im.size[1]}  {dest.stat().st_size // 1024} KB  <- {src.name}")


if __name__ == "__main__":
    main()
