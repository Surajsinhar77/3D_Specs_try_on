"""Temple check 2b (2026-12-15, after the owner's review): bend ratio by the ISO 8624 definition.
ISO 8624 (2002 sample text): length to bend l1 = from the dowel (hinge screw) axis, along the side, to the point
where the tip axis meets the side axis; length of drop l2 = from that point to the end of the side; overall length
= l1 + l2 (drop straightened). Ratio r_iso = l1 / (l1 + l2).
Rules fixed before the run:
- True side views (one temple band; the Zenni photos): ROOT = the first column after the front where the object
  column height is <= 1.6 x the temple band height (front ends, temple begins = the temple/endpiece joint; the hinge
  screw sits at this joint within a few mm: labelled 'joint, not the screw axis').
- Centre line from bend_ratio.py's tracker. Side axis = line fitted to the centre points from ROOT + 10% to the old
  bend start - 10% of that span. Tip axis = line fitted from old bend start + 25% to end - 5% of the drop span (the
  rounded tip end left out). Bend point = intersection of the two axes.
- l1 = distance ROOT -> intersection; l2 = distance intersection -> last centre point.
- Also reported: the old ratio (from the image's front edge x0, first-deviation bend) and e = ROOT - x0 in px,
  to show the size of the start mismatch found by the owner's review.
- Angled views (EyeBuyDirect): same axes from the front edge x0 (root not locatable through the overlapping rims):
  diagnostic only.
Writes results/15-temple/checks/bend_iso/<spec>.jpg and bend_iso.json. Read-only on the data."""
import json, pathlib
import cv2, numpy as np

ROOT_DIR = pathlib.Path(__file__).resolve().parents[2]
OUT = ROOT_DIR / "results/15-temple/checks/bend_iso"; OUT.mkdir(parents=True, exist_ok=True)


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


def fitline(P):
    vx, vy, x, y = cv2.fitLine(P.astype(np.float32).reshape(-1, 1, 2), cv2.DIST_HUBER, 0, 0.01, 0.01).ravel()
    return np.array([x, y]), np.array([vx, vy])


def intersect(p1, d1, p2, d2):
    A = np.array([d1, -d2]).T
    t = np.linalg.solve(A, p2 - p1)
    return p1 + t[0] * d1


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


def one(obj, x0, x1, L, sx, sy, sw, true_side, ov, color):
    a, b = np.polyfit(sx, sy, 1); band = float(np.median(sw))
    pts = track(obj, sx[0], a, b, band, x1)
    sm = pts.copy(); sm[:, 1] = np.convolve(pts[:, 1], np.ones(15) / 15, mode="same"); sm[:7] = pts[:7]; sm[-7:] = pts[-7:]
    dev = sm[:, 1] - (a * sm[:, 0] + b)
    below = dev > 0.6 * band
    k = next((i for i in range(len(below) - 30) if below[i:i + 30].all()), None)
    if k is None:
        return {"status": "no bend found"}
    # root
    if true_side:
        # v2 (2026-12-15): v1 stopped at x0 itself (thin sliver of the front, e = 0 on all). Now: skip the tall
        # front first (columns > 2.5 bands), then the first column <= 1.6 bands.
        tall = [x for x in range(x0, x0 + int(0.4 * L)) if obj[:, x].sum() > 2.5 * band]
        start = (max(tall) + 1) if tall else x0
        root_x = next((x for x in range(start, x0 + int(0.4 * L)) if obj[:, x].sum() <= 1.6 * band), None)
        if root_x is None:
            return {"status": "root not found"}
        root_kind = "temple/endpiece joint (not the screw axis)"
    else:
        root_x = x0; root_kind = "front edge x0 (angled view; joint not locatable)"
    xb_old = sm[k, 0]
    # old ratio (as in bend_ratio.py)
    straight_old = np.hypot(xb_old - x0, a * xb_old + b - (a * x0 + b))
    drop_path = float(np.sum(np.hypot(*np.diff(sm[k:], axis=0).T)))
    r_old = straight_old / (straight_old + drop_path)
    # ISO axes
    span = xb_old - root_x
    s_sel = sm[(sm[:, 0] >= root_x + 0.1 * span) & (sm[:, 0] <= xb_old - 0.1 * span)]
    dspan = sm[-1, 0] - xb_old
    t_sel = sm[(sm[:, 0] >= xb_old + 0.25 * dspan) & (sm[:, 0] <= sm[-1, 0] - 0.05 * dspan)]
    if len(s_sel) < 20 or len(t_sel) < 10:
        return {"status": "too few points for the axes"}
    p1, d1 = fitline(s_sel); p2, d2 = fitline(t_sel)
    B = intersect(p1, d1, p2, d2)
    yroot = p1[1] + (root_x - p1[0]) * d1[1] / d1[0]
    R = np.array([root_x, yroot]); E = sm[-1]
    l1 = float(np.linalg.norm(B - R)); l2 = float(np.linalg.norm(E - B))
    ang = float(np.degrees(np.arccos(abs(np.dot(d1, d2)) / (np.linalg.norm(d1) * np.linalg.norm(d2)))))
    cv2.line(ov, tuple(R.astype(int)), tuple(B.astype(int)), color, 3); cv2.line(ov, tuple(B.astype(int)), tuple(E.astype(int)), color, 3)
    cv2.circle(ov, tuple(B.astype(int)), 12, (0, 200, 0), -1); cv2.circle(ov, tuple(R.astype(int)), 12, (255, 0, 255), -1)
    sane = 0.5 <= l1 / (l1 + l2) <= 0.9 and 10 <= ang <= 60   # sanity only, to flag broken fits (not a physics limit)
    return {"fit_sane": bool(sane), "root": root_kind, "e_px_root_minus_x0": int(root_x - x0), "l1_px": round(l1, 1), "l2_px": round(l2, 1),
            "r_iso": round(l1 / (l1 + l2), 3), "r_old": round(float(r_old), 3), "tip_axis_angle_deg": round(ang, 1),
            "band_px": band, "end_at_object_end": bool(E[0] >= x1 - 5),
            # added 2026-12-15 (owner's review of the tip spec): tilt of the side axis in the photo; the band height
            # is a vertical run, which overstates the across-band thickness by 1/cos(tilt)
            "side_axis_tilt_deg": round(float(np.degrees(np.arctan2(abs(d1[1]), abs(d1[0])))), 2),
            # added 2026-12-15 for the temple-tip step (no other value changes): the smoothed centre line, the axis
            # intersection (bend) and the end, in px of the ORIENTED photo (front on the left; see "flipped")
            "centre_px": [[round(float(x), 1), round(float(y), 1)] for x, y in sm], "bend_px": [round(float(v), 1) for v in B],
            "end_px": [round(float(v), 1) for v in E]}


