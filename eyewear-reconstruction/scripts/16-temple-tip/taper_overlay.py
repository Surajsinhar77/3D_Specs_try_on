"""Overlay of the taper windows on the three-quarter photo (blue = pre-bend window, red = tip window, green dot = bend),
cropped to the near temple, for the given specs (args: spec name endings). Writes results/16-temple-tip/taper_check.jpg."""
import json, sys, pathlib
import cv2, numpy as np

ROOT = pathlib.Path(__file__).resolve().parents[2]
E = {r["spec"]: r for r in json.loads((ROOT / "results/16-temple-tip/e2/e2.json").read_text(encoding="utf-8"))}
Tp = json.loads((ROOT / "results/16-temple-tip/taper.json").read_text(encoding="utf-8"))["specs"]
tiles = []
for want in sys.argv[1:]:
    spec = next(s for s in E if s.endswith(want))
    r, t = E[spec], Tp[spec]
    if "bend_index" not in t:
        continue
    sz = next((ROOT / "data").glob(f'shop-frames*/*/*-{r["product_id"]}/sizes.json'))
    j = json.loads(sz.read_text(encoding="utf-8")); ph = [x for x in j["photos"] if x["view"] == "three-quarter"][0]
    img = cv2.imread(str(sz.parent / ph["file"]))
    P = np.array(r["xy"]); w = np.array(r["width_px"]); n = len(P); b = t["bend_index"]
    for i in range(max(0, b - int(0.15 * n)), b):
        cv2.circle(img, tuple(P[i]), max(1, int(w[i] / 2)), (255, 0, 0), 1)
    for i in range(int(0.90 * n), n):
        cv2.circle(img, tuple(P[i]), max(1, int(w[i] / 2)), (0, 0, 255), 1)
    cv2.circle(img, tuple(P[b]), 8, (0, 200, 0), -1)
    x0, y0 = P[:, 0].min() - 40, P[:, 1].min() - 60; x1, y1 = P[:, 0].max() + 40, P[:, 1].max() + 60
    c = img[max(0, y0):y1, max(0, x0):x1]
    s = min(800 / c.shape[1], 420 / c.shape[0]); c = cv2.resize(c, (int(c.shape[1] * s), int(c.shape[0] * s)))
    tt = np.full((420, 800, 3), 255, np.uint8); tt[:c.shape[0], :c.shape[1]] = c
    cv2.putText(tt, f'{spec[-12:]} ratio {t["taper_ratio"]}', (6, 28), cv2.FONT_HERSHEY_SIMPLEX, 0.9, (0, 0, 0), 2)
    tiles.append(tt)
tiles += [np.full((420, 800, 3), 255, np.uint8)] * ((-len(tiles)) % 2)
cv2.imwrite(str(ROOT / "results/16-temple-tip/taper_check.jpg"), np.vstack([np.hstack(tiles[i:i + 2]) for i in range(0, len(tiles), 2)]))
print(len(tiles))
