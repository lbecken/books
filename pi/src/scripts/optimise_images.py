"""Make print copies of the book's pictures in build/img: at most 1600 px on the long side
(about 230 dpi across the full width of the page), JPEG quality 82; PNGs with transparency stay PNG.
Only files that are newer than their copy are processed."""
from pathlib import Path

from PIL import Image

SRC = Path(__file__).resolve().parents[2] / "assets" / "images"
OUT = Path(__file__).resolve().parents[1] / "build" / "img"
MAX = 1500

OUT.mkdir(parents=True, exist_ok=True)
SKIP = {"rhind-section.png"}  # replaced by rhind-section.jpg (scripts/process_images.sh)
n = 0
for p in sorted(SRC.iterdir()):
    if p.suffix.lower() not in (".jpg", ".jpeg", ".png") or p.name in SKIP:
        continue
    out = OUT / p.name
    if out.exists() and out.stat().st_mtime >= p.stat().st_mtime:
        continue
    im = Image.open(p)
    im.thumbnail((MAX, MAX), Image.LANCZOS)
    if p.suffix.lower() == ".png" and im.mode in ("RGBA", "LA", "P"):
        im.save(out, optimize=True)
    elif p.suffix.lower() == ".png":
        im.convert("L" if im.mode == "L" else "RGB").save(out, optimize=True)
    else:
        im.convert("RGB").save(out, quality=80, optimize=True, progressive=False)
    n += 1
print(f"optimised {n} picture(s) into build/img")
