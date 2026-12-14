"""r22: the reference sizes of the glasses' front, measured on the bank card's plane.

Usage: python card_ref.py EDGES.json CENTRES_BY_EYE.json PHOTO_KEY OUT_DIR

 - 4 card sides found: plane-to-picture homography from the 4 corners (card 85.60 x 53.98 mm,
   ID-1, ASSUMED). 3 sides (no right edge): similarity only: mm per px from the distance between
   the top and bottom lines (53.98 mm), rotation from the left edge; assumes the card faces the
   camera (its tilt is an uncertainty term).
 - The picture is resampled onto the card plane at 10 px per mm (grey).
 - Each lens opening: rays from a rough centre (set by eye, recorded) every 0.5 degree; on each ray
   the first dark thin line (the rim wire: 0.4 to 3.0 mm wide, at least 18 grey levels darker
   than the card before it, with light again after it) gives one point of the opening's inner edge
   (half-way down the step, sub-pixel) and one of the rim's outer edge. Rays that meet something
   else (an arm across the lens, fingers, the dark face) give points off the curve or none.
 - Ellipse fit with RANSAC (inliers within 0.25 mm), then refit on the inliers; 300 bootstrap
   refits for the fit's own spread.
 - Measures (definitions of the research file A.4): C = distance between the two ellipse centres;
   A = the opening's width along the line joining the centres; B = its height across it;
   DBL = C - mean(A); rim wire width = outer minus inner edge, median.
 - Uncertainty: (1) the fit (bootstrap); (2) corner / line position: Monte Carlo, every corner or
   line moved by N(0, 1 px) (1 px chosen because the card edges are blurred over 2 to 3 px; the
   line fits' own statistical error is far smaller), 200 draws; (3) the frame sits in front of the
   card by 0 to 4 mm (ASSUMED range): it looks too big by d / Z, Z = camera to card from the card's
   size in px with f from 600 to 1500 px (the focal-length range that could not be narrowed,
   calib_card_f_v1.json): uniform, one-sided; (4) for 3-side cards, the card's unknown tilt: up to
   10 degrees (the tilts seen on cards 3, 9 and 10 were 7 to 10 degrees at f = 765 px), i.e. up to
   1.5% one way, uniform. Combined in quadrature as 1-sigma; U95 = 2 sigma.
Writes OUT_DIR/ref_<KEY>.json and OUT_DIR/ref_<KEY>_rectified.png (for checking by eye).
"""
import json
import math
import os
import sys

import cv2
import numpy as np
from scipy import ndimage

W, H = 85.60, 53.98
PPM = 10.0              # rectified pixels per mm
RANGE = (-70.0, -40.0, 160.0, 100.0)   # card-plane window, mm (x0, y0, x1, y1), card at (0..W, 0..H)


def tls_line(side):
    return np.array(side["point"] if "point" in side else side["c"]), np.array(side["dir"] if "dir" in side else side["d"])


def side_line(info, name):
    s = info["sides"][name]
    return np.array(s["c"], float), np.array(s["d"], float)


def cross(l1, l2):
    (c1, d1), (c2, d2) = l1, l2
    A = np.array([d1, -d2]).T
    t = np.linalg.solve(A, c2 - c1)
    return c1 + t[0] * d1


def mapping(info, jitter=None, rng=None):
    """Returns a 3x3 matrix taking card-plane mm to picture px, and a flag."""
    names = [k for k, v in info["sides"].items() if v is not None]
    lines = {k: side_line(info, k) for k in names}
    if jitter:
        for k in lines:
            c, d = lines[k]
            n = np.array([-d[1], d[0]])
            lines[k] = (c + n * rng.normal(0, jitter), d)
    if all(k in lines for k in ("top", "right", "bottom", "left")):
        P = np.array([cross(lines["left"], lines["top"]), cross(lines["top"], lines["right"]),
                      cross(lines["right"], lines["bottom"]), cross(lines["bottom"], lines["left"])])
        if jitter:
            P = P + rng.normal(0, jitter, P.shape)
        O = np.array([[0, 0], [W, 0], [W, H], [0, H]], float)
        Hm = cv2.getPerspectiveTransform(O.astype(np.float32), P.astype(np.float32)).astype(np.float64)
        return Hm, "homography (4 sides)"
    # 3 sides: top, bottom, left
    ct, dt = lines["top"]
    cb, db = lines["bottom"]
    cl, dl = lines["left"]
    nt = np.array([-dt[1], dt[0]])
    dist = abs((cb - ct) @ nt)
    s = dist / H                      # px per mm
    xdir = dt / np.linalg.norm(dt)
    if xdir[0] < 0:
        xdir = -xdir
    ydir = np.array([-xdir[1], xdir[0]])
    if ydir[1] < 0:
        ydir = -ydir
    origin = cross((cl, dl), (ct, dt))
    Hm = np.array([[xdir[0] * s, ydir[0] * s, origin[0]], [xdir[1] * s, ydir[1] * s, origin[1]], [0, 0, 1]])
    return Hm, "similarity (top, bottom, left; card assumed facing the camera)"


