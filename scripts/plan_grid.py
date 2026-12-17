"""Rotate a plan upright, crop a region, enlarge it and overlay a labelled pixel grid.

Usage: grid_crop.py <in.jpg> <rot_ccw_deg> <x0> <y0> <x1> <y1> <zoom> <grid_step> <out.png>
Coordinates are in the upright (rotated) image.
"""
import sys
from PIL import Image, ImageDraw

src, rot, x0, y0, x1, y1, zoom, step, out = sys.argv[1], int(sys.argv[2]), *map(int, sys.argv[3:9]), sys.argv[9]
im = Image.open(src).convert("RGB").rotate(rot, expand=True)
if x1 <= 0: x1 = im.width
if y1 <= 0: y1 = im.height
print("upright size", im.size)
c = im.crop((x0, y0, x1, y1)).resize(((x1 - x0) * zoom, (y1 - y0) * zoom), Image.LANCZOS)
d = ImageDraw.Draw(c)
for x in range((x0 // step + 1) * step, x1, step):
    X = (x - x0) * zoom
    d.line([(X, 0), (X, c.height)], fill=(255, 0, 0) if x % (step * 5) == 0 else (255, 170, 170), width=1)
    if x % (step * 5) == 0 or step * zoom >= 40:
        d.text((X + 2, 2), str(x), fill=(200, 0, 0))
for y in range((y0 // step + 1) * step, y1, step):
    Y = (y - y0) * zoom
    d.line([(0, Y), (c.width, Y)], fill=(0, 0, 255) if y % (step * 5) == 0 else (170, 170, 255), width=1)
    if y % (step * 5) == 0 or step * zoom >= 40:
        d.text((2, Y + 2), str(y), fill=(0, 0, 200))
c.save(out)
print("wrote", out, c.size)
