"""r22: build a 3D copy of the owner's real glasses from his photos (M1-style, adapted to real photos).

Usage: python build_frame.py CONFIG.json OUT_DIR

Inputs (CONFIG.json): build photo #2 (front shape), its masks (segment.py), card #9's edge lines
(card_edges.py) and rough lens centres by eye (lens_centres_by_eye.json), the assumed values
(arm length etc., each labelled). Nothing from the held-out photos.

Steps:
 1. Front shape from photo #2's frame mask: the two lens openings (holes in the mask), their inner
    edges smoothed (polar Fourier series, 12 terms), the rim wire width (median, px), the bridge
    (skeleton of the frame pixels between the openings), the end pieces (frame pixels just outside
    each rim on its outer side; a hidden side is mirrored from the other).
 2. Real size: the inner-edge points of both rims on card #9's plane (rays, card_ref.ray_points)
    are matched to the two inner edges from #2 by a similarity (scale, turn, shift), robust loss
    (soft L1, 0.3 mm), with and without mirroring (card #9 is seen from the back); the better is
    kept. Scale spread by 200 bootstrap refits.
 3. Mesh in metres (axes as r21 P.6: +Y up, front faces +Z, arms toward -Z, +X = wearer's left):
    rims = closed tubes along the inner edge moved out by half the wire width; bridge = tube along
    its skeleton; lenses = 2 mm discs filling the openings plus 0.5 mm (in the groove, ASSUMED);
    nose pads and pad arms by the rule in the research file A.1; hinges = small blocks; arms = tubes
    (ASSUMED length and bend, see CONFIG) with dark tips. Materials set by hand per part (D10).
 4. Writes OUT_DIR/frame.glb, OUT_DIR/build.json (every value, its source label, timings),
    OUT_DIR/front_template.json (the front shape in #2 px and in mm, for the checks),
    OUT_DIR/build_front_check.png and OUT_DIR/build_scale_check.png (for checking by eye).
"""
import json
import math
import os
import sys
import time

import cv2
import numpy as np
from scipy import ndimage
from scipy.optimize import least_squares
from scipy.spatial import cKDTree
from skimage.morphology import skeletonize

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
sys.path.insert(0, os.path.join(HERE, "..", "frame3d"))
import card_ref as cr  # noqa: E402
import meshkit as mk  # noqa: E402  (r21's helpers, read only)
from glb_io import write_glb  # noqa: E402  (r21's writer, read only)
from segment import load_masks  # noqa: E402

NHARM = 12


def polar_smooth(pts, c, nh=NHARM, n_out=360):
    d = pts - c
    ang = np.arctan2(d[:, 1], d[:, 0])
    r = np.hypot(d[:, 0], d[:, 1])
    cols = [np.ones_like(ang)]
    for k in range(1, nh + 1):
        cols += [np.cos(k * ang), np.sin(k * ang)]
    A = np.stack(cols, 1)
    coef = np.linalg.lstsq(A, r, rcond=None)[0]
    t = np.linspace(-np.pi, np.pi, n_out, endpoint=False)
    cols = [np.ones_like(t)]
    for k in range(1, nh + 1):
        cols += [np.cos(k * t), np.sin(k * t)]
    rr = np.stack(cols, 1) @ coef
    fit = np.stack(cols, 1)[:0]
    res = r - A @ coef
    return c + np.c_[rr * np.cos(t), rr * np.sin(t)], float(np.sqrt(np.mean(res ** 2)))


