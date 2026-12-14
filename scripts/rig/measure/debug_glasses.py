"""Debug helper: draw two rings on a synthetic screen and save the diff and mask pictures
to work/measure/debug/. Usage: C:\\Python313\\python.exe debug_glasses.py"""
import os

import cv2
import numpy as np

import mtools as mt

out = os.path.join(mt.PROJECT, "work", "measure", "debug")
os.makedirs(out, exist_ok=True)
v = mt.Video("head-v1-front")
n = 400
src = v.frame(n)
s = 2.2
true = mt.Affine([[-s, 0, 640 * s], [0, s, -260.0]])
screen = cv2.warpAffine(src, true.cv_matrix(), (1408, 700), flags=cv2.INTER_LINEAR)
r = v.rows[n]
S = r["eye_dist_px"]
for key in ("eye_r", "eye_l"):
    x, y = true(r[f"{key}_px"] + 3.0, r[f"{key}_py"] - 2.0)
    cv2.ellipse(screen, (int(round((x - 0.5) * 16)), int(round((y - 0.5) * 16))),
                (int(0.34 * S * s * 16), int(0.28 * S * s * 16)), 0, 0, 360, (20, 20, 20),
                max(2, int(0.06 * S * s)), cv2.LINE_AA, 4)
g = mt.find_glasses(screen, src, true, r, debug=True)
print({k: g.get(k) for k in ("present", "area", "lenses", "roi", "threshold", "lens_scores", "S")})
for key in ("eye_r", "eye_l"):
    print(key, "drawn at", true(r[f"{key}_px"] + 3.0, r[f"{key}_py"] - 2.0))
cv2.imwrite(os.path.join(out, "screen.png"), screen)
cv2.imwrite(os.path.join(out, "diff.png"), g["diff"])
cv2.imwrite(os.path.join(out, "mask.png"), g["mask"] * 255)