def rectify(img_grey, Hm):
    x0, y0, x1, y1 = RANGE
    Wr, Hr = int((x1 - x0) * PPM), int((y1 - y0) * PPM)
    S = np.array([[1 / PPM, 0, x0], [0, 1 / PPM, y0], [0, 0, 1]])   # rectified px -> mm
    M = Hm @ S
    return cv2.warpPerspective(img_grey, M, (Wr, Hr), flags=cv2.INTER_LINEAR | cv2.WARP_INVERSE_MAP), S


def to_rect(pt_px, Hm, S):
    q = np.linalg.inv(Hm @ S) @ np.array([pt_px[0], pt_px[1], 1.0])
    return q[:2] / q[2]


def ray_points(R, c, rmin=8.0, rmax=34.0):
    """R: rectified grey (float). c: rough centre (rectified px). Returns inner and outer edge points."""
    inner, outer = [], []
    rs = np.arange(rmin * PPM, rmax * PPM, 0.5)
    for a in np.arange(0, 360, 0.5):
        u = np.array([math.cos(math.radians(a)), math.sin(math.radians(a))])
        P = c[None, :] + rs[:, None] * u[None, :]
        prof = ndimage.map_coordinates(R, [P[:, 1], P[:, 0]], order=1, mode="constant", cval=np.nan)
        if np.isnan(prof).all():
            continue
        prof = ndimage.uniform_filter1d(np.nan_to_num(prof, nan=0.0), 3)
        # local light level before each position: running max of the last 2 mm
        n2 = int(2.0 * PPM / 0.5)
        found = None
        for i in range(n2, len(prof) - 2):
            light = np.max(prof[i - n2:i])
            if light < 60 or light - prof[i] < 18:
                continue
            # dark run starting near i: find its bottom and its end
            depth = light - prof[i:i + int(3.5 * PPM / 0.5)]
            if len(depth) < 4:
                break
            half = 0.5 * depth.max()
            k_bot = int(np.argmax(depth))
            # inner edge: first crossing of half depth before the bottom
            pre = np.nonzero(depth[:k_bot + 1] >= half)[0]
            k_in = pre[0]
            post = np.nonzero(depth[k_bot:] < half)[0]
            if len(post) == 0:
                break
            k_out = k_bot + post[0]
            width_mm = (k_out - k_in) * 0.5 / PPM
            after = prof[i + k_out: i + k_out + int(1.5 * PPM / 0.5)]
            if not (0.4 <= width_mm <= 3.0) or len(after) == 0 or np.max(after) < light - 0.5 * depth.max():
                break                      # not a thin line with light after it: give up on this ray
            # sub-pixel: linear interpolation of the half-depth crossing
            j = i + k_in
            d0 = light - prof[j - 1] if j > 0 else 0
            d1 = light - prof[j]
            frac = (half - d0) / (d1 - d0) if d1 != d0 else 0.0
            r_in = rs[j - 1] + 0.5 * np.clip(frac, 0, 1)
            found = (c + u * r_in, c + u * rs[i + k_out])
            break
        if found is not None:
            inner.append(found[0])
            outer.append(found[1])
    return np.array(inner), np.array(outer)


def ellipse_ransac(pts, thr_px=4.0, iters=1500, rng=None):
    rng = rng or np.random.default_rng(1)
    best, best_n = None, -1
    P = pts.astype(np.float32)
    for _ in range(iters):
        idx = rng.choice(len(pts), 6, replace=False)
        try:
            e = cv2.fitEllipse(P[idx])
        except cv2.error:
            continue
        (ex, ey), (ew, eh), _ = e
        if not (100 < ew < 700 and 100 < eh < 700):     # opening between 10 and 70 mm only
            continue
        r = ellipse_resid(pts, e)
        n = int((np.abs(r) < thr_px).sum())
        if n > best_n:
            best, best_n = e, n
    if best is None or best_n < 12:
        raise RuntimeError(f"no ellipse found (best inliers {best_n})")
    inl = np.abs(ellipse_resid(pts, best)) < thr_px
    for _ in range(2):
        e = cv2.fitEllipse(P[inl])
        inl = np.abs(ellipse_resid(pts, e)) < thr_px
    return cv2.fitEllipse(P[inl]), inl