def openings(F):
    inv = (F == 0).astype(np.uint8)
    n, lab, st, cen = cv2.connectedComponentsWithStats(inv, connectivity=4)
    h, w = F.shape
    cands = []
    for k in range(1, n):
        x, y, ww, hh, a = st[k]
        if x == 0 or y == 0 or x + ww >= w or y + hh >= h or a < 2000 or a > 120000:
            continue
        reg = ndimage.binary_fill_holes(lab == k).astype(np.uint8)
        cs, _ = cv2.findContours(reg, cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_NONE)
        c = max(cs, key=cv2.contourArea)
        if len(c) < 20:
            continue
        (ex, ey), (ew, eh), _ = cv2.fitEllipse(c)
        fill = reg.sum() / (math.pi * ew * eh / 4)
        if fill < 0.85 or max(ew, eh) / min(ew, eh) > 1.6:
            continue
        cands.append({"k": k, "area": int(reg.sum()), "contour": c[:, 0, :].astype(float), "centre": np.array([ex, ey]), "mask": reg})
    cands.sort(key=lambda d: -d["area"])
    if len(cands) < 2:
        raise RuntimeError(f"found {len(cands)} lens openings in the front photo")
    a, b = cands[0], cands[1]
    return (a, b) if a["centre"][0] < b["centre"][0] else (b, a)


def rays_inner(F, o):
    """Replace o['contour'] by inner-edge points found by rays from o['centre'] on the mask F;
    points far from a first smooth fit (an arm or pad crossing) are dropped, then refitted."""
    c = o["centre"]
    r_eq = math.sqrt(o["area"] / math.pi)
    pts = []
    for a in np.arange(0, 360, 1.0):
        u = np.array([math.cos(math.radians(a)), math.sin(math.radians(a))])
        for r in np.arange(0.3 * r_eq, 1.8 * r_eq, 0.5):
            q = c + u * r
            xi, yi = int(round(q[0])), int(round(q[1]))
            if not (0 <= yi < F.shape[0] and 0 <= xi < F.shape[1]):
                break
            if F[yi, xi]:
                pts.append(q - u * 0.5)
                break
    pts = np.array(pts)
    keep = np.ones(len(pts), bool)
    for _ in range(3):
        sm, _ = polar_smooth(pts[keep], c, nh=6)
        tree = cKDTree(sm)
        d, _ = tree.query(pts)
        keep = d < max(3.0, 2.5 * np.median(d[keep]))
    o["contour"] = pts[keep]
    o["rays_kept"] = int(keep.sum())
    o["rays_hit"] = int(len(pts))
    mask = np.zeros_like(F)
    cv2.fillPoly(mask, [polar_smooth(pts[keep], c)[0].astype(np.int32)], 1)
    o["mask"] = mask


def rim_width(F, contour, c):
    widths = []
    for p in contour[::3]:
        u = p - c
        u /= np.linalg.norm(u)
        k = 0
        q = p + u * 1.0
        while k < 30:
            xi, yi = int(round(q[0])), int(round(q[1]))
            if not (0 <= yi < F.shape[0] and 0 <= xi < F.shape[1]) or not F[yi, xi]:
                break
            k += 1
            q = q + u
        if 1 <= k < 30:
            widths.append(k)
    return float(np.median(widths)), len(widths)


def bridge_path(F, oL, oR):
    """Skeleton of the frame pixels between the two openings (image coords)."""
    xl = oL["contour"][:, 0].max()
    xr = oR["contour"][:, 0].min()
    ytop = min(oL["contour"][:, 1].min(), oR["contour"][:, 1].min()) - 10
    ybot = max(oL["centre"][1], oR["centre"][1])
    box = np.zeros_like(F)
    x0, x1 = int(xl - 3), int(xr + 3)
    box[int(ytop):int(ybot), x0:x1] = 1
    rings = cv2.dilate((oL["mask"] | oR["mask"]).astype(np.uint8), np.ones((3, 3), np.uint8))
    cand = (F > 0) & (box > 0) & (rings == 0)
    n, lab, st, _ = cv2.connectedComponentsWithStats(cand.astype(np.uint8), connectivity=8)
    if n <= 1:
        return None, None
    # the piece spanning most of the gap
    best = max(range(1, n), key=lambda k: st[k, cv2.CC_STAT_WIDTH])
    piece = lab == best
    sk = skeletonize(piece)
    ys, xs = np.nonzero(sk)
    if len(xs) < 5:
        return None, None
    order = np.argsort(xs)
    pts = np.c_[xs[order], ys[order]].astype(float)
    # one y per x (median), then smooth
    ux = np.unique(pts[:, 0])
    py = np.array([np.median(pts[pts[:, 0] == x, 1]) for x in ux])
    py = ndimage.gaussian_filter1d(py, 2.0)
    width = float(2 * np.median(ndimage.distance_transform_edt(piece)[sk]))
    return np.c_[ux, py], width


