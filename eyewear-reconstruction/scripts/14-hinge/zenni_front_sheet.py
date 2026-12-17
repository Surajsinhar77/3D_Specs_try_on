"""Hinge check 1b: sheet of the outer ends of the 8 Zenni front photos, to see rivet marks on the front face."""
import json, pathlib
import cv2
import numpy as np

ROOT = pathlib.Path(__file__).resolve().parents[2]
OUT = ROOT / "results" / "14-hinge" / "sheets"
tiles = []
for s in sorted((ROOT / "data").glob("shop-frames/zenni/*/sizes.json")):
    j = json.loads(s.read_text(encoding="utf-8"))
    p = [x for x in j["photos"] if x["view"] == "front"][0]
    img = cv2.imread(str(s.parent / p["file"])); H, W = img.shape[:2]
    cw = int(W * 0.2)
    t = np.hstack([img[:, :cw], np.full((H, 6, 3), 255, np.uint8), img[:, W - cw:]])
    t = cv2.resize(t, (1000, int(t.shape[0] * 1000 / t.shape[1])))
    cv2.putText(t, j["product_id"], (8, 30), cv2.FONT_HERSHEY_SIMPLEX, 1, (0, 0, 255), 2)
    tiles.append(t)
h = max(t.shape[0] for t in tiles)
tiles = [np.vstack([t, np.full((h - t.shape[0], 1000, 3), 255, np.uint8)]) for t in tiles]
rows = [np.hstack(tiles[i:i + 2]) for i in range(0, 8, 2)]
cv2.imwrite(str(OUT / "zenni_front_ends.jpg"), np.vstack(rows))
print("ok")
