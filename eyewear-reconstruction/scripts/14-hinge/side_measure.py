"""Hinge side-photo measurement (EyeBuyDirect side photos; Zenni side photos are edge-on and top-cut).
Rules (fixed in research/14-hinge.md section 8 before the build):
- Orient: the front end = the end where the object is tallest; flip so the front is on the left.
- Object = colour distance to the background (median of the border) > 60.
- Temple band rows: in columns from 35% to 60% of the object length, merge object runs with gaps < 8 px;
  columns with exactly two runs are used: upper = far temple, lower = near temple. Lines fitted (least squares,
  then refit without points > 3 px off).
- Near endpiece: object pixels in the first 0.5% of the object length: top = min y, bottom = max y.
- Near temple start height: the near temple centre line extended to the front end x0.
- Ratio r_near = (y_temple_start - top) / (bottom - top), 0 = endpiece top, 1 = endpiece bottom.
- Far hinge (test of the assumption "hinge at temple centre height"): metal = saturation < 70, value > 140,
  distance > 30, within the far temple band +- 1.5 band widths, in the first 30% of the object length; largest
  component >= 150 px; its centre height vs the far temple centre line at the same x.
Writes overlays results/14-hinge/side/<spec>_side.jpg and returns numbers. Read-only on the data."""
import json, pathlib
import cv2
import numpy as np

ROOT = pathlib.Path(__file__).resolve().parents[2]
OUT = ROOT / "results/14-hinge/side"
OUT.mkdir(parents=True, exist_ok=True)


def fit(xs, ys):
    xs, ys = np.asarray(xs, float), np.asarray(ys, float)
    if len(xs) < 20:
        return None
    a, b = np.polyfit(xs, ys, 1)
    keep = np.abs(ys - (a * xs + b)) <= 3
    if keep.sum() < 20:
        return None
    a, b = np.polyfit(xs[keep], ys[keep], 1)
    return a, b, float(np.std(ys[keep] - (a * xs[keep] + b))), int(keep.sum())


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


