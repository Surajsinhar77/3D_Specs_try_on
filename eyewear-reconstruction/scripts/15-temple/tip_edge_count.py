"""For each side photo: object pixels in the 2 border columns at the tip end (after orienting front-left), and the
temple band height. A cut tip leaves a cross-section on the border about as tall as the temple; a whole tip that
only comes close leaves a few px."""
import json, pathlib
import cv2, numpy as np

ROOT = pathlib.Path(__file__).resolve().parents[2]
for sz in sorted((ROOT / "data").glob("shop-frames*/*/*/sizes.json")):
    j = json.loads(sz.read_text(encoding="utf-8")); p = [x for x in j["photos"] if x["view"] == "side"][0]
    img = cv2.imread(str(sz.parent / p["file"])); H, W = img.shape[:2]
    bg = np.median(np.concatenate([img[0], img[-1], img[:, 0], img[:, -1]]), axis=0)
    obj = np.linalg.norm(img.astype(float) - bg, axis=2) > 60
    colh = obj.sum(axis=0)
    if not (colh[: W // 3].max() >= colh[-W // 3:].max()):
        obj = obj[:, ::-1]
    xs = np.nonzero(obj.any(axis=0))[0]; x0, x1 = xs.min(), xs.max(); L = x1 - x0
    band = np.median([obj[:, x].sum() for x in range(x0 + int(0.4 * L), x0 + int(0.55 * L))])
    edge = int(obj[:, -2:].any(axis=1).sum())
    print(f"{j['product_name'][-14:]:14s} edge_px {edge:4d} band_px {band:5.1f} ratio {edge / band:.2f}")
