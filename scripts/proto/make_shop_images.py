# r19 (2026-12-11): four stand-in product photos for the shop page test (shop.html).
# They only stand for the weight of a seller's product images (JPEG, 1000x750, with texture so
# that they do not compress to nothing). Drawn here, not taken from anywhere.
# Usage: C:\Python313\python.exe scripts\proto\make_shop_images.py
import os
import numpy as np
from PIL import Image, ImageDraw

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, 'gesture-tryon', 'shop-img')
os.makedirs(OUT, exist_ok=True)
rng = np.random.default_rng(19)
W, H = 1000, 750
for k in range(4):
    yy, xx = np.mgrid[0:H, 0:W]
    base = np.stack([200 + 30 * np.sin(xx / (90 + 20 * k)), 205 + 25 * np.cos(yy / (70 + 15 * k)),
                     210 + 20 * np.sin((xx + yy) / 150)], axis=-1)
    base += rng.normal(0, 9, size=base.shape)
    img = Image.fromarray(np.clip(base, 0, 255).astype(np.uint8))
    d = ImageDraw.Draw(img)
    cx, cy, r = W // 2, H // 2, 120
    for dx in (-170, 170):   # a plain drawn frame: two rims and a bridge
        d.ellipse([cx + dx - r, cy - r, cx + dx + r, cy + r], outline=(30, 30, 35), width=14)
    d.arc([cx - 60, cy - 70, cx + 60, cy + 10], 200, 340, fill=(30, 30, 35), width=12)
    d.line([cx - 290, cy - 30, cx - 470, cy - 60], fill=(30, 30, 35), width=12)
    d.line([cx + 290, cy - 30, cx + 470, cy - 60], fill=(30, 30, 35), width=12)
    path = os.path.join(OUT, f'product-{k + 1}.jpg')
    img.save(path, quality=88)
    print(path, os.path.getsize(path))
