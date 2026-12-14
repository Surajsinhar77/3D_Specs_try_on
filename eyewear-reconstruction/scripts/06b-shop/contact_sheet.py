"""Make one contact sheet (scratch, for looking) of all images in a frame folder.

Usage: C:\\Python313\\python.exe -I contact_sheet.py FRAME_DIR OUT.jpg [TILE_WIDTH]
Each image is scaled to TILE_WIDTH (default 600) wide, drawn on white, with its file name
written above it. Two tiles per row.
"""
import os
import sys

from PIL import Image, ImageDraw

d, out = sys.argv[1], sys.argv[2]
tw = int(sys.argv[3]) if len(sys.argv) > 3 else 600
files = sorted(f for f in os.listdir(d) if f.lower().endswith((".jpg", ".jpeg", ".png", ".webp")))
tiles = []
for f in files:
    im = Image.open(os.path.join(d, f))
    if im.mode in ("RGBA", "LA", "P"):
        im = im.convert("RGBA")
        bg = Image.new("RGBA", im.size, (200, 230, 200, 255))  # light green behind transparent parts
        bg.alpha_composite(im)
        im = bg
    im = im.convert("RGB")
    h = int(im.size[1] * tw / im.size[0])
    tiles.append((f, im.resize((tw, h))))
cols = 2
rows = (len(tiles) + cols - 1) // cols
th = max(t[1].size[1] for t in tiles) + 20
sheet = Image.new("RGB", (cols * tw + 10, rows * th), "white")
dr = ImageDraw.Draw(sheet)
for i, (f, im) in enumerate(tiles):
    x, y = (i % cols) * (tw + 10), (i // cols) * th
    dr.text((x + 4, y + 2), f, fill=(255, 0, 0))
    sheet.paste(im, (x, y + 18))
sheet.save(out, quality=80)
print(out, len(tiles))
