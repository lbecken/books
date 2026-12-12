"""Download the book's pictures listed in assets/images/images.json, at the best quality available.

Each entry:  {"id": "...", "commons": "File name.jpg", "orig": [w, h], "credit": "...", "license": "...",
              "source": "https://commons.wikimedia.org/wiki/File:..."}

Wikimedia Commons refuses automated downloads of original files from this machine (HTTP 429) and
serves thumbnails only at standard widths (mediawiki.org/wiki/Common_thumbnail_sizes). A request for a
width at or above the original's is redirected to the original and refused. So each picture is fetched
at the LARGEST standard width SMALLER than its original width, capped at 1920 px. The original remains
available at the "source" page should a higher-resolution copy be wanted later.

Options:  --only id1,id2   fetch some entries
          --upgrade        re-fetch files that are smaller than the best available width
"""
import io
import json
import sys
import time
import urllib.parse
import urllib.request
from pathlib import Path

from PIL import Image

ROOT = Path(__file__).resolve().parents[2]
IMG = ROOT / "assets" / "images"
UA = "PiBookPictureFetcher/1.0 (personal, non-commercial educational book)"
STEPS = [250, 330, 500, 960, 1280, 1920, 3840]
MAX_STEP = 1920   # about 270-300 dpi across a full A4 page: print quality for a personal book


def candidates(orig_w):
    """Standard widths to try, best first."""
    steps = [s for s in STEPS if s <= MAX_STEP]
    if orig_w:
        ok = [s for s in steps if s < orig_w]
        return list(reversed(ok)) or [steps[0]]
    return list(reversed(steps))


def out_path(entry):
    name = entry["commons"].removeprefix("File:")
    ext = Path(name).suffix.lower().replace(".jpeg", ".jpg")
    if ext in (".tif", ".tiff", ".djvu", ".pdf"):
        ext = ".jpg"          # thumbnails of these come back as JPEG
    if ext == ".svg":
        ext = ".png"
    return IMG / f"{entry['id']}{ext}"


def get(url):
    req = urllib.request.Request(url, headers={"User-Agent": UA})
    with urllib.request.urlopen(req, timeout=120) as r:
        return r.read()


def fetch(entry, upgrade=False):
    out = out_path(entry)
    widths = candidates((entry.get("orig") or [None])[0])
    if out.exists() and out.stat().st_size > 1000:
        have = Image.open(out).size[0]
        if not upgrade or have >= widths[0] or entry.get("keep"):
            return out, have, "kept"
    name = entry["commons"].removeprefix("File:").replace(" ", "_")
    base = f"https://commons.wikimedia.org/wiki/Special:FilePath/{urllib.parse.quote(name)}"
    last = None
    for w in widths:
        for attempt in range(3):
            try:
                data = get(f"{base}?width={w}")
                im = Image.open(io.BytesIO(data))
                im.load()
                out.write_bytes(data)
                return out, im.size[0], f"fetched at {w}"
            except Exception as e:  # noqa: BLE001
                last = e
                if "429" in str(e) and attempt == 0:
                    # 429 at a width >= the original means 'original refused': try the next smaller width
                    break
                time.sleep(15 * (attempt + 1))
        time.sleep(3)
    raise RuntimeError(f"could not fetch {entry['id']}: {last}")


def main():
    only = None
    if "--only" in sys.argv:
        only = set(sys.argv[sys.argv.index("--only") + 1].split(","))
    upgrade = "--upgrade" in sys.argv
    entries = json.loads((IMG / "images.json").read_text())
    for e in entries:
        if e.get("local"):          # made for the book (renders, processed crops): nothing to download
            continue
        if only and e["id"] not in only:
            continue
        p, w, how = fetch(e, upgrade)
        print(f"{how:<16} {e['id']:<26} {p.name:<28} {w} px wide")
        if how.startswith("fetched"):
            time.sleep(5)


if __name__ == "__main__":
    main()