def measure(name, pid, path):
    img = cv2.imread(str(path)); H, W = img.shape[:2]
    bg = np.median(np.concatenate([img[0], img[-1], img[:, 0], img[:, -1]]), axis=0)
    obj = np.linalg.norm(img.astype(float) - bg, axis=2) > 60
    colh = obj.sum(axis=0)
    flipped = not (colh[: W // 3].max() >= colh[-W // 3:].max())
    if flipped:
        img = img[:, ::-1].copy(); obj = obj[:, ::-1]
    xs = np.nonzero(obj.any(axis=0))[0]; x0, x1 = int(xs.min()), int(xs.max()); L = x1 - x0
    # v3 (2026-12-15): evidence rule replaces the by-eye list. A cut tip leaves a cross-section on the border about as
    # tall as the temple; a whole tip that only grazes the border leaves a few px (zooms: #125221, #2025621, #220421
    # graze by 5 to 10 px and are whole; #2018921 stops 2 px short). Cut = border px >= 0.5 x temple band height.
    tip_border_px = int(obj[:, -2:].any(axis=1).sum())
    band_mid = float(np.median([obj[:, x].sum() for x in range(x0 + int(0.4 * L), x0 + int(0.55 * L))]))
    tip_cut = bool(tip_border_px >= 0.5 * band_mid)
    two ={"upper": ([], [], []), "lower": ([], [], [])}; ones = ([], [], [])
    for x in range(x0 + int(0.35 * L), x0 + int(0.60 * L)):
        rr = runs(obj[:, x])
        if len(rr) == 2:
            for key, r in zip(("upper", "lower"), rr):
                two[key][0].append(x); two[key][1].append((r[0] + r[1]) / 2); two[key][2].append(r[1] - r[0] + 1)
        elif len(rr) == 1:
            ones[0].append(x); ones[1].append((rr[0][0] + rr[0][1]) / 2); ones[2].append(rr[0][1] - rr[0][0] + 1)
    # view status v2 (owner's review 2026-12-15: no product-name rules; evidence-based statuses):
    # share of columns (35-60%) with exactly one temple band: >= 0.95 true side; <= 0.05 angled; else ambiguous.
    ncol = max(1, int(0.60 * L) - int(0.35 * L))
    single_frac = len(ones[0]) / ncol
    view = "true side" if single_frac >= 0.95 else ("angled" if single_frac <= 0.05 else "view ambiguous")
    true_side = view == "true side"
    ov = img.copy(); out = {}
    use = {"single": ones} if len(ones[0]) >= len(two["lower"][0]) else {"far": two["upper"], "near": two["lower"]}
    for (key, (sx, sy, sw)), col in zip(use.items(), ((0, 0, 255), (255, 0, 0))):
        out[key] = one(obj, x0, x1, L, sx, sy, sw, true_side, ov, col) if len(sx) >= 30 else {"status": "no seed"}
    cv2.imwrite(str(OUT / f"{name.replace(' ', '_').replace('#', '')}.jpg"), ov)
    return {"spec": name, "product_id": pid, "view": view, "single_band_frac": round(single_frac, 3), "tip_cut": tip_cut,
            "tip_touches_border_px": tip_border_px, "flipped": flipped, "photo": str(path), "temples": out}


res = []
for sz in sorted((ROOT_DIR / "data").glob("shop-frames*/*/*/sizes.json")):
    j = json.loads(sz.read_text(encoding="utf-8"))
    p = [x for x in j["photos"] if x["view"] == "side"][0]
    res.append(measure(j["product_name"], j["product_id"], sz.parent / p["file"]))
(OUT / "bend_iso.json").write_text(json.dumps(res, indent=1), encoding="utf-8")
for r in res:
    print(f'{r["spec"][-12:]:12s} {r["view"]:9s} cut={r["tip_cut"]!s:5s}', " | ".join(
        f'{k}: iso {v.get("r_iso")} old {v.get("r_old")} e {v.get("e_px_root_minus_x0")} ang {v.get("tip_axis_angle_deg")} {v.get("status", "")}'
        for k, v in r["temples"].items()))