def end_pieces(F, o, rim_w, side):
    """Frame pixels just outside the rim on its outer side (side = -1 picture-left, +1 right)."""
    c = o["centre"]
    ring = cv2.dilate(o["mask"].astype(np.uint8), cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (2 * int(rim_w) + 7, 2 * int(rim_w) + 7)))
    near = cv2.dilate(ring, cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (41, 41)))
    cand = (F > 0) & (near > 0) & (ring == 0)
    ys, xs = np.nonzero(cand)
    if len(xs) == 0:
        return None
    rx = (o["contour"][:, 0].max() - o["contour"][:, 0].min()) / 2
    sel = (xs - c[0]) * side > 0.6 * rx
    if sel.sum() < 15:
        return None
    xs, ys = xs[sel], ys[sel]
    # the attachment point: candidate pixel closest to the rim ring
    dist = ndimage.distance_transform_edt(ring == 0)
    k = int(np.argmin(dist[ys, xs]))
    return {"attach_px": [float(xs[k]), float(ys[k])], "n_px": int(sel.sum())}


def card_points(cfg):
    info = json.load(open(cfg["card_edges"], encoding="utf-8"))
    eye = json.load(open(cfg["lens_centres_by_eye"], encoding="utf-8"))[cfg["card_key"]]
    img = cv2.imread(info["photo"])
    grey = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY).astype(np.float32)
    Hm, kind = cr.mapping(info)
    R, S = cr.rectify(grey, Hm)
    pts = []
    for c_px in eye["lens_centres_px"]:
        c = cr.to_rect(c_px, Hm, S)
        inner, outer = cr.ray_points(R, c)
        pts.append(inner)
    P = np.vstack(pts)
    mm = P / cr.PPM + np.array([cr.RANGE[0], cr.RANGE[1]])
    centres_mm = [cr.to_rect(c, Hm, S) / cr.PPM + np.array([cr.RANGE[0], cr.RANGE[1]]) for c in eye["lens_centres_px"]]
    return mm, np.array(centres_mm), R, S, kind


def fit_similarity(tmpl_pts, tmpl_c, target, target_c, mirror, f_scale=0.3, x0=None):
    """Find (s, th, tx, ty): target ~ s R(th) M tmpl + t. Residual = distance (mm) from each target
    point to the nearest template point (template inverse-mapped)."""
    M = np.diag([-1.0, 1.0]) if mirror else np.eye(2)
    T = tmpl_pts @ M.T
    tree = cKDTree(T)
    Tc = tmpl_c @ M.T
    if x0 is None:
        v_t = Tc[1] - Tc[0]
        v_g = target_c[1] - target_c[0]
        if mirror:
            v_g = target_c[0] - target_c[1]
            v_t = Tc[0] - Tc[1]
        s0 = np.linalg.norm(target_c[1] - target_c[0]) / np.linalg.norm(Tc[1] - Tc[0])
        th0 = math.atan2(v_g[1], v_g[0]) - math.atan2(v_t[1], v_t[0])
        Rm = np.array([[math.cos(th0), -math.sin(th0)], [math.sin(th0), math.cos(th0)]])
        t0 = target_c.mean(0) - s0 * (Rm @ Tc.mean(0))
        x0 = [s0, th0, t0[0], t0[1]]

    def res(p):
        s, th, tx, ty = p
        Rm = np.array([[math.cos(th), -math.sin(th)], [math.sin(th), math.cos(th)]])
        back = ((target - [tx, ty]) @ Rm) / s
        d, _ = tree.query(back)
        return d * s

    r = least_squares(res, x0, loss="soft_l1", f_scale=f_scale, x_scale=[0.01, 0.01, 1, 1])
    rr = res(r.x)
    return r.x, float(np.sum(np.minimum(rr, 1.0) ** 2)), rr


