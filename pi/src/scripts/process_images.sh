#!/usr/bin/env bash
# Derived pictures (cut-outs and crops) made from the downloaded originals in assets/images.
# Credits stay those of the original files (see images.json).
set -euo pipefail
cd "$(dirname "$0")/../../assets/images"

# YBC 7289: crop the obverse and remove the black studio background (flood fill from the corners).
convert ybc7289.jpg -crop 800x760+380+40 +repage -alpha set -fuzz 16% -fill none \
  -draw "matte 0,0 floodfill" -draw "matte 799,0 floodfill" -draw "matte 0,759 floodfill" -draw "matte 799,759 floodfill" \
  -channel A -blur 0x1.2 -level 50%,100% +channel /tmp/ybc7289-obverse.png
echo "derived images written"

# Bake a soft shadow under the cut-out and flatten it onto the page colour, as a compact JPEG.
convert /tmp/ybc7289-obverse.png \( +clone -background "#3a2a1a" -shadow 45x14+0+14 \) +swap -background "#FFFDF9" -layers merge +repage \
  -quality 86 ybc7289-obverse.jpg

# The Rhind facsimile is black ink on white: a greyscale JPEG is a fraction of the size of the PNG.
convert rhind-section.png -colorspace Gray -quality 85 rhind-section.jpg
echo "flattened copies written"

# Aryabhata relief (Delhi): keep only the relief panel, without the signage next to it.
convert aryabhata-relief.jpg -crop 1120x1060+30+170 +repage -quality 92 aryabhata-relief-crop.jpg
echo "aryabhata crop written"
