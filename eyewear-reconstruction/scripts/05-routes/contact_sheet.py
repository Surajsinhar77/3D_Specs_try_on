"""Item 5: one contact sheet of the 12 BUILD renders (on white), to look at the frame's pose before
designing the part model's pose search. Held-out views are not shown.

Usage: python contact_sheet.py
Writes results/05-routes/build_views_sheet.png
"""
import os
import sys

import cv2
import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import common as C  # noqa: E402

tiles = []
for i in C.BUILD:
    im = C.rgba(i).astype(np.float32)
    a = im[:, :, 3:4] / 255.0
    rgb = im[:, :, :3] * a + 255 * (1 - a)
    t = cv2.resize(rgb.astype(np.uint8), (256, 256))
    cv2.putText(t, f"v{i}", (5, 20), cv2.FONT_HERSHEY_SIMPLEX, 0.6, (0, 0, 0), 2)
    tiles.append(t)
rows = [np.hstack(tiles[k:k + 6]) for k in (0, 6)]
cv2.imwrite(os.path.join(C.RES, "build_views_sheet.png"), np.vstack(rows))
