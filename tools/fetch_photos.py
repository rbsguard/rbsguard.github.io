"""Unduh & kompres foto ilustrasi terpilih dari Pexels (lisensi Pexels, gratis
dipakai tanpa atribusi). URL berasal dari halaman pencarian Pexels:
- hero:     photos/40431415  (modern office building exterior)
- security: photos/430208    (security camera monitoring)
- cleaning: photos/38767972  (janitor cleaning office)
- parking:  photos/5231181   (valet parking search -> aerial parking)
- gedung:   photos/11576307  (modern office building exterior)
Jalankan bila perlu memperbarui foto:  python tools/fetch_photos.py
"""
import urllib.request
from io import BytesIO
from pathlib import Path

from PIL import Image

PHOTOS = {
    "hero.jpg": "https://images.pexels.com/photos/40431415/pexels-photo-40431415.jpeg",
    "security.jpg": "https://images.pexels.com/photos/430208/pexels-photo-430208.jpeg",
    "cleaning.jpg": "https://images.pexels.com/photos/38767972/pexels-photo-38767972/free-photo-of-uniformed-worker-sweeping-office-floor.jpeg",
    "parking.jpg": "https://images.pexels.com/photos/5231181/pexels-photo-5231181.jpeg",
    "gedung.jpg": "https://images.pexels.com/photos/11576307/pexels-photo-11576307.jpeg",
}

OUT = Path(__file__).resolve().parent.parent / "assets" / "img"
OUT.mkdir(parents=True, exist_ok=True)

for name, url in PHOTOS.items():
    req = urllib.request.Request(url + "?auto=compress&cs=tinysrgb&w=1600", headers={"User-Agent": "Mozilla/5.0"})
    data = urllib.request.urlopen(req, timeout=90).read()
    im = Image.open(BytesIO(data)).convert("RGB")
    if im.size[0] > 1600:
        im = im.resize((1600, round(im.size[1] * 1600 / im.size[0])), Image.LANCZOS)
    dest = OUT / name
    im.save(dest, quality=82, optimize=True)
    print(dest.name, im.size, f"{dest.stat().st_size // 1024} KB")
