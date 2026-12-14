"""r22 build v4: a 3D copy of the owner's real glasses, front measured on card #9's plane.

Usage: python build_frame_v4.py CONFIG.json OUT_DIR

Why v4 (build v3 at 01:13 ran but FAILED its own check, SEEN on build_v3/build_scale_check.png):
photo #2 is tilted (the lenses look 0.73 as tall as wide there, nearly round on card #9), and
the finger in #2 dented the picture-left lens; a similarity fit cannot undo a tilt, so the scale came
out wrong (3.7% spread, template off the rims). v4:
 1. lens shape S0 = photo #2's CLEAN lens (picture-right, no fingers; rays from its centre, 12-term
    polar Fourier); bridge skeleton and the visible end piece from #2 too;
 2. rim points on card #9's plane (rimpoints.ray_points2);
 3. the two-lens fit (rimpoints.fit_two_lenses): S0 under one free 2x2 matrix (undoes #2's tilt and
    sets the size), placed twice (mirrored for the other lens), on card #9's plane in mm;
    200 bootstrap refits for the spread;
 4. model axes (r21 P.6) from card #9: +X = wearer's left (card #9 is a back view, so its
    picture-left lens is the wearer's left), +Y up, rims at z = 0 (flat front, ASSUMED), front +Z;
 5. bridge and end piece from #2 mapped by the same fitted matrix; pads by the rule; arms ASSUMED;
    materials by hand (CONFIG).
"""
import json
import math
import os
import sys
import time

import cv2
import numpy as np
from scipy import ndimage

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
sys.path.insert(0, os.path.join(HERE, "..", "frame3d"))
import card_ref as cr  # noqa: E402
import meshkit as mk  # noqa: E402  (r21's helpers, read only)
import rimpoints as rp  # noqa: E402
from build_frame import openings, rays_inner, polar_smooth, rim_width, bridge_path, end_pieces  # noqa: E402
from glb_io import write_glb  # noqa: E402  (r21's writer, read only)
from segment import load_masks  # noqa: E402


