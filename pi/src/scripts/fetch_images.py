"""Download the book's pictures listed in assets/images/images.json.

Each entry:  {"id": "rhind", "commons": "Rhind Mathematical Papyrus.jpg", "width": 2400,
              "credit": "...", "license": "Public domain", "source": "https://commons.wikimedia.org/wiki/File:..."}

Pictures come from Wikimedia Commons through Special:FilePath (a plain file request, not the
rate-limited API), one at a time with a pause in between. Existing files are skipped.
Use --only id1,id2 to fetch some entries.
"""
import json
import sys
import time
import urllib.parse
import urllib.request
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
IMG = ROOT / "assets" / "images"
UA = "PiBookPictureFetcher/1.0 (personal, non-commercial educational book)"
# Wikimedia serves thumbnails only at these widths (mediawiki.org/wiki/Common_thumbnail_sizes);
# other widths, and repeated requests for originals, are refused with HTTP 429.
STEPS = [250, 330, 500, 960, 1280, 1920, 3840]


def snap(width: int) -> int:
    return next((w for w in STEPS if w >= width), STEPS[-1])


def fetch(entry: dict) -> Path:
    name = entry["commons"].removeprefix("File:")
    ext = Path(name).suffix.lower().replace(".jpeg", ".jpg")
    if ext in (".tif", ".tiff", ".svg"):
        ext = ".png" if ext == ".svg" else ".jpg"
    out = IMG / f"{entry['id']}{ext}"
    if out.exists() and out.stat().st_size > 1000:
        return out
    q = urllib.parse.quote(name.replace(" ", "_"))
    url = f"https://commons.wikimedia.org/wiki/Special:FilePath/{q}"
    url += f"?width={snap(int(entry.get('width', 1920)))}"
    req = urllib.request.Request(url, headers={"User-Agent": UA})
    for attempt in range(4):
        try:
            with urllib.request.urlopen(req, timeout=60) as r:
                data = r.read()
            out.write_bytes(data)
            return out
        except Exception as e:  # noqa: BLE001
            wait = 20 * (attempt + 1)
            print(f"  retry {entry['id']} in {wait}s ({e})")
            time.sleep(wait)
    raise RuntimeError(f"could not fetch {entry['id']}")


def main() -> None:
    only = None
    if "--only" in sys.argv:
        only = set(sys.argv[sys.argv.index("--only") + 1].split(","))
    entries = json.loads((IMG / "images.json").read_text())
    for e in entries:
        if only and e["id"] not in only:
            continue
        p = fetch(e)
        print(f"ok {e['id']:<28} {p.name} {p.stat().st_size // 1024} KB")
        time.sleep(4)


if __name__ == "__main__":
    main()