def main():
    cfg = json.load(open(sys.argv[1], encoding="utf-8"))
    out = sys.argv[2]
    os.makedirs(out, exist_ok=True)
    t0 = time.time()
    info = {"config": cfg, "labels": {}}
    # ---------- 1. front shape from photo #2
    img = cv2.imread(cfg["front_photo"])
    m = load_masks(cfg["front_masks"])
    F = (m["frame_all"] & ~m["hand"]).astype(np.uint8)
    F = cv2.morphologyEx(F, cv2.MORPH_CLOSE, np.ones((3, 3), np.uint8))
    # build v1 (01:12) found no opening: shine on the metal breaks the rims' dark line in a few
    # places (SEEN), so the openings leak. Rule since v2: walls = frame pixels + hands, closed with
    # the smallest disc (5, 9, 13 px) that gives two round openings; the size used is recorded.
    wall0 = ((m["frame_all"] | m["hand"]) > 0).astype(np.uint8)
    oL = oR = None
    for kd in (5, 9, 13):
        wall = cv2.morphologyEx(wall0, cv2.MORPH_CLOSE, cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (kd, kd)))
        try:
            oL, oR = openings(wall)
            info["opening_close_px"] = kd
            break
        except RuntimeError as e:
            info.setdefault("opening_tries", []).append(f"close {kd}: {e}")
    if oL is None:
        # build v2 (01:13) failed the same way (gaps up to 13 px stay open). Rule since v3: a very
        # large closing (31 px) only to find each opening's rough centre; then rays from that centre
        # on the real mask (first frame pixel = inner edge); a gap only loses a few rays.
        wall = cv2.morphologyEx(wall0, cv2.MORPH_CLOSE, cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (31, 31)))
        oL, oR = openings(wall)
        info["opening_close_px"] = 31
        info["opening_method"] = "rays from the rough centre (v3)"
        for o in (oL, oR):
            rays_inner(F, o)
    tmpl = {}
    for key, o in (("img_left", oL), ("img_right", oR)):
        sm, rms = polar_smooth(o["contour"], o["centre"])
        w, nw = rim_width(F, o["contour"], o["centre"])
        tmpl[key] = {"inner_px": sm, "centre_px": sm.mean(0), "fourier_rms_px": rms, "rim_w_px": w, "rim_w_samples": nw,
                     "raw_contour_n": int(len(o["contour"]))}
    rim_w_px = float(np.median([tmpl[k]["rim_w_px"] for k in tmpl]))
    bp, bw = bridge_path(F, oL, oR)
    ends = {"img_left": end_pieces(F, oL, rim_w_px, -1), "img_right": end_pieces(F, oR, rim_w_px, +1)}
    t_front = time.time() - t0
    # ---------- 2. scale from card #9
    target, target_c, Rc, Sc, kind = card_points(cfg)
    T_all = np.vstack([tmpl["img_left"]["inner_px"], tmpl["img_right"]["inner_px"]])
    T_c = np.array([tmpl["img_left"]["centre_px"], tmpl["img_right"]["centre_px"]])
    fits = {}
    for mirror in (True, False):
        p, cost, rr = fit_similarity(T_all, T_c, target, target_c, mirror)
        fits[mirror] = (p, cost, rr)
    mirror = min(fits, key=lambda k: fits[k][1])
    p, cost, rr = fits[mirror]
    s_mm_per_px = float(p[0])
    inl = rr < 1.0
    rng = np.random.default_rng(5)
    boot = []
    for _ in range(200):
        idx = rng.integers(0, len(target), len(target))
        pb, _, _ = fit_similarity(T_all, T_c, target[idx], target_c, mirror, x0=p)
        boot.append(pb[0])
    s_sd = float(np.std(boot))
    t_scale = time.time() - t0 - t_front
    info["scale"] = {"source": "card #9 rim edge points matched to photo #2's front shape (similarity)", "mm_per_px_photo2": s_mm_per_px,
                     "sd_bootstrap": s_sd, "sd_rel": s_sd / s_mm_per_px, "mirrored": bool(mirror), "card_mapping": kind,
                     "turn_deg": math.degrees(p[1]), "n_card_points": int(len(target)), "n_within_1mm": int(inl.sum()),
                     "median_dist_mm_inliers": float(np.median(rr[inl])), "cost_mirror": fits[True][1], "cost_no_mirror": fits[False][1]}
    # ---------- 3. front in mm (model axes)
    cmid = T_c.mean(0)
    v = T_c[1] - T_c[0]
    ang = math.atan2(v[1], v[0])
    Rrot = np.array([[math.cos(-ang), -math.sin(-ang)], [math.sin(-ang), math.cos(-ang)]])

    def to_mm(px):
        q = (np.asarray(px, float) - cmid) @ Rrot.T * s_mm_per_px
        return np.c_[q[:, 0], -q[:, 1]]           # picture right = +X (front view), picture up = +Y

    sym = cfg.get("symmetrise", True)
    lens = {}
    for key in ("img_left", "img_right"):
        lens[key] = to_mm(tmpl[key]["inner_px"])
    if sym:
        # one lens shape: the picture-right lens and the mirrored picture-left lens averaged by angle
        def radial(curve):
            c = curve.mean(0)
            d = curve - c
            a = np.arctan2(d[:, 1], d[:, 0])
            r = np.hypot(d[:, 0], d[:, 1])
            o = np.argsort(a)
            t = np.linspace(-np.pi, np.pi, 360, endpoint=False)
            return c, np.interp(t, a[o], r[o], period=2 * np.pi), t
        cR, rR, tt = radial(lens["img_right"])
        mL = lens["img_left"] * [-1, 1]
        cL_, rL, _ = radial(mL)
        rm = (rR + rL) / 2
        cx = (cR[0] + (-cL_[0])) / 2
        cy = (cR[1] + cL_[1]) / 2
        shape = np.c_[rm * np.cos(tt), rm * np.sin(tt)]
        lens["img_right"] = shape + [cx, cy]
        lens["img_left"] = shape * [-1, 1] + [-cx, cy]
        info["labels"]["symmetrise"] = "JUDGEMENT: the two lenses made identical (mirror average); real frames are symmetric"
    # wearer's left = +X = picture right in a front view
    lens_mm = {"L": lens["img_right"], "R": lens["img_left"]}
    rim_w_mm = rim_w_px * s_mm_per_px
    info["front"] = {"rim_wire_mm": rim_w_mm, "rim_w_px": rim_w_px, "fourier_rms_px": [tmpl[k]["fourier_rms_px"] for k in tmpl],
                     "bridge_found": bp is not None, "bridge_width_mm": None if bw is None else bw * s_mm_per_px,
                     "end_pieces_px": ends}
    # ---------- mesh parts (mm, then metres)
    parts, mats = [], cfg["materials"]
    mat_idx = {mm_["name"]: i for i, mm_ in enumerate(mats)}
    rr_ = rim_w_mm / 2
    for k in ("L", "R"):
        cin = lens_mm[k]
        c = cin.mean(0)
        d = cin - c
        cen = cin + d / np.linalg.norm(d, axis=1, keepdims=True) * rr_
        path = np.c_[cen, np.zeros(len(cen))]
        V, T = mk.tube(path[::3], rr_, rr_, closed=True, segments=8)
        parts.append({"name": f"rim_{k}", "positions": V / 1000, "triangles": T, "material": mat_idx["metal_dark"]})
        # lens: disc filling the opening + 0.5 mm into the groove, 2 mm thick, centred on the rim plane
        lo = cin + d / np.linalg.norm(d, axis=1, keepdims=True) * 0.5
        lt = cfg["lens_thickness_mm"]
        Vl, Tl = mk.extruded_disc(lo[::4], lambda x, y: np.full_like(x, lt / 2), lt)
        parts.append({"name": f"lens_{k}", "positions": Vl / 1000, "triangles": Tl, "material": mat_idx["lens_clear"]})
    # bridge
    if bp is not None:
        bmm = to_mm(bp)
        if sym:
            bmm = (bmm + (bmm[::-1] * [-1, 1])) / 2
        path = np.c_[bmm, np.zeros(len(bmm))][::2]
        rb = max(bw * s_mm_per_px / 2, 0.5)
        Vb, Tb = mk.tube(path, rb, rb, segments=8)
        parts.append({"name": "bridge", "positions": Vb / 1000, "triangles": Tb, "material": mat_idx["metal_dark"]})
    # nose pads by the rule (research file A.1)
    pr = cfg["pad_rule"]
    pads_info = {}
    for k, sgn in (("L", 1), ("R", -1)):
        cin = lens_mm[k]
        x_nasal = cin[:, 0].min() if sgn > 0 else cin[:, 0].max()
        ylo, yhi = cin[:, 1].min(), cin[:, 1].max()
        px_ = x_nasal - sgn * pr["inward_mm"]
        py_ = ylo + pr["height_frac"] * (yhi - ylo)
        pz_ = -pr["behind_mm"]
        rot = mk.rot_y(sgn * pr["turn_deg"])
        Vp, Tp = mk.ellipsoid([px_, py_, pz_], [pr["thick_mm"] / 2, pr["h_mm"] / 2, pr["w_mm"] / 2], rot=mk.rot_y(90) @ rot if False else rot, nu=16, nv=8)
        # ellipsoid radii: x = thickness/2 across... make the pad face sideways toward the nose
        Vp, Tp = mk.ellipsoid([0, 0, 0], [pr["thick_mm"] / 2, pr["h_mm"] / 2, pr["w_mm"] / 2], nu=16, nv=8)
        Vp = Vp @ rot.T + [px_, py_, pz_]
        parts.append({"name": f"pad_{k}", "positions": Vp / 1000, "triangles": Tp, "material": mat_idx["pad_amber"]})
        # pad arm: from the rim's nasal point at that height to the pad
        j = int(np.argmin(np.abs(cin[:, 1] - py_) + 100 * ((cin[:, 0] - cin.mean(0)[0]) * sgn > 0)))
        a0 = np.array([cin[j, 0], cin[j, 1], 0.0])
        a1 = np.array([px_, py_ + 1.0, pz_ * 0.4])
        a2 = np.array([px_ + sgn * 0.5, py_, pz_ + 0.5])
        arm_path = np.vstack([a0, a1, a2])
        arm_path = np.vstack([np.linspace(arm_path[i], arm_path[i + 1], 5)[:-1] for i in range(2)] + [a2[None]])
        Va, Ta = mk.tube(arm_path, pr["arm_r_mm"], pr["arm_r_mm"], segments=6)
        parts.append({"name": f"padarm_{k}", "positions": Va / 1000, "triangles": Ta, "material": mat_idx["metal_dark"]})
        pads_info[k] = [px_, py_, pz_]
    # hinges: from the end pieces (picture right = wearer's left in a front view)
    hinge = {}
    for k, key, sgn in (("L", "img_right", 1), ("R", "img_left", -1)):
        e = ends[key]
        if e is not None:
            hinge[k] = to_mm([e["attach_px"]])[0]
    if "L" in hinge and "R" not in hinge:
        hinge["R"] = hinge["L"] * [-1, 1]
        info["labels"]["hinge_R"] = "mirrored from the left (hidden in photo #2)"
    if "R" in hinge and "L" not in hinge:
        hinge["L"] = hinge["R"] * [-1, 1]
        info["labels"]["hinge_L"] = "mirrored from the right (hidden in photo #2)"
    if not hinge:
        for k, sgn in (("L", 1), ("R", -1)):
            cin = lens_mm[k]
            j = int(np.argmax(cin[:, 0] * sgn))
            hinge[k] = cin[j] + [sgn * rr_, 0]
        info["labels"]["hinges"] = "not found in photo #2: placed at the rims' outermost points (ASSUMED)"
    if sym and "L" in hinge and "R" in hinge:
        hx = (hinge["L"][0] - hinge["R"][0]) / 2
        hy = (hinge["L"][1] + hinge["R"][1]) / 2
        hinge = {"L": np.array([hx, hy]), "R": np.array([-hx, hy])}
    ac = cfg["arm"]
    arms_info = {}
    for k, sgn in (("L", 1), ("R", -1)):
        hx, hy = hinge[k]
        hb = cfg["hinge_block_mm"]
        Vh, Th = mk.box([hx + sgn * hb[0] / 2, hy, -hb[2] / 2], hb)
        parts.append({"name": f"hinge_{k}", "positions": Vh / 1000, "triangles": Th, "material": mat_idx["metal_dark"]})
        # arm path: straight back with an outward spread, then a downward bend over a radius
        L = ac["length_mm"]
        L1 = ac["bend_at_frac"] * L
        spread = math.radians(ac["spread_deg"])
        drop = math.radians(ac["drop_deg"])
        start = np.array([hx + sgn * hb[0], hy, -hb[2]])
        dir1 = np.array([sgn * math.sin(spread), 0.0, -math.cos(spread)])
        n1 = max(int(L1 / 2), 2)
        seg1 = start + np.outer(np.linspace(0, L1, n1), dir1)
        Rb = ac["bend_radius_mm"]
        arc_len = Rb * drop
        na = max(int(arc_len / 1.5), 3)
        arc = []
        for t in np.linspace(0, drop, na)[1:]:
            back = Rb * math.sin(t)
            down = Rb * (1 - math.cos(t))
            arc.append(seg1[-1] + dir1 * back + np.array([0, -down, 0]))
        arc = np.array(arc)
        L2 = max(L - L1 - arc_len, 5.0)
        dir2 = dir1 * math.cos(drop) + np.array([0, -math.sin(drop), 0])
        n2 = max(int(L2 / 2), 2)
        seg2 = arc[-1] + np.outer(np.linspace(0, L2, n2)[1:], dir2)
        path = np.vstack([seg1, arc, seg2])
        cum = np.r_[0, np.cumsum(np.linalg.norm(np.diff(path, axis=0), axis=1))]
        tip_start = cum[-1] - ac["tip_len_mm"]
        wire = path[cum <= tip_start + 1e-6]
        tip = path[cum >= tip_start - 2.0]
        Va, Ta = mk.tube(wire, ac["wire_r_mm"], ac["wire_r_mm"] * 1.3, segments=8, up=[0, 1, 0])
        parts.append({"name": f"arm_{k}", "positions": Va / 1000, "triangles": Ta, "material": mat_idx["metal_dark"]})
        Vt, Tt = mk.tube(tip, ac["tip_r_mm"], ac["tip_r_mm"] * 1.2, segments=10, up=[0, 1, 0])
        parts.append({"name": f"tip_{k}", "positions": Vt / 1000, "triangles": Tt, "material": mat_idx["tip_plastic"]})
        arms_info[k] = {"path_length_mm": float(cum[-1]), "hinge_mm": [float(hx), float(hy)]}
    exts = set()
    for mt in mats:
        exts |= set(mt.get("extensions", {}).keys())
    glb = os.path.join(out, "frame.glb")
    size = write_glb(glb, parts, mats, exts, asset_note="r22 real-frame copy (photos of the owner's glasses)")
    t_total = time.time() - t0
    # dimensions of the copy (same definitions as the reference; from the lens openings, mm)
    def ext(curve, u):
        return float((curve @ u).max() - (curve @ u).min())
    cL, cR = lens_mm["L"].mean(0), lens_mm["R"].mean(0)
    u = (cL - cR) / np.linalg.norm(cL - cR)
    pvec = np.array([-u[1], u[0]])
    A = [ext(lens_mm[k], u) for k in ("L", "R")]
    B = [ext(lens_mm[k], pvec) for k in ("L", "R")]
    allx = np.concatenate([np.concatenate([p["positions"][:, 0] for p in parts if not p["name"].startswith(("arm", "tip"))])]) * 1000
    info["copy_dimensions_mm"] = {"A_L": A[0], "A_R": A[1], "B_L": B[0], "B_R": B[1], "C": float(np.linalg.norm(cL - cR)),
                                  "DBL": float(np.linalg.norm(cL - cR) - np.mean(A)), "front_width_total": float(allx.max() - allx.min()),
                                  "arm_length_L": arms_info["L"]["path_length_mm"], "arm_length_R": arms_info["R"]["path_length_mm"],
                                  "rim_wire": rim_w_mm}
    info["pads_mm"] = pads_info
    info["arms"] = arms_info
    info["glb_bytes"] = size
    info["triangles"] = int(sum(len(p["triangles"]) for p in parts))
    info["parts"] = [p["name"] for p in parts]
    info["seconds"] = {"front_shape": t_front, "scale_fit_incl_bootstrap": t_scale, "total_photos_to_glb": t_total}
    with open(os.path.join(out, "build.json"), "w", encoding="utf-8") as f:
        json.dump(info, f, indent=1, default=lambda o: o.tolist() if isinstance(o, np.ndarray) else float(o))
    with open(os.path.join(out, "front_template.json"), "w", encoding="utf-8") as f:
        json.dump({"lens_inner_mm": {k: v.tolist() for k, v in lens_mm.items()}, "rim_wire_mm": rim_w_mm,
                   "photo2_inner_px": {k: tmpl[k]["inner_px"].tolist() for k in tmpl}, "mm_per_px_photo2": s_mm_per_px}, f)
    # check pictures
    vis = img.copy()
    for key in tmpl:
        cv2.polylines(vis, [tmpl[key]["inner_px"].astype(np.int32)], True, (0, 255, 0), 1, cv2.LINE_AA)
    if bp is not None:
        cv2.polylines(vis, [bp.astype(np.int32)], False, (255, 0, 255), 2)
    for key, e in ends.items():
        if e is not None:
            cv2.circle(vis, tuple(int(v) for v in e["attach_px"]), 6, (255, 255, 0), 2)
    cv2.imwrite(os.path.join(out, "build_front_check.png"), vis)
    sv = cv2.cvtColor(np.clip(Rc, 0, 255).astype(np.uint8), cv2.COLOR_GRAY2BGR)
    pp = p
    Mm = np.diag([-1.0, 1.0]) if mirror else np.eye(2)
    Rm = np.array([[math.cos(pp[1]), -math.sin(pp[1])], [math.sin(pp[1]), math.cos(pp[1])]])
    for key in tmpl:
        q = (pp[0] * (tmpl[key]["inner_px"] @ Mm.T) @ Rm.T + pp[2:4])
        qq = ((q - [cr.RANGE[0], cr.RANGE[1]]) * cr.PPM).astype(np.int32)
        cv2.polylines(sv, [qq], True, (255, 0, 255), 1, cv2.LINE_AA)
    for pt, r_ in zip(target, rr):
        q = ((pt - [cr.RANGE[0], cr.RANGE[1]]) * cr.PPM).astype(int)
        cv2.circle(sv, tuple(q), 1, (0, 255, 0) if r_ < 1.0 else (0, 0, 255), -1)
    cv2.imwrite(os.path.join(out, "build_scale_check.png"), sv)
    print(json.dumps({"scale": info["scale"], "copy_dimensions_mm": info["copy_dimensions_mm"], "glb_bytes": size,
                      "triangles": info["triangles"], "seconds": info["seconds"], "labels": info["labels"],
                      "front": {k: v for k, v in info["front"].items() if k != "end_pieces_px"}, "ends": ends}, indent=1, default=float))


if __name__ == "__main__":
    main()