def ellipse_resid(pts, e):
    (cx, cy), (w, h), ang = e
    a, b = w / 2, h / 2
    t = math.radians(ang)
    R = np.array([[math.cos(t), math.sin(t)], [-math.sin(t), math.cos(t)]])
    q = (pts - [cx, cy]) @ R.T
    rr = np.hypot(q[:, 0] / a, q[:, 1] / b)
    return (rr - 1) * np.sqrt(a * b)     # approximate distance in px


def extent(e, u):
    (cx, cy), (w, h), ang = e
    a, b = w / 2, h / 2
    t = math.radians(ang)
    e1 = np.array([math.cos(t), math.sin(t)])
    e2 = np.array([-math.sin(t), math.cos(t)])
    return 2 * math.sqrt((a * (u @ e1)) ** 2 + (b * (u @ e2)) ** 2)


def measure_from(ells):
    cL = np.array(ells[0][0])
    cR = np.array(ells[1][0])
    v = cR - cL
    C = np.linalg.norm(v) / PPM
    u = v / np.linalg.norm(v)
    p = np.array([-u[1], u[0]])
    A = [extent(e, u) / PPM for e in ells]
    B = [extent(e, p) / PPM for e in ells]
    return {"C_mm": C, "A_mm": A, "B_mm": B, "A_mean_mm": float(np.mean(A)), "B_mean_mm": float(np.mean(B)),
            "DBL_mm": C - float(np.mean(A)), "tilt_of_centre_line_deg": math.degrees(math.atan2(u[1], u[0]))}


