"""Item 5: overlay a route's GLB on 4 BUILD views (0, 4, 5, 13) to see how well it fits what it was
built from (green = mask only, red = model only, dark yellow = both). Held-out views are not used.

Usage: python build_sheet.py RECON.glb OUT.png
"""
import os
import sys

import cv2
import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import common as C  # noqa: E402

g = C.read_glb(sys.argv[1])
Vs, Ts, off = [], [], 0
for p in g["parts"]:
    Vs.append(p["positions"])
    Ts.append(p["triangles"] + off)
    off += len(p["positions"])
V = C.project_m_to_render(np.vstack(Vs))
T = np.vstack(Ts)
cams = C.cameras()
tiles = []
for i in (0, 4, 5, 13):
    sil = C.silhouette(V, T, cams[i])
    m = C.mask(i)
    vis = np.full((512, 512, 3), 255, np.uint8)
    vis[m] = (0, 200, 0)
    vis[sil & ~m] = (0, 0, 255)
    vis[sil & m] = (0, 120, 120)
    cv2.putText(vis, f"build view {i} IoU {C.iou(sil, m):.3f}", (10, 30), cv2.FONT_HERSHEY_SIMPLEX, 0.7, (0, 0, 0), 2)
    tiles.append(vis)
cv2.imwrite(sys.argv[2], np.hstack(tiles))
