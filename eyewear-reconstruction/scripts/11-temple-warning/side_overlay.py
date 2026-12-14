"""Item 11: side-photo overlay with the fitted perspective camera: projected front outline (blue),
near temple trace (red), far temple trace (green), the near temple's 3D path re-projected (yellow),
and the hinge plane points (magenta). INTERNAL R&D ONLY (contains the shop photo).
Usage: python side_overlay.py FRAME_ID VARIANT OUT_DIR
Writes OUT_DIR/FRAME_ID_VARIANT_side11.jpg.
"""
import json
import os
import sys

import cv2
import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import build11  # noqa: E402  (sets the data roots)
import posefit as pf  # noqa: E402

b10 = build11.b10
shopio = build11.shopio


def main(fid, variant, out_dir):
    b = json.load(open(os.path.join(out_dir, f"{fid}_{variant}_build.json"), encoding="utf-8"))
    pers = b["side"].get("persp", {})
    ph = shopio.photos(fid)
    img = ph["side"].copy()
    if pers.get("status") == "fitted":
        fi, ring, opens, bc, mf = b10.front_analysis(ph["front"], shopio.scale_input(fid, variant), variant)
        polys = pf.RingCloud(ring, fi["mm_per_px_front"], fi["u0"], fi["v_nose"], b10.P["DEPTH"] / 2.0)
        target = np.array([0.0, float(np.mean(polys.P[:, 1])), 0.0])
        if len(pers["params"]) > 7:
            polys = pf.wrapped(polys, pers["params"][7])
        X = polys.P[::7]

        cam = pf.Cam(pers["params"], pers["side"], target)
        uv, _ = cam.project(X)
        for u, v in uv:
            cv2.circle(img, (int(u), int(v)), 4, (255, 80, 0), -1)
        xT, zh, side = pers["xT_mm"], pers["z_hinge_mm"], pers["side"]
        for sgn, col in ((1, (255, 0, 255)), (-1, (200, 0, 200))):
            hp = np.array([[sgn * side * xT, y, zh] for y in np.linspace(-10, 30, 9)])
            for u, v in cam.project(hp)[0]:
                cv2.circle(img, (int(u), int(v)), 6, col, 2)
    tp = os.path.join(out_dir, f"{fid}_{variant}_trace.npy")
    if os.path.exists(tp):
        for u, v in np.load(tp)[::3]:
            cv2.circle(img, (int(u), int(v)), 3, (0, 0, 255), -1)
    fp = os.path.join(out_dir, f"{fid}_{variant}_far.npy")
    if os.path.exists(fp):
        for u, v in np.load(fp)[::3]:
            cv2.circle(img, (int(u), int(v)), 3, (0, 200, 0), -1)
    out = os.path.join(out_dir, f"{fid}_{variant}_side11.jpg")
    cv2.imwrite(out, cv2.resize(img, (1200, int(img.shape[0] * 1200 / img.shape[1]))), [cv2.IMWRITE_JPEG_QUALITY, 85])
    return out


if __name__ == "__main__":
    print(main(sys.argv[1], sys.argv[2], sys.argv[3]))
