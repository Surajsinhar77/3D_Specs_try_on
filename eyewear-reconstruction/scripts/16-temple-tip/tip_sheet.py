"""Temple-tip check (2026-12-15): crop the tip end of every side photo (last 22% of the object length, full height
of the object there), enlarge, one sheet, for judging BY EYE at zoom: is a separate tip sleeve visible (a material
or colour change, a seam), and how is the end shaped. Writes results/16-temple-tip/checks/tips_1..2.jpg."""
import json, pathlib
import cv2, numpy as np

ROOT = pathlib.Path(__file__).resolve().parents[2]
OUT = ROOT / "results/16-temple-tip/checks"; OUT.mkdir(parents=True, exist_ok=True)
tiles = []
for sz in sorted((ROOT / "data").glob("shop-frames*/*/*/sizes.json")):
    j = json.loads(sz.read_text(encoding="utf-8")); p = [x for x in j["photos"] if x["view"] == "side"][0]
    img = cv2.imread(str(sz.parent / p["file"])); H, W = img.shape[:2]
    bg = np.median(np.concatenate([img[0], img[-1], img[:, 0], img[:, -1]]), axis=0)
    obj = np.linalg.norm(img.astype(float) - bg, axis=2) > 60
    colh = obj.sum(axis=0)
    if not (colh[: W // 3].max() >= colh[-W // 3:].max()):
        img = img[:, ::-1].copy(); obj = obj[:, ::-1]
    xs = np.nonzero(obj.any(axis=0))[0]; x0, x1 = xs.min(), xs.max(); L = x1 - x0
    xa = int(x1 - 0.22 * L)
    ys = np.nonzero(obj[:, xa:x1 + 1].any(axis=1))[0]
    c = img[max(0, ys.min() - 10):min(H, ys.max() + 10), max(0, xa - 10):min(W, x1 + 10)]
    # v2: fit the WHOLE crop into 600 x 450 (v1 cut tall crops at 450 px and hid the tip end, SEEN)
    s = min(600 / c.shape[1], 450 / c.shape[0])
    r = cv2.resize(c, (int(c.shape[1] * s), int(c.shape[0] * s)))
    t = np.full((450, 600, 3), 255, np.uint8); t[:r.shape[0], :r.shape[1]] = r
    cv2.putText(t, j["product_name"][-16:], (6, 28), cv2.FONT_HERSHEY_SIMPLEX, 0.9, (0, 0, 255), 2)
    tiles.append(t)
blank = np.full((450, 600, 3), 255, np.uint8)
for s in range(0, len(tiles), 15):
    part = tiles[s:s + 15] + [blank] * (15 - len(tiles[s:s + 15]))
    cv2.imwrite(str(OUT / f"tips_{s // 15 + 1}.jpg"), np.vstack([np.hstack(part[i:i + 3]) for i in range(0, 15, 3)]))
print(len(tiles))
