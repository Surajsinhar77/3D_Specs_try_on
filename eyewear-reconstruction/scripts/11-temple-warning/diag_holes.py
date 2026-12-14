"""Item 11, DEVELOPMENT ONLY (old EyeBuyDirect frames): lens-opening holes in the side photo.
Prints the enclosed background regions (holes) near the front end of the side photo with their boxes,
and the front photo's visible opening height B_vis (mm, variant C scale) for comparison; writes a picture.
Usage: python diag_holes.py OUT_DIR
"""
import json
import os
import sys

import cv2
import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import sidecam as sc  # noqa: E402
b10 = sc.b10
import shopio  # noqa: E402

DEV_EBD = sorted(os.listdir(os.path.join(shopio.DATA, "eyebuydirect")))


def main(out):
    os.makedirs(out, exist_ok=True)
    for fid in DEV_EBD:
        ph = shopio.photos(fid)
        fi, ring, opens, bc, mf = b10.front_analysis(ph["front"], shopio.scale_input(fid, "C"), "C")
        s = fi["mm_per_px_front"]
        bx = fi["boxes_px"]
        Bv = [(bx[k][3] - bx[k][1]) * s for k in ("L", "R")]
        Av = [(bx[k][2] - bx[k][0]) * s for k in ("L", "R")]
        img = ph["side"]
        m, seg = b10.dark_mask(img)
        xs = np.nonzero(m.any(0))[0]
        x0, x1 = int(xs.min()), int(xs.max())
        holes, lab = b10.enclosed_holes(m)
        zone = x0 + 0.30 * (x1 - x0)
        hs = [h for h in holes if h["box"][0] < zone and h["area"] > 2000]
        hs.sort(key=lambda h: h["box"][0])
        vis = img.copy()
        for h in hs:
            b = h["box"]
            cv2.rectangle(vis, (b[0], b[1]), (b[2], b[3]), (0, 0, 255), 3)
        cv2.imwrite(os.path.join(out, f"{fid}_holes.jpg"), cv2.resize(vis[:, :int(zone) + 50], None, fx=0.5, fy=0.5))
        print(fid, "Bvis_mm", [round(v, 2) for v in Bv], "Avis_mm", [round(v, 2) for v in Av],
              "W_mm", round(fi["W_px"] * s, 1), "c_mm", round(fi["c_px"] * s, 1), "H_front_mm", round(fi["H_front_mm"], 2),
              "holes", [(h["box"], h["area"]) for h in hs])


if __name__ == "__main__":
    main(sys.argv[1])
