"""Make the 'degraded' input condition of r21 (protocol P.3), fixed seeds.
For each frame ID and the product and ring sets: photo and plate pictures get noise (3 grey levels),
blur (0.7 pixel), exposure x0.85, colour cast (red x1.04, blue x0.94) and JPEG quality 80.
Masks are NOT copied (methods never get masks).
Usage: python degrade.py ID [ID ...]
Writes results/frame3d/renders_degraded/<ID>/<set>/<view>_<photo|plate>.jpg
"""
import os
import sys
import zlib

import cv2
import numpy as np

PROJECT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
SRC = os.path.join(PROJECT, "results", "frame3d", "renders")
DST = os.path.join(PROJECT, "results", "frame3d", "renders_degraded")


def degrade(img, seed):
    rng = np.random.default_rng(seed)
    f = img.astype(np.float32)
    f = cv2.GaussianBlur(f, (0, 0), 0.7)
    f *= 0.85
    f[:, :, 2] *= 1.04   # OpenCV order is BGR: index 2 = red
    f[:, :, 0] *= 0.94
    f += rng.normal(0, 3.0, f.shape)
    return np.clip(f + 0.5, 0, 255).astype(np.uint8)


for fid in sys.argv[1:]:
    n = 0
    for s in sys.argv[0:0] or (("ring_backlit",) if os.environ.get("DEGRADE_SET") == "ring_backlit" else ("product", "ring")):
        sd = os.path.join(SRC, fid, s)
        dd = os.path.join(DST, fid, s)
        os.makedirs(dd, exist_ok=True)
        for name in sorted(os.listdir(sd)):
            if not (name.endswith("_photo.png") or name.endswith("_plate.png")):
                continue
            img = cv2.imread(os.path.join(sd, name), cv2.IMREAD_COLOR)
            seed = zlib.crc32(f"{fid}/{s}/{name}".encode())
            out = degrade(img, seed)
            cv2.imwrite(os.path.join(dd, name.replace(".png", ".jpg")), out, [cv2.IMWRITE_JPEG_QUALITY, 80])
            n += 1
    print(fid, n, "pictures degraded")
