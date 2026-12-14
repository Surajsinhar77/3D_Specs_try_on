"""r22 size check: the finished copy's front outline against held-out card #12.

Usage: python check_card12.py FRONT_TEMPLATE.json BUILD.json EDGES_012.json LENS_CENTRES.json UNC.json OUT_DIR

 - card #12: similarity mapping (top, bottom, left lines; card_ref.mapping), rectified at 10 px per mm;
   rim points by rays (rimpoints.ray_points2) from rough centres set by eye (recorded).
 - the copy's two lens outlines (mm, model axes) are placed on the card plane by
   T(q) = R(theta) F diag(sx, sy) q + t, F = one of 4 mirrors (all tried, the best kept);
   (a) sx = sy = 1 fixed: the residual in mm says how well the SHAPE agrees at the copy's own size;
   (b) sx, sy free: the stretch the copy needs to fit card #12 = its size error along the lens line
       (sx: A, C, DBL) and across it (sy: B). Copy minus card: A (1 - sx) etc.
 - spread of sx, sy: 200 bootstrap refits of (b) (the outline-fit error, as the lead asked), combined
   in quadrature with the card terms of ref_uncertainty_v1.json (both cards) and the copy's own
   card-#9 fit spread (build.json). U95 = 2 sigma.
"""
import json
import math
import os
import sys

import cv2
import numpy as np
from scipy.optimize import least_squares
from scipy.spatial import cKDTree

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import card_ref as cr  # noqa: E402
import rimpoints as rp  # noqa: E402

FLIPS = [(1.0, 1.0), (1.0, -1.0), (-1.0, 1.0), (-1.0, -1.0)]


def transform(p, Q, flip, free):
    if free:
        th, tx, ty, sx, sy = p
    else:
        th, tx, ty = p
        sx = sy = 1.0
    R = np.array([[math.cos(th), -math.sin(th)], [math.sin(th), math.cos(th)]])
    return (Q * [flip[0] * sx, flip[1] * sy]) @ R.T + [tx, ty]


def fit(Q, pts, x0, flip, free, f_scale=0.3):
    def res(p):
        d, _ = cKDTree(transform(p, Q, flip, free)).query(pts)
        return d
    p = np.asarray(x0, float)
    for fs in (3.0, 1.0, f_scale):
        r = least_squares(res, p, loss="soft_l1", f_scale=fs)
        p = r.x
    return p, res(p)


