"""Hypothesis test (2026-12-16; new script, nothing existing changed): the low tip widths come from the skeleton
running into the grey contact shadow under the tip. Per spec: grey level at the skeleton points of the last 10 % of
the path vs the 50-60 % window (the arm itself). Shadow pixels are much lighter than the arm (frames are dark)."""
import json, pathlib
import cv2, numpy as np

ROOT = pathlib.Path(__file__).resolve().parents[2]
E = json.loads((ROOT / "results/16-temple-tip/e2/e2.json").read_text(encoding="utf-8"))
print("spec           | grey arm (50-60 %) | grey tip (90-100 %) | share of tip points lighter than arm + 40 | width ratio 90-100/80-90")
for r in E:
    if "xy" not in r:
        continue
    sz = next((ROOT / "data").glob(f'shop-frames*/*/*-{r["product_id"]}/sizes.json'))
    j = json.loads(sz.read_text(encoding="utf-8")); ph = [x for x in j["photos"] if x["view"] == "three-quarter"][0]
    g = cv2.cvtColor(cv2.imread(str(sz.parent / ph["file"])), cv2.COLOR_BGR2GRAY).astype(float)
    P = np.array(r["xy"]); w = np.array(r["width_px"]); n = len(P)
    if n < 50:
        continue
    arm = np.median([g[y, x] for x, y in P[int(0.5 * n):int(0.6 * n)]])
    tipg = np.array([g[y, x] for x, y in P[int(0.9 * n):]])
    light = float(np.mean(tipg > arm + 40))
    wr = np.median(w[int(0.9 * n):]) / np.median(w[int(0.8 * n):int(0.9 * n)])
    flag = "  <- shadow?" if light > 0.2 else ""
    print(f"{r['spec'][-14:]:14s} | {arm:6.0f} | {np.median(tipg):6.0f} | {light:5.2f} | {wr:5.2f}{flag}")