def measure(name, path):
    img = cv2.imread(str(path)); H, W = img.shape[:2]
    border = np.concatenate([img[0], img[-1], img[:, 0], img[:, -1]])
    bg = np.median(border, axis=0)
    dist = np.linalg.norm(img.astype(float) - bg, axis=2)
    obj = dist > 60
    colh = obj.sum(axis=0)
    flipped = not (colh[: W // 3].max() >= colh[-W // 3:].max())
    if flipped:
        img = img[:, ::-1].copy(); obj = obj[:, ::-1]; dist = dist[:, ::-1]
    xs_obj = np.nonzero(obj.any(axis=0))[0]
    x0, x1 = int(xs_obj.min()), int(xs_obj.max()); L = x1 - x0
    res = {"spec": name, "photo": path.name, "flipped": flipped, "pixels": f"{W}x{H}", "object_x": [x0, x1],
           "cut": bool(x0 <= 2 or x1 >= W - 3 or obj[0].any() or obj[-1].any())}
    # temple bands
    up_x, up_y, up_w, lo_x, lo_y, lo_w = [], [], [], [], [], []
    for x in range(x0 + int(0.35 * L), x0 + int(0.60 * L)):
        rr = runs(obj[:, x])
        if len(rr) == 2:
            (a0, a1), (b0, b1) = rr
            up_x.append(x); up_y.append((a0 + a1) / 2); up_w.append(a1 - a0 + 1)
            lo_x.append(x); lo_y.append((b0 + b1) / 2); lo_w.append(b1 - b0 + 1)
    far, near = fit(up_x, up_y), fit(lo_x, lo_y)
    res["temple_columns_used"] = len(lo_x)
    ov = img.copy()
    if near is None or far is None:
        res["status"] = "temple lines not found"
        cv2.imwrite(str(OUT / f"{name}_side.jpg"), ov); return res
    na, nb, nsd, _ = near; fa, fb, fsd, _ = far
    band_far = float(np.median(up_w)); band_near = float(np.median(lo_w))
    # near front extent (v2, 2026-12-15: v1 used the first 0.5% of columns and caught only a corner, SEEN):
    # object pixels in the first 6% of the object length = the near rim + near endpiece (the far rim starts later;
    # checked by eye on every overlay)
    k = max(2, int(0.06 * L))
    ys_e = np.nonzero(obj[:, x0:x0 + k].any(axis=1))[0]
    bot = int(ys_e.max())
    # v3 (2026-12-15, Pacific SEEN: the 6% window caught the far rim's arch): the near-rim top is traced from
    # the front end x0 to the right while the column's top edge moves <= 8 px per column; it stops at a jump
    # (= another part begins), at most 10% of the object length.
    tops = []
    for x in range(x0, x0 + int(0.10 * L)):
        yy = np.nonzero(obj[:, x])[0]
        if len(yy) == 0:
            break
        if tops and abs(int(yy[0]) - tops[-1]) > 8:
            break
        tops.append(int(yy[0]))
    top = int(min(tops))
    res["near_top_trace_columns"] = len(tops)
    yt = na * x0 + nb
    r_near = (yt - top) / (bot - top)
    res.update({"near_line": [round(na, 4), round(nb, 1), round(nsd, 2)], "far_line": [round(fa, 4), round(fb, 1), round(fsd, 2)],
                "near_band_px": band_near, "far_band_px": band_far, "endpiece_top_bottom_px": [top, bot],
                "near_temple_start_px": round(yt, 1), "ratio_near": round(float(r_near), 3)})
    # far hinge metal
    hsv = cv2.cvtColor(img, cv2.COLOR_BGR2HSV)
    metal = (hsv[:, :, 1] < 70) & (hsv[:, :, 2] > 140) & (dist > 30)
    zone = np.zeros_like(metal)
    for x in range(x0 + int(0.08 * L), x0 + int(0.30 * L)):   # v2: start behind the far rim (v1 caught rim shine)
        yc = fa * x + fb; hw = 1.5 * band_far
        zone[max(0, int(yc - hw)):min(H, int(yc + hw)), x] = True
    mm = (metal & zone).astype(np.uint8)
    mm = cv2.morphologyEx(mm, cv2.MORPH_CLOSE, np.ones((5, 5), np.uint8))
    n, lab, st, cen = cv2.connectedComponentsWithStats(mm, 8)
    if n > 1:
        k2 = 1 + int(np.argmax(st[1:, 4]))
        if st[k2, 4] >= 150:
            bx, by, bw, bh, ba = st[k2]
            cx, cy = cen[k2]
            res["far_hinge_px"] = {"box": [int(bx), int(by), int(bw), int(bh)], "area": int(ba), "centre": [round(cx, 1), round(cy, 1)]}
            off = cy - (fa * cx + fb)
            res["far_hinge_minus_far_temple_centre_px"] = round(float(off), 1)
            res["far_hinge_offset_in_band_widths"] = round(float(off / band_far), 2)
            cv2.rectangle(ov, (int(bx), int(by)), (int(bx + bw), int(by + bh)), (0, 0, 255), 3)
    # overlay
    for (a, b, c) in ((na, nb, (255, 0, 0)), (fa, fb, (0, 160, 255))):
        cv2.line(ov, (x0, int(a * x0 + b)), (x0 + int(0.6 * L), int(a * (x0 + 0.6 * L) + b)), c, 2)
    cv2.rectangle(ov, (x0, top), (x0 + len(tops), bot), (0, 200, 0), 3)
    cv2.circle(ov, (x0, int(yt)), 10, (255, 0, 255), -1)
    cv2.imwrite(str(OUT / f"{name}_side.jpg"), ov)
    res["status"] = "ok"
    return res


def all_ebd():
    out = []
    for sz in sorted((ROOT / "data").glob("shop-frames*/eyebuydirect/*/sizes.json")):
        j = json.loads(sz.read_text(encoding="utf-8"))
        p = [x for x in j["photos"] if x["view"] == "side"][0]
        out.append(measure(j["product_name"], sz.parent / p["file"]))
    return out


if __name__ == "__main__":
    rs = all_ebd()
    (OUT / "side_measure.json").write_text(json.dumps(rs, indent=1), encoding="utf-8")
    for r in rs:
        print(r["spec"][:10].ljust(10), r["status"], "cols", r.get("temple_columns_used"), "flip", r["flipped"], "cut", r["cut"],
              "r_near", r.get("ratio_near"), "ep", r.get("endpiece_top_bottom_px"), "band n/f", r.get("near_band_px"), r.get("far_band_px"),
              "hinge", r.get("far_hinge_px", {}).get("area"), "off_bw", r.get("far_hinge_offset_in_band_widths"))