def main():
    tmpl = json.load(open(sys.argv[1], encoding="utf-8"))
    build = json.load(open(sys.argv[2], encoding="utf-8"))
    einfo = json.load(open(sys.argv[3], encoding="utf-8"))
    eye = json.load(open(sys.argv[4], encoding="utf-8"))["card012"]
    unc = json.load(open(sys.argv[5], encoding="utf-8"))
    out = sys.argv[6]
    os.makedirs(out, exist_ok=True)
    L = np.array(tmpl["lens_inner_mm"]["L"])
    Rr = np.array(tmpl["lens_inner_mm"]["R"])
    Q = np.vstack([L, Rr])
    img = cv2.imread(einfo["photo"])
    grey = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY).astype(np.float32)
    Hm, kind = cr.mapping(einfo)
    Rimg, S = cr.rectify(grey, Hm)
    off = np.array([cr.RANGE[0], cr.RANGE[1]])
    pts, eye_mm = [], []
    for c_px in eye["lens_centres_px"]:
        c = cr.to_rect(c_px, Hm, S)
        eye_mm.append(c / cr.PPM + off)
        inner, _ = rp.ray_points2(Rimg, c)
        pts.append(inner / cr.PPM + off)
    pts = np.vstack(pts)
    eye_mm = np.array(eye_mm)
    v = eye_mm[1] - eye_mm[0]
    th0 = math.atan2(v[1], v[0])
    mid = eye_mm.mean(0)
    res = {"photo": einfo["photo"], "mapping": kind, "n_points": int(len(pts)), "fits": {}}
    best = None
    for flip in FLIPS:
        for dth in (0.0, math.pi):
            for dy in (-3.0, 0.0, 3.0):
                x0 = [th0 + dth, mid[0], mid[1] + dy]
                p, rr = fit(Q, pts, x0, flip, False)
                n05 = int((rr < 0.5).sum())
                if best is None or n05 > best[2]:
                    best = (flip, p, n05, rr)
    flip, p_fix, n05, rr_fix = best
    inl = rr_fix < 1.0
    res["fixed_scale"] = {"flip": flip, "theta_deg": math.degrees(p_fix[0]), "n_within_0p5mm": n05, "n_within_1mm": int(inl.sum()),
                          "median_mm_inliers": float(np.median(rr_fix[inl])), "rms_mm_inliers": float(np.sqrt(np.mean(rr_fix[inl] ** 2)))}
    p_free, rr_free = fit(Q, pts, list(p_fix) + [1.0, 1.0], flip, True)
    inl2 = rr_free < 1.0
    sx, sy = float(p_free[3]), float(p_free[4])
    rng = np.random.default_rng(9)
    bs = []
    for _ in range(200):
        idx = rng.integers(0, len(pts), len(pts))
        pb, _ = fit(Q, pts[idx], p_free, flip, True)
        bs.append(pb[3:5])
    bs = np.array(bs)
    sd_fit12 = bs.std(0)
    dims = build["copy_dimensions_mm"]
    sd9 = build["card9_fit"]["sd_bootstrap_mm"]
    card_sd_rel = unc["combined_for_copy_vs_card012"]["sd_rel"]
    out_dims = {}
    for name, val, s_, sd_copy in (("A", dims["A_mean"], sx, sd9["A_mean"]), ("B", dims["B_mean"], sy, sd9["B_mean"]),
                                   ("C", dims["C"], sx, sd9["C"]), ("DBL", dims["DBL"], sx, sd9["DBL"])):
        sd_s = sd_fit12[1] if name == "B" else sd_fit12[0]
        ref = val * s_
        err = val - ref
        parts = {"card_lines_depth_tilt_both_cards": card_sd_rel * val, "outline_fit_card12": sd_s * val,
                 "outline_fit_card9_copy": sd_copy}
        sd_tot = math.sqrt(sum(x ** 2 for x in parts.values()))
        out_dims[name] = {"copy_mm": val, "card12_mm": ref, "copy_minus_card12_mm": err, "sd_parts_mm": parts, "sd_total_mm": sd_tot,
                          "U95_mm": 2 * sd_tot, "agrees_within_U95": abs(err) <= 2 * sd_tot,
                          "D9_10A_judgeable": (2 * math.sqrt(parts["card_lines_depth_tilt_both_cards"] ** 2 / 2)) <= 0.25 if name in ("A", "DBL") else None}
    res["free_scale"] = {"sx_along_lens_line": sx, "sy_across": sy, "sd_bootstrap": sd_fit12.tolist(), "n_within_1mm": int(inl2.sum()),
                         "median_mm_inliers": float(np.median(rr_free[inl2])), "rms_mm_inliers": float(np.sqrt(np.mean(rr_free[inl2] ** 2)))}
    res["dimensions"] = out_dims
    res["note"] = ("D9_10A_judgeable uses card #12's own share of the card terms (combined / sqrt 2) against 0.25 mm; "
                   "arm length is ASSUMED in the copy and not checked here")
    with open(os.path.join(out, "check_card12.json"), "w", encoding="utf-8") as f:
        json.dump(res, f, indent=1, default=float)
    vis = cv2.cvtColor(np.clip(Rimg, 0, 255).astype(np.uint8), cv2.COLOR_GRAY2BGR)
    for P_, col in ((transform(p_fix, L, flip, False), (0, 200, 255)), (transform(p_fix, Rr, flip, False), (0, 200, 255)),
                    (transform(p_free, L, flip, True), (255, 0, 255)), (transform(p_free, Rr, flip, True), (255, 0, 255))):
        cv2.polylines(vis, [((P_ - off) * cr.PPM).astype(np.int32)], True, col, 1, cv2.LINE_AA)
    for pt, r_ in zip(pts, rr_free):
        q = ((pt - off) * cr.PPM).astype(int)
        cv2.circle(vis, tuple(q), 2, (0, 255, 0) if r_ < 1.0 else (0, 0, 255), -1)
    allp = ((pts - off) * cr.PPM)
    x0, y0 = np.maximum(allp.min(0).astype(int) - 120, 0)
    x1, y1 = allp.max(0).astype(int) + 120
    cv2.imwrite(os.path.join(out, "check_card12_overlay.png"), vis[y0:y1, x0:x1])
    print(json.dumps({k: res[k] for k in ("n_points", "fixed_scale", "free_scale", "dimensions")}, indent=1, default=float))


if __name__ == "__main__":
    main()