def main():
    info = json.load(open(sys.argv[1], encoding="utf-8"))
    eye = json.load(open(sys.argv[2], encoding="utf-8"))
    key = sys.argv[3]
    out = sys.argv[4]
    os.makedirs(out, exist_ok=True)
    cfg = eye[key]
    img = cv2.imread(info["photo"])
    grey = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY).astype(np.float32)
    rng = np.random.default_rng(7)

    def run(Hm):
        R, S = rectify(grey, Hm)
        ells, used = [], []
        for c_px in cfg["lens_centres_px"]:
            c = to_rect(c_px, Hm, S)
            inner, outer = ray_points(R, c)
            dbg = cv2.cvtColor(np.clip(R, 0, 255).astype(np.uint8), cv2.COLOR_GRAY2BGR)
            for p in inner:
                cv2.circle(dbg, (int(p[0]), int(p[1])), 1, (0, 255, 0), -1)
            cv2.circle(dbg, (int(c[0]), int(c[1])), 6, (0, 0, 255), 2)
            cv2.imwrite(os.path.join(out, f"debug_{key}_lens{len(ells)}.png"), dbg)
            if len(inner) < 30:
                raise RuntimeError(f"too few rim points ({len(inner)})")
            e, inl = ellipse_ransac(inner, rng=np.random.default_rng(3))
            ells.append(e)
            used.append((inner, outer, inl))
        return R, S, ells, used

    Hm, kind = mapping(info)
    R, S, ells, used = run(Hm)
    m = measure_from(ells)
    rim_w = [float(np.median(np.linalg.norm(o[inl] - i[inl], axis=1)) / PPM) for (i, o, inl) in used]
    # (1) fit spread: bootstrap over inlier points
    boot = []
    for _ in range(300):
        eb = []
        for (inner, outer, inl) in used:
            P = inner[inl]
            idx = rng.integers(0, len(P), len(P))
            eb.append(cv2.fitEllipse(P[idx].astype(np.float32)))
        boot.append(measure_from(eb))
    # (2) card lines / corners: Monte Carlo
    mc = []
    for _ in range(200):
        Hj, _ = mapping(info, jitter=1.0, rng=rng)
        # same picture points, new mapping: map the fitted ellipses' sample points through the change
        ej = []
        for (inner, outer, inl) in used:
            P = inner[inl]
            px = np.c_[P, np.ones(len(P))] @ (Hm @ S).T
            px = px[:, :2] / px[:, 2:3]
            q = np.c_[px, np.ones(len(px))] @ np.linalg.inv(Hj @ S).T
            q = (q[:, :2] / q[:, 2:3]).astype(np.float32)
            ej.append(cv2.fitEllipse(q))
        mc.append(measure_from(ej))
    keys = ["C_mm", "A_mean_mm", "B_mean_mm", "DBL_mm"]
    sd_fit = {k: float(np.std([b[k] for b in boot])) for k in keys}
    sd_card = {k: float(np.std([b[k] for b in mc])) for k in keys}
    # (3) depth offset: card width in px -> Z range
    card_w_px = float(np.linalg.norm((Hm @ [W, H / 2, 1])[:2] / (Hm @ [W, H / 2, 1])[2] - (Hm @ [0, H / 2, 1])[:2] / (Hm @ [0, H / 2, 1])[2])) \
        if kind.startswith("homography") else float(np.linalg.norm(Hm[:2, 0]) * W)
    Zmin, Zmax = 600 * W / card_w_px, 1500 * W / card_w_px
    rel_max_depth = 4.0 / Zmin
    sd_depth_rel = rel_max_depth / math.sqrt(12)
    bias_depth_rel = rel_max_depth / 2
    sd_tilt_rel = 0.0 if kind.startswith("homography") else (1 - math.cos(math.radians(10))) / math.sqrt(12)
    res = {"photo": info["photo"], "mapping": kind, "lens_centres_by_eye_px": cfg["lens_centres_px"],
           "note": cfg.get("note", ""), "card_width_px_equiv": card_w_px, "Z_card_mm_range_for_f_600_1500": [Zmin, Zmax],
           "measured": m, "rim_wire_width_mm": rim_w,
           "points": [{"rays_with_point": int(len(i)), "inliers": int(inl.sum())} for (i, o, inl) in used],
           "ellipses_rect_px": [list(map(lambda x: x if not isinstance(x, tuple) else list(x), e)) for e in ells],
           "sd_fit_bootstrap": sd_fit, "sd_card_lines_1px": sd_card,
           "depth_offset": {"assumed_range_mm": [0, 4], "max_relative": rel_max_depth, "sd_relative": sd_depth_rel,
                            "one_sided_bias_relative_mean": bias_depth_rel,
                            "meaning": "the frame is nearer the camera than the card, so the measured sizes are too big by 0 to max_relative"},
           "tilt_sd_relative": sd_tilt_rel, "uncertainty": {}}
    for k in keys:
        v = m[k]
        rel = math.hypot(sd_depth_rel, sd_tilt_rel) * abs(v) if k != "DBL_mm" else math.hypot(sd_depth_rel, sd_tilt_rel) * abs(v)
        sd = math.sqrt(sd_fit[k] ** 2 + sd_card[k] ** 2 + rel ** 2)
        res["uncertainty"][k] = {"value": v, "sd_total": sd, "U95": 2 * sd, "parts_sd": {"fit": sd_fit[k], "card_lines": sd_card[k], "depth_and_tilt": rel}}
    with open(os.path.join(out, f"ref_{key}.json"), "w", encoding="utf-8") as f:
        json.dump(res, f, indent=1, default=float)
    # picture for checking
    vis = cv2.cvtColor(np.clip(R, 0, 255).astype(np.uint8), cv2.COLOR_GRAY2BGR)
    for (inner, outer, inl), e in zip(used, ells):
        for p, ok in zip(inner, inl):
            cv2.circle(vis, (int(p[0]), int(p[1])), 1, (0, 255, 0) if ok else (0, 0, 255), -1)
        for p in outer:
            cv2.circle(vis, (int(p[0]), int(p[1])), 1, (255, 200, 0), -1)
        cv2.ellipse(vis, (tuple(map(float, e[0])), tuple(map(float, e[1])), float(e[2])), (255, 0, 255), 1, cv2.LINE_AA)
    x0, y0 = RANGE[0], RANGE[1]
    cv2.rectangle(vis, (int(-x0 * PPM), int(-y0 * PPM)), (int((W - x0) * PPM), int((H - y0) * PPM)), (0, 200, 255), 1)
    cv2.imwrite(os.path.join(out, f"ref_{key}_rectified.png"), vis)
    print(key, kind, json.dumps({k: round(v, 3) if isinstance(v, float) else v for k, v in m.items() if k != "A_mm" and k != "B_mm"}),
          "A", [round(a, 2) for a in m["A_mm"]], "B", [round(b, 2) for b in m["B_mm"]], "rim", [round(r, 2) for r in rim_w],
          "pts", res["points"])
    for k in keys:
        u = res["uncertainty"][k]
        print(f"  {k}: {u['value']:.2f} U95 {u['U95']:.2f}  (fit {sd_fit[k]:.3f}, card {sd_card[k]:.3f}, depth/tilt {u['parts_sd']['depth_and_tilt']:.3f})")


if __name__ == "__main__":
    main()
