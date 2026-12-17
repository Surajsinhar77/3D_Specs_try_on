"""Temple check 1 (2026-12-15): the Zenni side photos stacked in one sheet, with a red line on any border the frame
touches, to see by eye whether the temple tip is cut. Writes results/15-temple/checks/zenni_side_sheet.jpg."""
import json, pathlib
import cv2, numpy as np

ROOT = pathlib.Path(__file__).resolve().parents[2]
OUT = ROOT / "results/15-temple/checks"; OUT.mkdir(parents=True, exist_ok=True)
tiles = []
for sz in sorted((ROOT / "data").glob("shop-frames/zenni/*/sizes.json")):
    j = json.loads(sz.read_text(encoding="utf-8"))
    p = [x for x in j["photos"] if x["view"] == "side"][0]
    img = cv2.imread(str(sz.parent / p["file"])); H, W = img.shape[:2]
    bg = np.median(np.concatenate([img[0], img[-1], img[:, 0], img[:, -1]]), axis=0)
    obj = np.linalg.norm(img.astype(float) - bg, axis=2) > 60
    if obj[:, :2].any(): img[:, :6] = (0, 0, 255)
    if obj[:, -2:].any(): img[:, -6:] = (0, 0, 255)
    if obj[:2].any(): img[:6] = (0, 0, 255)
    if obj[-2:].any(): img[-6:] = (0, 0, 255)
    t = cv2.resize(img, (1200, int(H * 1200 / W)))
    cv2.putText(t, j["product_id"], (10, 40), cv2.FONT_HERSHEY_SIMPLEX, 1.2, (255, 0, 0), 3)
    tiles.append(np.vstack([t, np.full((12, 1200, 3), 255, np.uint8)]))
cv2.imwrite(str(OUT / "zenni_side_sheet.jpg"), np.vstack(tiles))
print("ok", len(tiles))
