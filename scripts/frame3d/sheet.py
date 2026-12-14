"""Make a labelled contact sheet PNG from images.
Usage: python sheet.py OUT.png COLS SCALE IMG1 [IMG2 ...]
       an argument 'LABEL=text' before an image sets that image's label (default: parent/name)."""
import os
import sys

from PIL import Image, ImageDraw

out, cols, scale = sys.argv[1], int(sys.argv[2]), float(sys.argv[3])
items = []
label = None
for a in sys.argv[4:]:
    if a.startswith("LABEL="):
        label = a[6:]
        continue
    items.append((a, label or (os.path.basename(os.path.dirname(os.path.dirname(a))) + "/" + os.path.basename(os.path.dirname(a)) + "/" + os.path.basename(a))))
    label = None
ims = [Image.open(p).convert("RGB") for p, _ in items]
w = int(ims[0].width * scale)
h = int(ims[0].height * scale)
rows = (len(ims) + cols - 1) // cols
sheet = Image.new("RGB", (cols * w, rows * (h + 18)), (255, 255, 255))
d = ImageDraw.Draw(sheet)
for i, (im, (_, lab)) in enumerate(zip(ims, items)):
    r, c = divmod(i, cols)
    sheet.paste(im.resize((w, h)), (c * w, r * (h + 18) + 18))
    d.text((c * w + 4, r * (h + 18) + 3), lab, fill=(0, 0, 0))
os.makedirs(os.path.dirname(out), exist_ok=True)
sheet.save(out)
print(out, sheet.size)
