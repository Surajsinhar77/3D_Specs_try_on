"""Dependency check (2026-12-17): can Pillow (already installed) draw the temple print at a readable size with its OWN
bundled font (no download, no system font copied into a product file)? Prints the Pillow version, the font Pillow uses
for load_default(size), whether the square sign is drawn, and writes a sample to results/23-glb/evidence/font-check.png."""
import pathlib
import PIL
from PIL import Image, ImageDraw, ImageFont

ROOT = pathlib.Path(__file__).resolve().parents[2]
print("Pillow", PIL.__version__)
f = ImageFont.load_default(size=48)
print("font object:", type(f).__name__, getattr(f, "path", None) or getattr(getattr(f, "font", None), "family", None))
img = Image.new("RGBA", (900, 80), (0, 0, 0, 255)); d = ImageDraw.Draw(img)
d.text((10, 10), "BRISTOL 54□19 140 C1", font=f, fill=(235, 235, 235, 255))
sq = Image.new("L", (60, 60), 0); ImageDraw.Draw(sq).text((5, 0), "□", font=f, fill=255)
print("square sign drawn (pixels lit):", sum(1 for p in sq.getdata() if p > 0))
out = ROOT / "results/23-glb/evidence/font-check.png"; img.save(out); print("sample:", out)
