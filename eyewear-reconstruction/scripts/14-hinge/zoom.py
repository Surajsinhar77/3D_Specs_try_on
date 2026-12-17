"""Zoom crop of a side overlay around the near front (for checking by eye). Args: spec names."""
import json, pathlib, sys
import cv2

ROOT = pathlib.Path(__file__).resolve().parents[2]
D = ROOT / "results/14-hinge/side"
res = {r["spec"]: r for r in json.loads((D / "side_measure.json").read_text(encoding="utf-8"))}
names = sys.argv[1:] or sorted(res)
tiles = []
for name in names:
    im = cv2.imread(str(D / f"{name}_side.jpg")); r = res[name]
    x0 = r["object_x"][0]; t, b = r["endpiece_top_bottom_px"]
    c = im[max(0, t - 120):t + 260, max(0, x0 - 60):x0 + 520]
    z = cv2.resize(c, (580, 380)); cv2.putText(z, name, (6, 30), cv2.FONT_HERSHEY_SIMPLEX, 1, (0, 0, 255), 2)
    tiles.append(z)
import numpy as np
blank = np.full((380, 580, 3), 255, np.uint8)
for s in range(0, len(tiles), 12):
    p = tiles[s:s + 12] + [blank] * (12 - len(tiles[s:s + 12]))
    cv2.imwrite(str(D / f"zoomsheet_{s // 12 + 1}.jpg"), np.vstack([np.hstack(p[i:i + 3]) for i in range(0, 12, 3)]))
print("ok", len(tiles))
