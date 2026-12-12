"""Print prepress: resample each image to the resolution it needs at its placed size.

Input: a JSON file {absolute image path: pixel width needed at the target ppi}.
Output (stdout): JSON {absolute image path: absolute path of the file to use}.

The originals in assets/images are never touched. Derivatives go to src/build/img-print/
and are only made when they save real space: an image already near the needed width is used
as it is. Photographic PNGs without transparency become high-quality JPEGs.
"""
import json
import subprocess
import sys
from pathlib import Path

OUT = Path(__file__).resolve().parent.parent / "build" / "img-print"
QUALITY = 92


def identify(p: Path):
    out = subprocess.run(["identify", "-format", "%w %h %[channels] %[opaque]\n", str(p) + "[0]"],
                         capture_output=True, text=True, check=True).stdout.split()
    return int(out[0]), int(out[1]), out[2], out[3].lower() == "true"


def main():
    need = json.loads(Path(sys.argv[1]).read_text())
    OUT.mkdir(parents=True, exist_ok=True)
    result, saved = {}, 0
    for src, want in need.items():
        p = Path(src)
        if not p.exists():
            continue
        w, h, channels, opaque = identify(p)
        target = min(w, int(round(want)))
        is_png = p.suffix.lower() == ".png"
        photo_png = is_png and opaque and p.stat().st_size > 400_000
        if target >= w * 0.9 and not photo_png:
            result[src] = src
            continue
        ext = ".jpg" if (not is_png or photo_png) else ".png"
        dst = OUT / f"{p.stem}-{target}{ext}"
        if not dst.exists() or dst.stat().st_mtime < p.stat().st_mtime:
            cmd = ["convert", str(p) + "[0]", "-filter", "Lanczos"]
            if target < w:
                cmd += ["-resize", f"{target}x"]
            if ext == ".jpg":
                cmd += ["-quality", str(QUALITY), "-sampling-factor", "1x1", "-strip"]
            cmd.append(str(dst))
            subprocess.run(cmd, check=True)
        if dst.stat().st_size >= p.stat().st_size:
            result[src] = src
            continue
        saved += p.stat().st_size - dst.stat().st_size
        result[src] = str(dst)
    print(json.dumps(result))
    print(f"prepress: {sum(1 for k, v in result.items() if k != v)} of {len(result)} images resampled, "
          f"{saved / 1e6:.1f} MB saved", file=sys.stderr)


if __name__ == "__main__":
    main()
