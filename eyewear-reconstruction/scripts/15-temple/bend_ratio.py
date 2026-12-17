"""Temple check 2 (2026-12-15): bend ratio = straight part / whole temple, both measured ALONG the temple centre line
in the side photo (pixels; a ratio has no units). Rules fixed before the run:
- Orient: front on the left (flip if the tallest end is on the right). Object = colour distance to background > 60.
- Seed: columns 35% to 60% of the object length; merge runs with gaps < 8 px; columns with 2 runs -> two temples
  (upper = far, lower = near); with 1 run -> one temple. Straight line fitted (least squares, refit without > 3 px).
- Track each temple to the right from 35%: in each column take the run whose centre is nearest the predicted y
  (last 15 points' slope); stop when no run is within 2 band widths. Centre line smoothed (moving average 15 px).
- Bend start = first x where the centre is more than 0.6 band widths below the straight line and stays so for 30
  columns.
- Straight length = from the front end x0 to the bend along the line; drop length = path length of the centre line
  from the bend to the last tracked column. Ratio = straight / (straight + drop).
- Perspective test: on EyeBuyDirect (two temples of the same shape), |ratio_near - ratio_far| shows how much the
  angled view distorts the ratio. Zenni true side views (one temple) are the reference.
Writes results/15-temple/checks/bend/<spec>.jpg, bend_ratio.json. Read-only on the data."""
import json, pathlib
import cv2, numpy as np

ROOT = pathlib.Path(__file__).resolve().parents[2]
OUT = ROOT / "results/15-temple/checks/bend"; OUT.mkdir(parents=True, exist_ok=True)
CUT_TIP = {"125221", "2025621", "220421"}   # check 1, by eye


def runs(col, gap=8, minlen=3):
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


def fit(xs, ys):
    xs, ys = np.asarray(xs, float), np.asarray(ys, float)
    a, b = np.polyfit(xs, ys, 1); keep = np.abs(ys - (a * xs + b)) <= 3
    return np.polyfit(xs[keep], ys[keep], 1)


def track(obj, x_start, a, b, band, x_end):
    pts = []
    for x in range(x_start, x_end + 1):
        if len(pts) >= 15:
            p = np.array(pts[-15:]); s = np.polyfit(p[:, 0], p[:, 1], 1); pred = s[0] * x + s[1]
        else:
            pred = a * x + b
        rr = runs(obj[:, x])
        if not rr:
            break
        c = min(rr, key=lambda r: abs((r[0] + r[1]) / 2 - pred))
        yc = (c[0] + c[1]) / 2
        if abs(yc - pred) > 2 * band:
            break
        pts.append((x, yc))
    return np.array(pts, float)


def measure(name, pid, path):
    img = cv2.imread(str(path)); H, W = img.shape[:2]
    bg = np.median(np.concatenate([img[0], img[-1], img[:, 0], img[:, -1]]), axis=0)
    obj = np.linalg.norm(img.astype(float) - bg, axis=2) > 60
    colh = obj.sum(axis=0)
    if not (colh[: W // 3].max() >= colh[-W // 3:].max()):
        img = img[:, ::-1].copy(); obj = obj[:, ::-1]
    xs = np.nonzero(obj.any(axis=0))[0]; x0, x1 = int(xs.min()), int(xs.max()); L = x1 - x0
    seeds = {"upper": ([], [], []), "lower": ([], [], [])}; ones = ([], [], [])
    for x in range(x0 + int(0.35 * L), x0 + int(0.60 * L)):
        rr = runs(obj[:, x])
        if len(rr) == 2:
            for key, r in zip(("upper", "lower"), rr):
                seeds[key][0].append(x); seeds[key][1].append((r[0] + r[1]) / 2); seeds[key][2].append(r[1] - r[0] + 1)
        elif len(rr) == 1:
            ones[0].append(x); ones[1].append((rr[0][0] + rr[0][1]) / 2); ones[2].append(rr[0][1] - rr[0][0] + 1)
    temples = {}
    use = {"far": seeds["upper"], "near": seeds["lower"]} if len(seeds["lower"][0]) >= len(ones[0]) else {"single": ones}
    ov = img.copy()
    for key, (sx, sy, sw) in use.items():
        if len(sx) < 30:
            continue
        a, b = fit(sx, sy); band = float(np.median(sw))
        pts = track(obj, sx[0], a, b, band, x1)
        if len(pts) < 50:
            continue
        sm = np.convolve(pts[:, 1], np.ones(15) / 15, mode="same"); sm[:7] = pts[:7, 1]; sm[-7:] = pts[-7:, 1]
        dev = sm - (a * pts[:, 0] + b)
        below = dev > 0.6 * band
        k = next((i for i in range(len(below) - 30) if below[i:i + 30].all()), None)
        if k is None:
            temples[key] = {"status": "no bend found"}; continue
        xb = pts[k, 0]; yb = a * xb + b
        straight = float(np.hypot(xb - x0, yb - (a * x0 + b)))
        seg = np.stack([pts[k:, 0], sm[k:]], 1); drop = float(np.sum(np.hypot(*np.diff(seg, axis=0).T)))
        temples[key] = {"band_px": band, "bend_x": float(xb), "end_x": float(pts[-1, 0]), "straight_px": round(straight, 1),
                        "drop_px": round(drop, 1), "ratio": round(straight / (straight + drop), 3),
                        "end_at_object_end": bool(pts[-1, 0] >= x1 - 5)}
        cv2.line(ov, (x0, int(a * x0 + b)), (int(xb), int(yb)), (255, 0, 0), 3)
        cv2.polylines(ov, [seg.astype(np.int32).reshape(-1, 1, 2)], False, (0, 0, 255), 3)
        cv2.circle(ov, (int(xb), int(yb)), 12, (0, 200, 0), -1)
    cv2.imwrite(str(OUT / f"{name.replace(' ', '_').replace('#', '')}.jpg"), ov)
    return {"spec": name, "product_id": pid, "tip_cut": pid in CUT_TIP, "object_length_px": L, "temples": temples}


res = []
for sz in sorted((ROOT / "data").glob("shop-frames*/*/*/sizes.json")):
    j = json.loads(sz.read_text(encoding="utf-8"))
    p = [x for x in j["photos"] if x["view"] == "side"][0]
    res.append(measure(j["product_name"], j["product_id"], sz.parent / p["file"]))
(OUT / "bend_ratio.json").write_text(json.dumps(res, indent=1), encoding="utf-8")
for r in res:
    t = r["temples"]
    print(f'{r["spec"][-14:]:14s} cut={r["tip_cut"]!s:5s}',
          " | ".join(f'{k}: {v.get("ratio", v.get("status"))} end_ok={v.get("end_at_object_end")}' for k, v in t.items()),
          f'| diff={abs(t["near"]["ratio"] - t["far"]["ratio"]):.3f}' if "near" in t and "far" in t and "ratio" in t["near"] and "ratio" in t["far"] else "")
