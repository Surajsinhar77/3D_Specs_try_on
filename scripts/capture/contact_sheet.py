"""Make one overview picture of the photos of a capture session (numbered thumbnails), so they can
be looked at in one go.
Usage: python contact_sheet.py SESSION_DIR [COLUMNS] [THUMB_WIDTH] [NUMBERS]
  NUMBERS: optional comma list of photo numbers (e.g. 5,6,11) to show only those, larger.
Writes SESSION_DIR/contact_sheet.jpg, or contact_sheet_sel.jpg when NUMBERS is given (it stays
inside the session folder: the photos may show a face)."""
import os
import sys
from PIL import Image, ImageDraw

d = sys.argv[1]
cols = int(sys.argv[2]) if len(sys.argv) > 2 else 8
tw = int(sys.argv[3]) if len(sys.argv) > 3 else 240
pick = set(int(x) for x in sys.argv[4].split(',')) if len(sys.argv) > 4 else None
th = tw * 9 // 16
files = sorted(f for f in os.listdir(d) if f.endswith('.jpg') and f[:3].isdigit())
if pick:
    files = [f for f in files if int(f[:3]) in pick]
rows = (len(files) + cols - 1) // cols
sheet = Image.new('RGB', (cols * tw, rows * (th + 16)), (20, 20, 20))
draw = ImageDraw.Draw(sheet)
for i, f in enumerate(files):
    im = Image.open(os.path.join(d, f)).convert('RGB')
    im.thumbnail((tw, th))
    x, y = (i % cols) * tw, (i // cols) * (th + 16)
    sheet.paste(im, (x, y))
    draw.text((x + 3, y + th + 2), f[:-4], fill=(255, 255, 0))
out = os.path.join(d, 'contact_sheet_sel.jpg' if pick else 'contact_sheet.jpg')
sheet.save(out, quality=88)
print(f'{len(files)} photos -> {out} ({sheet.size[0]}x{sheet.size[1]})')
