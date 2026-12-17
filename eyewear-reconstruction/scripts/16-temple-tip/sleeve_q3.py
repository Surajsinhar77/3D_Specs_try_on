"""Experiment E4 (2026-12-15): sleeve rule on the ISOLATED near temple of the three-quarter photo (e2.json path).
Colour = chroma only (Lab a*, b*: ignores white logos, black text and shine, which change lightness), median over
the pixels within 0.3 x width of the path: last 10 % of the path vs 40-60 %. CIE76 chroma distance > 15 -> visible
change. Compared with the by-eye result (no sleeve visible on 29)."""
import json, pathlib
import cv2, numpy as np

ROOT = pathlib.Path(__file__).resolve().parents[2]
E = json.loads((ROOT / "results/16-temple-tip/e2/e2.json").read_text(encoding="utf-8"))
for r in E:
    if "xy" not in r:
        print(f'{r["spec"][-14:]:14s} unclear (no isolated temple)'); continue
    sz = next((ROOT / "data").glob(f'shop-frames*/*/*-{r["product_id"]}/sizes.json'))
    j = json.loads(sz.read_text(encoding="utf-8")); ph = [x for x in j["photos"] if x["view"] == "three-quarter"][0]
    lab = cv2.cvtColor(cv2.imread(str(sz.parent / ph["file"])), cv2.COLOR_BGR2LAB).astype(float)
    P = np.array(r["xy"]); w = np.array(r["width_px"]); n = len(P)

    def med(a, b):
        vals = []
        for (x, y), wd in zip(P[int(a * n):int(b * n)], w[int(a * n):int(b * n)]):
            k = max(1, int(0.3 * wd / 2)); vals.append(lab[y - k:y + k + 1, x - k:x + k + 1, 1:].reshape(-1, 2))
        return np.median(np.vstack(vals), axis=0) if vals else None
    e, m = med(0.90, 1.0), med(0.40, 0.60)
    if e is None or m is None or n < 50:
        print(f'{r["spec"][-14:]:14s} unclear (path too short: {n})'); continue
    d = float(np.linalg.norm(e - m))
    # pattern guard (added after the first run flagged Botanist, a multicolour temple): chroma spread inside the
    # mid region = distance from the median, 90th percentile; a temple that varies this much by itself is 'patterned'
    vals = []
    for (x, y), wd in zip(P[int(0.4 * n):int(0.6 * n)], w[int(0.4 * n):int(0.6 * n)]):
        k = max(1, int(0.3 * wd / 2)); vals.append(lab[y - k:y + k + 1, x - k:x + k + 1, 1:].reshape(-1, 2))
    v = np.vstack(vals); spread = float(np.percentile(np.linalg.norm(v - np.median(v, axis=0), axis=1), 90))
    verdict = "unclear (patterned temple)" if spread > 15 else ("VISIBLE CHANGE" if d > 15 else "not visible")
    print(f'{r["spec"][-14:]:14s} chroma distance {d:5.1f}  mid spread {spread:5.1f} -> {verdict}')
