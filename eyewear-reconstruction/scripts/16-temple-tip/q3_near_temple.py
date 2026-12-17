"""Experiment E1 (2026-12-15): isolate the NEAR temple in each three-quarter photo and trace it from its tip back
toward the front. Rules (fixed before the run):
- Object = colour distance to the border-median background > 60.
- The near temple's tip = the rightmost object column (all 29 three-quarter photos show the near temple going right;
  checked by eye on results/16-temple-tip/checks/q3_*.jpg). A photo whose object touches the right border = 'tip cut'.
- Trace from the tip leftward: in each column take the object run nearest the previous centre (within 2 x the run
  height); stop when no run is near, or when the run becomes taller than 2.5 x the median run of the trace so far
  (the front starts), or at 70 % of the object width.
- Per column store centre y and the run's VERTICAL height (up-down size, preserved best in this view).
Writes overlays results/16-temple-tip/e1/<spec>.jpg and e1.json. Read-only on the data."""
import json, pathlib
import cv2, numpy as np

ROOT = pathlib.Path(__file__).resolve().parents[2]
OUT = ROOT / "results/16-temple-tip/e1"; OUT.mkdir(parents=True, exist_ok=True)


def runs(col, gap=3, minlen=2):
    ys = np.nonzero(col)[0]
    if len(ys) == 0:
        return []
    out, s, p = [], ys[0], ys[0]
    for y in ys[1:]:
        if y - p > gap:
            out.append((s, p)); s = y
        p = y
    out.append((s, p))
    return [r for r in out if r[1] - r[0] + 1 >= minlen]


res = []
for sz in sorted((ROOT / "data").glob("shop-frames*/*/*/sizes.json")):
    j = json.loads(sz.read_text(encoding="utf-8"))
    ph = [x for x in j["photos"] if x["view"] == "three-quarter"]
    if not ph:
        continue
    img = cv2.imread(str(sz.parent / ph[0]["file"])); H, W = img.shape[:2]
    bg = np.median(np.concatenate([img[0], img[-1], img[:, 0], img[:, -1]]), axis=0)
    obj = np.linalg.norm(img.astype(float) - bg, axis=2) > 60
    xs = np.nonzero(obj.any(axis=0))[0]; x0, x1 = int(xs.min()), int(xs.max())
    tip_cut = bool(x1 >= W - 3)
    pts = []; prev = None
    for x in range(x1, x0 + int(0.30 * (x1 - x0)), -1):
        rr = runs(obj[:, x])
        if not rr:
            if pts:
                break
            continue
        if prev is None:
            c = max(rr, key=lambda r: r[1]);
        else:
            c = min(rr, key=lambda r: abs((r[0] + r[1]) / 2 - prev[0]))
            if abs((c[0] + c[1]) / 2 - prev[0]) > 2 * max(prev[1], 4):
                break
        h = c[1] - c[0] + 1
        if len(pts) > 30 and h > 2.5 * np.median([p[2] for p in pts]):
            break
        pts.append((x, (c[0] + c[1]) / 2, h)); prev = ((c[0] + c[1]) / 2, h)
    ov = img.copy()
    for x, y, h in pts:
        cv2.line(ov, (x, int(y - h / 2)), (x, int(y + h / 2)), (0, 0, 255), 1)
    cv2.imwrite(str(OUT / (j["product_name"].replace(" ", "_").replace("#", "") + ".jpg")), ov)
    res.append({"spec": j["product_name"], "product_id": j["product_id"], "photo": str(sz.parent / ph[0]["file"]),
                "tip_cut": tip_cut, "trace": [[int(a), round(float(b), 1), int(c)] for a, b, c in pts[::-1]]})
(OUT / "e1.json").write_text(json.dumps(res, indent=1), encoding="utf-8")
for r in res:
    t = r["trace"]
    print(f'{r["spec"][-14:]:14s} cut={r["tip_cut"]!s:5s} trace cols {len(t):4d} median height px {np.median([q[2] for q in t]) if t else 0:.0f}')
