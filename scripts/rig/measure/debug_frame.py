"""Debug one recorded frame: diff, mask and lens centres found, saved side by side to
work/measure/look/<product>-<run>-<i>.png. Usage (no -I):
    C:\\Python313\\python.exe debug_frame.py PRODUCT RUN INDEX [INDEX ...]"""
import json
import os
import sys

import cv2
import numpy as np

import mtools as mt


def main():
    product, run, idx = sys.argv[1], sys.argv[2], [int(x) for x in sys.argv[3:]]
    out_dir = os.path.join(mt.PROJECT, "results", "rig", "measure", product, run)
    with open(os.path.join(out_dir, "summary.json"), encoding="utf-8") as f:
        s = json.load(f)
    with open(os.path.join(out_dir, "run.json"), encoding="utf-8") as f:
        rec = json.load(f)
    aff = mt.Affine(s["mapping"]["M"])
    v = mt.Video(rec["config"]["video"])
    look = os.path.join(mt.PROJECT, "work", "measure", "look")
    os.makedirs(look, exist_ok=True)
    for i in idx:
        img = cv2.imread(os.path.join(mt.PROJECT, rec["frameDir"], f"f_{i:05d}.jpg"))
        gray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)
        n, _ = mt.decode_frame(gray, aff, v.layout)
        g = mt.find_glasses(img, v.frame(n), aff, v.rows[n], debug=True)
        x0, y0, x1, y1 = g["roi"]
        crop = img[y0:y1, x0:x1].copy()
        for (X, Y) in g["lenses"]:
            cv2.circle(crop, (int(X - x0 - .5), int(Y - y0 - .5)), 5, (0, 0, 255), 2)
        t = v.rows[n]
        for key in ("eye_r", "eye_l"):
            X, Y = aff(t[f"{key}_px"], t[f"{key}_py"])
            cv2.drawMarker(crop, (int(X - x0 - .5), int(Y - y0 - .5)), (0, 255, 0), cv2.MARKER_CROSS, 12, 1)
        d = cv2.cvtColor(np.clip(g["diff"].astype(int) * 3, 0, 255).astype(np.uint8), cv2.COLOR_GRAY2BGR)
        m = cv2.cvtColor(g["mask"] * 255, cv2.COLOR_GRAY2BGR)
        sheet = np.hstack([crop, d, m])
        p = os.path.join(look, f"{product}-{run}-{i}.png")
        cv2.imwrite(p, sheet)
        print(i, "frame", n, {k: g.get(k) for k in ("present", "area", "threshold", "lenses", "lens_scores")}, p)


if __name__ == "__main__":
    main()