def main():
    cfg = json.load(open(sys.argv[1], encoding="utf-8-sig"))
    out = sys.argv[2]
    os.makedirs(out, exist_ok=True)
    t0 = time.time()
    info = {"config": cfg, "labels": {}, "method": "v4: front fitted on card #9's plane"}
    # ---------- 1. photo #2: lens shape, bridge, end piece (picture px)
    img = cv2.imread(cfg["front_photo"])
    m = load_masks(cfg["front_masks"])
    F = (m["frame_all"] & ~m["hand"]).astype(np.uint8)
    F = cv2.morphologyEx(F, cv2.MORPH_CLOSE, np.ones((3, 3), np.uint8))
    wall0 = ((m["frame_all"] | m["hand"]) > 0).astype(np.uint8)
    wall = cv2.morphologyEx(wall0, cv2.MORPH_CLOSE, cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (31, 31)))
    oL2, oR2 = openings(wall)
    for o in (oL2, oR2):
        rays_inner(F, o)
    clean = oR2                                         # picture-right lens of #2: no fingers (SEEN)
    S0_px, frms = polar_smooth(clean["contour"], clean["centre"])
    c0 = S0_px.mean(0)
    S0 = S0_px - c0
    w_px, _ = rim_width(F, clean["contour"], clean["centre"])
    bp, bw = bridge_path(F, oL2, oR2)
    end_r = end_pieces(F, oR2, w_px, +1)
    t_front = time.time() - t0
    # ---------- 2. card #9 rim points (mm on the card plane)
    einfo = json.load(open(cfg["card_edges"], encoding="utf-8"))
    eye = json.load(open(cfg["lens_centres_by_eye"], encoding="utf-8"))[cfg["card_key"]]
    cimg = cv2.imread(einfo["photo"])
    grey = cv2.cvtColor(cimg, cv2.COLOR_BGR2GRAY).astype(np.float32)
    Hm, kind = cr.mapping(einfo)
    R, S = cr.rectify(grey, Hm)
    off = np.array([cr.RANGE[0], cr.RANGE[1]])
    pts_all, outer_all, eye_mm = [], [], []
    for c_px in eye["lens_centres_px"]:
        c = cr.to_rect(c_px, Hm, S)
        eye_mm.append(c / cr.PPM + off)
        inner, outer = rp.ray_points2(R, c)
        pts_all.append(inner / cr.PPM + off)
        outer_all.append(outer / cr.PPM + off)
    pts = np.vstack(pts_all)
    eye_mm = np.array(eye_mm)
    # ---------- 3. two-lens fit
    r_t = float(np.mean(np.hypot(S0[:, 0], S0[:, 1])))
    s0 = 22.0 / r_t                                    # start: a lens of about 44 mm (start value only)
    v = eye_mm[1] - eye_mm[0]
    th = math.atan2(v[1], v[0])
    # v4 at 01:17 used ONE start and FAILED (SEEN: curves off the rims, A spread 4.4 mm). v5: several
    # starts (lens radius 20..26 mm, stretch 1.0 or 1.2 upward, centres moved +-3 mm), each refined
    # with a shrinking loss scale; best = most rim points within 0.5 mm. Start values only.
    starts = []
    for rad in (20.0, 22.0, 24.0, 26.0):
        for vy in (1.0, 1.2):
            for dy in (-3.0, 0.0, 3.0):
                s_ = rad / r_t
                Mst = s_ * np.array([[math.cos(th), -math.sin(th)], [math.sin(th), math.cos(th)]]) @ np.diag([1.0, vy])
                starts.append([Mst[0, 0], Mst[0, 1], Mst[1, 0], Mst[1, 1], eye_mm[0][0], eye_mm[0][1] + dy, eye_mm[1][0], eye_mm[1][1] + dy])
    sym_mode = cfg.get("fit_mode", "template_mirror") in ("card_plane_symmetry", "aligned")
    if cfg.get("fit_mode") == "aligned":
        # v8 (01:2x): v6/v7 fitted the outline but turned photo #2's lens by about 90 degrees (the
        # lens is nearly round, so the outline alone cannot tell its turn; SEEN: A maps #2's
        # horizontal onto the card's vertical, and the bridge landed 25 mm below the lens centres).
        # v8 ties photo #2's lens line to card #9's lens line, and takes the mirror from the photos:
        # card #9 shows the glasses from the BACK and UPSIDE DOWN (pads above the bridge there, below
        # it in #2; SEEN), which together is an up-down mirror of photo #2 (cfg "flip").
        phi2 = math.atan2(oR2["centre"][1] - oL2["centre"][1], oR2["centre"][0] - oL2["centre"][0])
        flip = cfg["flip"]
        starts8 = []
        for rad in (20.0, 22.0, 24.0, 26.0):
            for vy in (1.0, 1.2):
                for dy in (-3.0, 0.0, 3.0):
                    k = rad / r_t
                    starts8.append([k, k * vy, 0.0, eye_mm[0][0], eye_mm[0][1] + dy, eye_mm[1][0], eye_mm[1][1] + dy])
        p8, rr, table = rp.fit_aligned_multistart(S0, pts, starts8, phi2, flip)
        placer = lambda q, S: rp.place_aligned(q, S, phi2, flip)  # noqa: E731
        fitter = lambda S, P_, q, f_scale=0.3: rp.fit_aligned(S, P_, q, phi2, flip, f_scale=f_scale)  # noqa: E731
        p = p8
        info["photo2_lens_line_deg"] = math.degrees(phi2)
    elif sym_mode:
        # v6 (01:19): v5 fitted the picture-left lens but put the right one at a wrong turn (SEEN),
        # because it mirrored in photo #2's tilted axes. v6 mirrors across the frame's own symmetry
        # line on card #9's plane; starts with and without a left-right flip of S0 (card #9 is a
        # back view, photo #2 a front view), the better kept and reported.
        starts6 = []
        for st_ in starts:
            starts6.append(st_)
            fl = list(st_)
            fl[0], fl[2] = -fl[0], -fl[2]           # A @ diag(-1, 1): S0 flipped left-right first
            starts6.append(fl)
        p, rr, table = rp.fit_sym_multistart(S0, pts, starts6)
        placer = rp.place_sym
        fitter = rp.fit_sym
    else:
        p, rr, table = rp.fit_two_lenses_multistart(S0, pts, starts)
        placer = rp.place
        fitter = rp.fit_two_lenses
    info["multistart"] = table
    left, right, A = placer(p, S0)
    inl = rr < 1.0
    rng = np.random.default_rng(5)
    boot = []
    for _ in range(cfg.get("bootstrap", 200)):
        idx = rng.integers(0, len(pts), len(pts))
        pb, _ = fitter(S0, pts[idx], p, f_scale=0.3)
        lb, rb, _ = placer(pb, S0)
        boot.append(rp.dims(lb, rb))
    d_card = rp.dims(left, right)
    sd = {k: float(np.std([b[k] for b in boot])) for k in ("A_mean", "B_mean", "C", "DBL")}
    t_fit = time.time() - t0 - t_front
    rim_w_mm = float(np.median(np.linalg.norm(np.vstack(outer_all) - pts, axis=1)[inl]))
    info["card9_fit"] = {"n_points": int(len(pts)), "n_within_1mm": int(inl.sum()), "median_dist_inliers_mm": float(np.median(rr[inl])),
                         "rms_inliers_mm": float(np.sqrt(np.mean(rr[inl] ** 2))), "matrix": A.tolist(), "det": float(np.linalg.det(A)),
                         "singular_values": np.linalg.svd(A)[1].tolist(), "dims_mm": d_card, "sd_bootstrap_mm": sd,
                         "rim_wire_mm_from_card": rim_w_mm, "fourier_rms_px_photo2": frms, "rays_kept_photo2": clean["rays_kept"]}
    # ---------- 4. model axes: X toward the wearer's left = picture-left lens of card #9
    cl, crt = left.mean(0), right.mean(0)
    u = (cl - crt) / np.linalg.norm(cl - crt)
    w = np.array([-u[1], u[0]])
    if cfg.get("axes_from_photo2", False):
        # v7 (01:2x): v6 came out UPSIDE DOWN (SEEN: bridge at Y = -25 mm, under the lenses). Card #9
        # shows the glasses upside down (the pads lie ABOVE the bridge there, BELOW it in photo #2;
        # SEEN on enlarged crops). So the axes now come from photo #2 (upright front view: picture
        # right = wearer's left = +X, picture up = +Y), carried onto the card plane by the fitted A.
        ex = A @ np.array([1.0, 0.0])
        ey = A @ np.array([0.0, -1.0])
        if u @ ex < 0:
            u = -u
        w = np.array([-u[1], u[0]])
        if w @ ey < 0:
            w = -w
        info["labels"]["axes"] = "from photo #2 (upright front view) through the fitted matrix A"
    elif w[1] > 0:                                      # v4..v6: card picture y grows downward; +Y up
        w = -w
    mid = (cl + crt) / 2

    def card_to_model(q):
        q = np.asarray(q, float) - mid
        return np.c_[q @ u, q @ w]

    if cfg.get("fit_mode") == "aligned":
        anchor = np.array(p[5:7])                       # v8: photo #2's clean lens -> card #9's picture-right lens
    else:
        anchor = np.array(p[4:6]) if sym_mode else crt  # the card point photo #2's clean lens maps to

    def photo2_to_model(px):
        q = (np.asarray(px, float) - c0) @ A.T + anchor  # #2 px -> card mm (same map as the clean lens)
        return card_to_model(q)

    lens_mm = {"L": card_to_model(left), "R": card_to_model(right)}
    if lens_mm["L"][:, 0].mean() < lens_mm["R"][:, 0].mean():   # L = the lens on the +X side
        lens_mm = {"L": lens_mm["R"], "R": lens_mm["L"]}
    # ---------- 5. mesh
    parts, mats = [], cfg["materials"]
    mi = {mm_["name"]: i for i, mm_ in enumerate(mats)}
    rr_ = rim_w_mm / 2
    for k in ("L", "R"):
        cin = lens_mm[k]
        c = cin.mean(0)
        d = cin - c
        nrm = d / np.linalg.norm(d, axis=1, keepdims=True)
        cen = cin + nrm * rr_
        V, T = mk.tube(np.c_[cen, np.zeros(len(cen))][::3], rr_, rr_, closed=True, segments=8)
        parts.append({"name": f"rim_{k}", "positions": V / 1000, "triangles": T, "material": mi["metal_dark"]})
        lt = cfg["lens_thickness_mm"]
        lo = cin + nrm * 0.5
        Vl, Tl = mk.extruded_disc(lo[::4], lambda x, y: np.full_like(x, lt / 2), lt)
        parts.append({"name": f"lens_{k}", "positions": Vl / 1000, "triangles": Tl, "material": mi["lens_clear"]})
    bridge_info = None
    if bp is not None:
        bmm = photo2_to_model(bp)
        bmm = (bmm + bmm[::-1] * [-1, 1]) / 2           # symmetric about x = 0 (JUDGEMENT)
        rb = max(bw * float(np.sqrt(abs(np.linalg.det(A)))) / 2, 0.5)
        Vb, Tb = mk.tube(np.c_[bmm, np.zeros(len(bmm))][::2], rb, rb, segments=8)
        parts.append({"name": "bridge", "positions": Vb / 1000, "triangles": Tb, "material": mi["metal_dark"]})
        bridge_info = {"y_range_mm": [float(bmm[:, 1].min()), float(bmm[:, 1].max())], "radius_mm": rb}
    pr = cfg["pad_rule"]
    pads = {}
    for k, sgn in (("L", 1), ("R", -1)):
        cin = lens_mm[k]
        x_nasal = cin[:, 0].min() if sgn > 0 else cin[:, 0].max()
        ylo, yhi = cin[:, 1].min(), cin[:, 1].max()
        px_, py_, pz_ = x_nasal - sgn * pr["inward_mm"], ylo + pr["height_frac"] * (yhi - ylo), -pr["behind_mm"]
        rot = mk.rot_y(sgn * pr["turn_deg"])
        Vp, Tp = mk.ellipsoid([0, 0, 0], [pr["thick_mm"] / 2, pr["h_mm"] / 2, pr["w_mm"] / 2], nu=16, nv=8)
        parts.append({"name": f"pad_{k}", "positions": (Vp @ rot.T + [px_, py_, pz_]) / 1000, "triangles": Tp, "material": mi["pad_amber"]})
        nasal = cin[(cin[:, 0] - cin.mean(0)[0]) * sgn < 0]
        j = int(np.argmin(np.abs(nasal[:, 1] - (py_ + 4.0))))
        a0 = np.array([nasal[j, 0], nasal[j, 1], 0.0])
        a2 = np.array([px_ + sgn * 0.6, py_, pz_ + 0.8])
        a1 = (a0 + a2) / 2 + [0, 1.0, 0]
        path = np.vstack([np.linspace(a0, a1, 5)[:-1], np.linspace(a1, a2, 5)])
        Va, Ta = mk.tube(path, pr["arm_r_mm"], pr["arm_r_mm"], segments=6)
        parts.append({"name": f"padarm_{k}", "positions": Va / 1000, "triangles": Ta, "material": mi["metal_dark"]})
        pads[k] = [float(px_), float(py_), float(pz_)]
    # hinges: #2's picture-right end piece is the wearer's LEFT (front view); mirrored for the right
    if end_r is not None:
        hL = photo2_to_model([end_r["attach_px"]])[0]
        # the end piece sits just outside the rim; keep its height, put it at the rim's outer edge
        cinL = lens_mm["L"]
        rim_out = cinL[:, 0].max() + rim_w_mm
        hL = np.array([max(hL[0], rim_out), hL[1]])
        info["labels"]["hinges"] = "from photo #2's visible end piece (wearer's left), mirrored for the right"
    else:
        cinL = lens_mm["L"]
        j = int(np.argmax(cinL[:, 0]))
        hL = cinL[j] + [rim_w_mm, 0]
        info["labels"]["hinges"] = "end piece not found: at the rim's outermost point (ASSUMED)"
    hinge = {"L": hL, "R": hL * [-1, 1]}
    ac = cfg["arm"]
    arms = {}
    for k, sgn in (("L", 1), ("R", -1)):
        hx, hy = hinge[k]
        hb = cfg["hinge_block_mm"]
        Vh, Th = mk.box([hx + sgn * hb[0] / 2, hy, -hb[2] / 2], hb)
        parts.append({"name": f"hinge_{k}", "positions": Vh / 1000, "triangles": Th, "material": mi["metal_dark"]})
        L = ac["length_mm"]
        L1 = ac["bend_at_frac"] * L
        spread, drop = math.radians(ac["spread_deg"]), math.radians(ac["drop_deg"])
        start = np.array([hx + sgn * hb[0], hy, -hb[2]])
        dir1 = np.array([sgn * math.sin(spread), 0.0, -math.cos(spread)])
        seg1 = start + np.outer(np.linspace(0, L1, max(int(L1 / 2), 2)), dir1)
        Rb = ac["bend_radius_mm"]
        arc_len = Rb * drop
        arc = np.array([seg1[-1] + dir1 * Rb * math.sin(t) + [0, -Rb * (1 - math.cos(t)), 0]
                        for t in np.linspace(0, drop, max(int(arc_len / 1.5), 3))[1:]])
        L2 = max(L - L1 - arc_len, 5.0)
        dir2 = dir1 * math.cos(drop) + np.array([0, -math.sin(drop), 0])
        seg2 = arc[-1] + np.outer(np.linspace(0, L2, max(int(L2 / 2), 2))[1:], dir2)
        path = np.vstack([seg1, arc, seg2])
        cum = np.r_[0, np.cumsum(np.linalg.norm(np.diff(path, axis=0), axis=1))]
        tip_start = cum[-1] - ac["tip_len_mm"]
        Va, Ta = mk.tube(path[cum <= tip_start + 1e-6], ac["wire_r_mm"], ac["wire_r_mm"] * 1.3, segments=8, up=[0, 1, 0])
        parts.append({"name": f"arm_{k}", "positions": Va / 1000, "triangles": Ta, "material": mi["metal_dark"]})
        Vt, Tt = mk.tube(path[cum >= tip_start - 2.0], ac["tip_r_mm"], ac["tip_r_mm"] * 1.2, segments=10, up=[0, 1, 0])
        parts.append({"name": f"tip_{k}", "positions": Vt / 1000, "triangles": Tt, "material": mi["tip_plastic"]})
        arms[k] = {"path_length_mm_ASSUMED": float(cum[-1]), "hinge_mm": [float(hx), float(hy)]}
    exts = set()
    for mt in mats:
        exts |= set(mt.get("extensions", {}).keys())
    glb = os.path.join(out, "frame.glb")
    size = write_glb(glb, parts, mats, exts, asset_note="r22 real-frame copy v4 (owner's glasses, photos)")
    t_total = time.time() - t0
    d_model = rp.dims(lens_mm["L"], lens_mm["R"])
    fx = np.concatenate([p_["positions"][:, 0] for p_ in parts if not p_["name"].startswith(("arm", "tip"))]) * 1000
    info.update({"copy_dimensions_mm": {**d_model, "front_width_total": float(fx.max() - fx.min()), "rim_wire": rim_w_mm,
                                        "arm_length_ASSUMED_not_measured": ac["length_mm"]},
                 "bridge": bridge_info, "pads_mm": pads, "arms": arms, "hinge_mm": {k: v.tolist() for k, v in hinge.items()},
                 "glb_bytes": size, "triangles": int(sum(len(p_["triangles"]) for p_ in parts)), "parts": [p_["name"] for p_ in parts],
                 "seconds": {"front_shape_photo2": t_front, "card9_fit_incl_bootstrap": t_fit, "total_photos_to_glb": t_total}})
    with open(os.path.join(out, "build.json"), "w", encoding="utf-8") as f:
        json.dump(info, f, indent=1, default=lambda o: o.tolist() if isinstance(o, np.ndarray) else float(o))
    with open(os.path.join(out, "front_template.json"), "w", encoding="utf-8") as f:
        json.dump({"lens_inner_mm": {k: v.tolist() for k, v in lens_mm.items()}, "rim_wire_mm": rim_w_mm}, f)
    # check pictures
    vis = img.copy()
    cv2.polylines(vis, [S0_px.astype(np.int32)], True, (0, 255, 0), 1, cv2.LINE_AA)
    for pt in clean["contour"]:
        cv2.circle(vis, (int(pt[0]), int(pt[1])), 1, (255, 0, 255), -1)
    if bp is not None:
        cv2.polylines(vis, [bp.astype(np.int32)], False, (255, 0, 255), 2)
    if end_r is not None:
        cv2.circle(vis, tuple(int(v_) for v_ in end_r["attach_px"]), 6, (255, 255, 0), 2)
    cv2.imwrite(os.path.join(out, "build_front_check.png"), vis[150:550, 250:850])
    sv = cv2.cvtColor(np.clip(R, 0, 255).astype(np.uint8), cv2.COLOR_GRAY2BGR)
    for cv_ in (left, right):
        cv2.polylines(sv, [((cv_ - off) * cr.PPM).astype(np.int32)], True, (255, 0, 255), 1, cv2.LINE_AA)
    for pt, r_ in zip(pts, rr):
        q = ((pt - off) * cr.PPM).astype(int)
        cv2.circle(sv, tuple(q), 2, (0, 255, 0) if r_ < 1.0 else (0, 0, 255), -1)
    cv2.imwrite(os.path.join(out, "build_card9_fit_check.png"), sv[250:1000, 600:2100])
    print(json.dumps({"card9_fit": info["card9_fit"], "copy_dimensions_mm": info["copy_dimensions_mm"], "glb_bytes": size,
                      "triangles": info["triangles"], "seconds": info["seconds"], "labels": info["labels"], "bridge": bridge_info},
                     indent=1, default=float))


if __name__ == "__main__":
    main()
