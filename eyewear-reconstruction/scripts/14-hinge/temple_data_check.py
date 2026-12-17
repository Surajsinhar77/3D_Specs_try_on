"""Temple input data check (2026-12-15): for each spec's side photo, does the object touch the photo border
(left, right, top, bottom)? Uses the same object mask as side_measure.py (colour distance to background > 60)."""
import json, pathlib
import cv2, numpy as np

ROOT = pathlib.Path(__file__).resolve().parents[2]
for sz in sorted((ROOT / "data").glob("shop-frames*/*/*/sizes.json")):
    j = json.loads(sz.read_text(encoding="utf-8"))
    p = [x for x in j["photos"] if x["view"] == "side"][0]
    img = cv2.imread(str(sz.parent / p["file"])); H, W = img.shape[:2]
    bg = np.median(np.concatenate([img[0], img[-1], img[:, 0], img[:, -1]]), axis=0)
    obj = np.linalg.norm(img.astype(float) - bg, axis=2) > 60
    t = {"left": obj[:, :2].any(), "right": obj[:, -2:].any(), "top": obj[:2].any(), "bottom": obj[-2:].any()}
    print(f'{j.get("shop", "")[:5]:5s} {j["product_name"][-14:]:14s} {W}x{H} touches: {[k for k, v in t.items() if v] or "none"}')
