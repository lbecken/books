#!/usr/bin/env python3
"""Prepress image optimizer (modeled on pi-book/pi/src/scripts/prepress_images.py).

Resizes each raster image in build/prepress/ to the exact pixel width needed
for 300 PPI print/zoom fidelity at its largest rendered size on the page,
keeping originals untouched while keeping the 156-page PDF crisp and compact.
"""
import hashlib
import json
import os
import sys
from PIL import Image

need_file = sys.argv[1]
need = json.load(open(need_file, "r", encoding="utf-8"))
out_dir = os.path.join(os.path.dirname(need_file), "prepress")
os.makedirs(out_dir, exist_ok=True)

result = {}
for src_path, req_w in need.items():
    if not os.path.exists(src_path):
        continue
    req_w = int(max(400, round(req_w)))
    try:
        im = Image.open(src_path)
    except Exception:
        result[src_path] = src_path
        continue
    if im.width <= req_w * 1.05:
        result[src_path] = src_path
        continue
    key = hashlib.sha1(f"{src_path}:{req_w}:{os.path.getmtime(src_path)}".encode()).hexdigest()[:12]
    dst = os.path.join(out_dir, f"{key}.jpg")
    if not os.path.exists(dst):
        new_h = max(1, int(round(im.height * (req_w / im.width))))
        im = im.convert("RGB").resize((req_w, new_h), Image.Resampling.LANCZOS)
        im.save(dst, "JPEG", quality=88, optimize=True, progressive=True)
    result[src_path] = dst

print(json.dumps(result))
