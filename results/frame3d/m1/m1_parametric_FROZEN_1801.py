"""Method M1 of r21: build a frame from three product photos (front, left side, top), their
clean plates, the camera data and the product-page facts (printed size, frame type, lens type).
Reads only through capture_io (never the true models).

Usage: python m1_parametric.py ID CONDITION OUT_DIR      (CONDITION = clean | degraded)
Writes OUT_DIR/ID.glb (metres, parts: frame_front, lens_L, lens_R, arm_L, arm_R, hinge_L,
hinge_R) and OUT_DIR/ID_m1.json (what was estimated, timings, debug pictures).

Steps:
 1. Segment each photo against its plate (colour difference > T_OBJ).
 2. Front photo: find the two lens openings (holes for clear lenses; big blobs for tinted lenses,
    minus a rim of other colour for full-rim tinted frames). Scale: the printed A + DBL equals the
    distance between the two opening box centres (mm per pixel at the front plane); with the
    focal length this also gives the front plane's distance from the camera.
 3. Top photo: the front's curve (face-form wrap) and depth; the arms' sideways path and width.
 4. Side photo: the arms' up-down path and height.
 5. Mesh: front = the front mask (frame only) extruded by the measured depth (marching cubes on a
    0.25 mm grid), bent by the measured wrap; lenses = the openings, 2 mm thick, in the middle of
    the front; arms = tubes along the measured path; hinges = small blocks where arms meet the front.
 6. Materials from the photos where possible (see estimate_materials).
"""
import json
import math
import os
import sys
import time

import cv2
import numpy as np
from scipy import ndimage
from skimage.measure import marching_cubes

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import capture_io as cio  # noqa: E402
import meshkit as mk  # noqa: E402
from glb_io import write_glb  # noqa: E402

# Tunable values (tuned on T1 to T3 only; frozen before the judging runs; see the research file)
P = {
    "T_OBJ": 14.0,        # colour difference (0..255) that counts as "object"
    "R_OPEN": 9,          # px, opening radius that removes thin wires but keeps lens blobs
    "T_COL": 40.0,        # colour distance from the lens colour that marks rim pixels (tinted full-rim)
    "GRID": 0.25,         # mm, voxel size of the front and lens meshes
    "SMOOTH": 0.8,        # voxels, Gaussian smoothing before marching cubes
    "LENS_T": 2.0,        # mm, lens thickness (assumed)
    "MIN_HOLE_PX": 15000,
    "ARM_SMOOTH": 3.0,     # mm, smoothing of the arm path
    "T_FRONT_acetate": 40.0,  # front-photo threshold for acetate (tuned on T1; FROZEN 18:01)
}


P.update(json.loads(os.environ.get("M1_PARAMS", "{}")))   # tuning runs only (logged in the output json)


def object_mask(ph, pl, thr=None):
    d = np.abs(ph - pl).max(axis=2)
    m = (d > (P["T_OBJ"] if thr is None else thr)).astype(np.uint8)
    m = cv2.morphologyEx(m, cv2.MORPH_CLOSE, np.ones((3, 3), np.uint8))
    n, lab, st, _ = cv2.connectedComponentsWithStats(m, connectivity=8)
    keep = np.zeros(n, bool)
    keep[1:] = st[1:, cv2.CC_STAT_AREA] >= 60
    return keep[lab].astype(np.uint8), d


def holes(mask):
    inv = (mask == 0).astype(np.uint8)
    n, lab, st, cen = cv2.connectedComponentsWithStats(inv, connectivity=4)
    h, w = mask.shape
    out = []
    for k in range(1, n):
        x, y, ww, hh, a = st[k]
        if x == 0 or y == 0 or x + ww >= w or y + hh >= h or a < P["MIN_HOLE_PX"]:
            continue
        out.append((k, a, cen[k][0]))
    return out, lab


def lens_regions(ph, pl, O, frame_type, lens_type):
    """Returns (left_mask, right_mask) of the lens openings in the front photo (left = wearer's
    left = image right, because the camera looks at the front)."""
    xs = np.nonzero(O.any(0))[0]
    xmid = (xs.min() + xs.max()) / 2
    regions = {}
    if lens_type == "clear":
        hs, lab = holes(O)
        for side, key in ((1, "L"), (-1, "R")):
            c = [hh for hh in hs if (hh[2] - xmid) * side > 0]
            if c:
                k = max(c, key=lambda t: t[1])[0]
                regions[key] = (lab == k).astype(np.uint8)
    else:
        ker = cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (2 * P["R_OPEN"] + 1, 2 * P["R_OPEN"] + 1))
        blobs = cv2.morphologyEx(O, cv2.MORPH_OPEN, ker)
        n, lab, st, cen = cv2.connectedComponentsWithStats(blobs, connectivity=8)
        for side, key in ((1, "L"), (-1, "R")):
            c = [k for k in range(1, n) if (cen[k][0] - xmid) * side > 0 and st[k, cv2.CC_STAT_AREA] >= P["MIN_HOLE_PX"]]
            if not c:
                continue
            k = max(c, key=lambda k: st[k, cv2.CC_STAT_AREA])
            blob = (lab == k).astype(np.uint8)
            if frame_type != "rimless":
                # remove the rim: pixels whose colour is far from the lens's median colour
                inner = cv2.erode(blob, np.ones((15, 15), np.uint8))
                med = np.median(ph[inner > 0], axis=0)
                dist = np.linalg.norm(ph - med[None, None, :], axis=2)
                core = ((dist < P["T_COL"]) & (blob > 0)).astype(np.uint8)
                n2, lab2, st2, _ = cv2.connectedComponentsWithStats(core, connectivity=4)
                if n2 > 1:
                    k2 = 1 + int(np.argmax(st2[1:, cv2.CC_STAT_AREA]))
                    core = (lab2 == k2).astype(np.uint8)
                    core = ndimage.binary_fill_holes(core).astype(np.uint8)
                    blob = core
            regions[key] = blob
    return regions


def box_of(m):
    ys, xs = np.nonzero(m)
    return xs.min(), ys.min(), xs.max() + 1, ys.max() + 1


def extrude_mask(mask_mm, lo, step, depth, smooth):
    """mask_mm: 2D array on a metric grid (rows = y from lo[1] upward, cols = x from lo[0]).
    Returns vertices (x, y, zlocal in [0, -depth]) and triangles of a closed surface."""
    nz = int(math.ceil(depth / step))
    pad = 3
    H, W = mask_mm.shape
    vol = np.zeros((W + 2 * pad, H + 2 * pad, nz + 2 * pad), np.float32)
    vol[pad:pad + W, pad:pad + H, pad:pad + nz] = mask_mm.T[:, :, None]
    if smooth > 0:
        vol = ndimage.gaussian_filter(vol, smooth)
    verts, faces, _, _ = marching_cubes(vol, 0.5, spacing=(step, step, step))
    x = verts[:, 0] - pad * step + lo[0]
    y = verts[:, 1] - pad * step + lo[1]
    z = -(verts[:, 2] - pad * step)
    # scale z so the slab spans exactly the depth
    z = z * (depth / (nz * step))
    V = np.c_[x, y, z]
    return V, mk.fix_orientation(V, faces[:, ::-1].astype(np.int64), consistent=False)


def to_metric(mask, u0, v0, s_mm, cx, cy, ty_mm, step):
    """Resample a front-photo mask to a metric grid. Pixel (u, v) -> X = (u-cx)*s, Y = ty - (v-cy)*s."""
    ys, xs = np.nonzero(mask)
    X = (xs - cx) * s_mm
    Y = ty_mm - (ys - cy) * s_mm
    lo = np.array([X.min() - 1, Y.min() - 1])
    hi = np.array([X.max() + 1, Y.max() + 1])
    W = int((hi[0] - lo[0]) / step) + 1
    H = int((hi[1] - lo[1]) / step) + 1
    # inverse map: grid cell centre -> pixel
    gx = lo[0] + (np.arange(W) + 0.5) * step
    gy = lo[1] + (np.arange(H) + 0.5) * step
    uu = gx / s_mm + cx
    vv = cy - (gy - ty_mm) / s_mm
    mapx, mapy = np.meshgrid(uu.astype(np.float32), vv.astype(np.float32))
    out = cv2.remap(mask.astype(np.float32), mapx, mapy, cv2.INTER_LINEAR)
    return (out > 0.5).astype(np.float32), lo


def srgb_to_lin(c):
    c = np.asarray(c, float) / 255.0
    return np.where(c <= 0.04045, c / 12.92, ((c + 0.055) / 1.055) ** 2.4)


def run(fid, condition, out_dir):
    t0 = time.time()
    info = {"id": fid, "condition": condition, "params": dict(P)}
    prod = cio.PRODUCT[fid]
    A_p, DBL_p, TL_p = prod["printed"]
    cams = {n: cio.camera(n) for n in ("front", "side_L", "top")}
    tgt = np.array(cams["front"]["target"]) * 1000.0
    dist_mm = cio.camera("front")["pos"][2] * 1000.0 - tgt[2]
    f_px = cams["front"]["K"][0, 0]
    cx, cy = cams["front"]["K"][0, 2], cams["front"]["K"][1, 2]

    # ---- front photo
    ph, pl = cio.photo(fid, "front", condition)
    O, diff = object_mask(ph, pl, P.get("T_FRONT_" + prod["frame"], P["T_OBJ"]))
    lr = lens_regions(ph, pl, O, prod["frame"], prod["lens"])
    if "L" not in lr or "R" not in lr:
        raise RuntimeError(f"lens openings not found in the front photo (found {list(lr)})")
    bl, br = box_of(lr["L"]), box_of(lr["R"])
    cL = ((bl[0] + bl[2]) / 2, (bl[1] + bl[3]) / 2)
    cR = ((br[0] + br[2]) / 2, (br[1] + br[3]) / 2)
    c_px = math.hypot(cL[0] - cR[0], cL[1] - cR[1])
    s = (A_p + DBL_p) / c_px                     # mm per pixel at the front plane
    Zf = f_px * s                                # mm, camera to front plane
    z_front_plane = tgt[2] + dist_mm - Zf        # world z of the front plane (mm)
    info.update({"c_px": c_px, "mm_per_px_front": s, "front_plane_distance_mm": Zf, "z_front_plane_mm": z_front_plane})
    frame_mask = O.copy()
    lens_all = np.zeros_like(O)
    for k in ("L", "R"):
        lens_all |= lr[k]
    frame_mask[lens_all > 0] = 0
    if prod["frame"] == "rimless":
        frame_mask = cv2.morphologyEx(frame_mask, cv2.MORPH_OPEN, np.ones((2, 2), np.uint8))

    # ---- top photo: front curve, depth, arms in x-z
    pht, plt_ = cio.photo(fid, "top", condition)
    Ot, _ = object_mask(pht, plt_)
    cam_h = cams["top"]["pos"][1] * 1000.0                    # top camera height (mm)
    # per front-photo column: top and bottom of the front (frame + lenses), as functions of X
    front_all = ((frame_mask > 0) | (lens_all > 0)).astype(np.uint8)
    colsF = np.nonzero(front_all.any(0))[0]
    XF = (colsF - cx) * s + tgt[0]
    YtopF = np.array([tgt[1] - (np.nonzero(front_all[:, c])[0].min() - cy) * s for c in colsF])
    YbotF = np.array([tgt[1] - (np.nonzero(front_all[:, c])[0].max() - cy) * s for c in colsF])
    Ytop_at = lambda X: np.interp(X, XF, YtopF)               # noqa: E731
    Ybot_at = lambda X: np.interp(X, XF, YbotF)               # noqa: E731
    st = (cam_h - YtopF.max()) / f_px
    ctx, cty = cams["top"]["K"][0, 2], cams["top"]["K"][1, 2]
    # image right = -Z, image down = +X (see cameras.py). Each top-view row is turned into X
    # with the distance to the front's top at that X (one refinement step).
    rows = np.nonzero(Ot.any(1))[0]
    X0 = (np.arange(Ot.shape[0]) - cty) * st + tgt[0]
    Xrow = (np.arange(Ot.shape[0]) - cty) * (cam_h - Ytop_at(X0)) / f_px + tgt[0]
    front_u = np.full(Ot.shape[0], np.nan)
    far_u = np.full(Ot.shape[0], np.nan)
    for r in rows:
        cols = np.nonzero(Ot[r])[0]
        front_u[r] = cols.min()
        k = 1
        while k < len(cols) and cols[k] == cols[k - 1] + 1:
            k += 1
        far_u[r] = cols[k - 1]
    # front-most z per row: the front's top edge, at the top's distance
    Zfront_row = tgt[2] - (front_u - ctx) * (cam_h - Ytop_at(Xrow)) / f_px
    # far end of the band: the camera is behind the front plane, so it sees the front's back face
    # down to the bottom; that end is at the bottom's distance
    Zfar_row = tgt[2] - (far_u - ctx) * (cam_h - Ybot_at(Xrow)) / f_px
    # front width from the front photo
    xs_obj = (np.nonzero(frame_mask.any(0))[0] - cx) * s
    halfw = max(abs(xs_obj.min()), abs(xs_obj.max()))
    sel = np.isfinite(Zfront_row) & (np.abs(Xrow) < halfw * 0.97)
    Xs, Zs = Xrow[sel], Zfront_row[sel]
    # robust even fit z = a + b X^2 + c X^4
    Amat = np.c_[np.ones_like(Xs), Xs ** 2, Xs ** 4]
    coef = np.linalg.lstsq(Amat, Zs, rcond=None)[0]
    for _ in range(3):
        res = Zs - Amat @ coef
        keep = np.abs(res) < 3 * np.median(np.abs(res)) + 0.2
        coef = np.linalg.lstsq(Amat[keep], Zs[keep], rcond=None)[0]
    wrap = lambda X: coef[0] + coef[1] * X ** 2 + coef[2] * X ** 4   # noqa: E731
    # front depth: band thickness in the top view at the lens centres
    depths = []
    for c in (cL, cR):
        Xc = (c[0] - cx) * s + tgt[0]
        r = int(np.argmin(np.where(np.isfinite(Zfront_row), np.abs(Xrow - Xc), np.inf)))
        for rr_ in range(r - 2, r + 3):
            if np.isfinite(Zfront_row[rr_]) and np.isfinite(Zfar_row[rr_]):
                depths.append(Zfront_row[rr_] - Zfar_row[rr_])
    depth = float(np.median(depths)) if depths else 4.0
    info.update({"top_mm_per_px": st, "wrap_coef": coef.tolist(), "front_depth_mm": depth, "halfwidth_mm": halfw})
    # arms in the top view: rows outside |X| < halfw-10 region? -> per column beyond the front band
    arms_top = {}
    for side, key in ((1, "L"), (-1, "R")):
        Xh = side * halfw
        z_back = wrap(Xh) - depth
        u_start = int(round((tgt[2] - z_back) / st + ctx)) + 3
        pts = []
        for u in range(u_start, Ot.shape[1]):
            colr = np.nonzero(Ot[:, u])[0]
            if len(colr) == 0:
                continue
            Xc = (colr - cty) * st + tgt[0]
            m = Xc * side > halfw * 0.5
            if not m.any():
                continue
            rr = colr[m]
            # contiguous run nearest the previous arm position
            z = tgt[2] - (u - ctx) * st
            pts.append((z, float(((rr.min() + rr.max()) / 2 - cty) * st + tgt[0]), float((rr.max() - rr.min() + 1) * st)))
        arms_top[key] = np.array(pts)
    # ---- side photo (left side): arm height profile y(z)
    phs, pls = cio.photo(fid, "side_L", condition)
    Os, _ = object_mask(phs, pls)
    csx, csy = cams["side_L"]["K"][0, 2], cams["side_L"]["K"][1, 2]
    side_prof = []
    aL = arms_top["L"]
    cols_with = np.nonzero(Os.any(0))[0]
    prev_v = None
    # track the near (left) arm from its tip (rightmost column) toward the front: at the tip
    # take the lowest run (the near arm appears lower where the two arms separate), then always
    # the run closest to the previous one
    for u in cols_with[::-1]:
        colr = np.nonzero(Os[:, u])[0]
        Zs_guess = (cams["side_L"]["pos"][0] * 1000.0) - halfw
        z = tgt[2] - (u - csx) * Zs_guess / f_px
        if len(aL):
            j = np.argmin(np.abs(aL[:, 0] - z))
            Xa = aL[j, 1]
            Zs_ = (cams["side_L"]["pos"][0] * 1000.0) - Xa
            z = tgt[2] - (u - csx) * Zs_ / f_px
        else:
            Zs_ = Zs_guess
        if z > wrap(halfw) - depth - 1.0:
            break          # reached the back of the front (hinge region): stop tracking the arm
        runs = np.split(colr, np.nonzero(np.diff(colr) > 1)[0] + 1)
        if prev_v is None:
            rr = runs[-1]
        else:
            rr = min(runs, key=lambda r: abs((r.min() + r.max()) / 2 - prev_v))
            if abs((rr.min() + rr.max()) / 2 - prev_v) > 25:
                continue   # no arm run in this column (gap or noise): skip the column
        hgt = (rr.max() - rr.min() + 1) * Zs_ / f_px
        if len(side_prof) > 20 and hgt > max(3 * np.median([q[2] for q in side_prof]), 10.0):
            break          # the run has merged with the front (seen from the side): stop
        prev_v = (rr.min() + rr.max()) / 2
        y = tgt[1] - (prev_v - csy) * Zs_ / f_px
        side_prof.append((z, y, hgt))
    side_prof = np.array(side_prof)
    info["debug_side_prof"] = {"n": len(side_prof), "first": side_prof[:3].tolist(), "last": side_prof[-3:].tolist()}
    info["debug_arms_top"] = {k: {"n": len(v), "first": v[:2].tolist(), "last": v[-2:].tolist()} for k, v in arms_top.items()}
    # ---- arm paths (world mm), from the top and side photos
    arm_paths = {}
    arm_info = {}
    for side, key in ((1, "L"), (-1, "R")):
        at = arms_top[key]
        if len(at) < 10 or len(side_prof) < 10:
            arm_info[key] = "not found"
            continue
        zs = np.arange(at[:, 0].max(), at[:, 0].min(), -1.0)
        order = np.argsort(at[:, 0])
        X = np.interp(zs, at[order, 0], at[order, 1])
        Wd = np.interp(zs, at[order, 0], at[order, 2])
        o2 = np.argsort(side_prof[:, 0])
        Y = np.interp(zs, side_prof[o2, 0], side_prof[o2, 1])
        Hh = np.interp(zs, side_prof[o2, 0], side_prof[o2, 2])
        # the top view was read at the front-top's distance; the arm is lower (farther): rescale
        fac = (cam_h - Y) / (cam_h - YtopF.max())
        X = tgt[0] + (X - tgt[0]) * fac
        zs = tgt[2] + (zs - tgt[2]) * fac
        Wd = Wd * fac
        X = ndimage.gaussian_filter1d(ndimage.median_filter(X, 5), P["ARM_SMOOTH"])
        Y = ndimage.gaussian_filter1d(ndimage.median_filter(Y, 5), P["ARM_SMOOTH"])
        Wd = np.clip(ndimage.median_filter(Wd, 9), 0.8, 8)
        Hh = np.clip(ndimage.median_filter(Hh, 9), 0.8, 8)
        path = np.c_[X, Y, zs]
        z0 = wrap(X[0]) - depth + 1.0           # start 1 mm inside the back of the front
        path = np.vstack([[X[0], Y[0], z0], path])
        Wd = np.r_[Wd[0], Wd]
        Hh = np.r_[Hh[0], Hh]
        arm_paths[key] = (path, Wd, Hh)
        L = float(np.sum(np.linalg.norm(np.diff(path, axis=0), axis=1)))
        arm_info[key] = {"path_length_mm": L, "printed_temple_mm": TL_p, "width_mm": float(np.median(Wd)), "height_mm": float(np.median(Hh))}
    info["arms"] = arm_info
    # ---- remove the arms seen in the front photo: project M1's own arm paths into the front
    # camera; drop projected-arm pixels that are farther from a lens opening than the rim width
    # (full-rim) or farther than 3 mm from the hinge point (rimless)
    arm_img = np.zeros_like(frame_mask)
    Kf, Rf, tf = cams["front"]["K"], cams["front"]["R"], cams["front"]["t"]
    hinge_px = []
    for key, (path, Wd, Hh) in arm_paths.items():
        Pm = path / 1000.0
        uvw = (Pm @ Rf.T + tf) @ Kf.T
        uv = uvw[:, :2] / uvw[:, 2:3]
        rad = np.maximum(Wd, Hh) / 2 / (uvw[:, 2] * 1000.0) * f_px + 2
        hinge_px.append(uv[0])
        for (u, v), r_ in zip(uv[3:], rad[3:]):
            cv2.circle(arm_img, (int(round(u)), int(round(v))), int(math.ceil(r_)), 1, -1)
    removed = 0
    if arm_paths:
        if prod["frame"] != "rimless":
            dist = cv2.distanceTransform((lens_all == 0).astype(np.uint8), cv2.DIST_L2, 5)
            outer = (frame_mask > 0) & (cv2.dilate((frame_mask == 0).astype(np.uint8) & (lens_all == 0).astype(np.uint8), np.ones((3, 3), np.uint8)) > 0)
            w_rim = float(np.median(dist[outer])) if outer.any() else 10.0
            kill = (arm_img > 0) & (dist > w_rim + 2) & (frame_mask > 0)
            info["rim_width_px_estimate"] = w_rim
        else:
            yy, xx = np.mgrid[0:frame_mask.shape[0], 0:frame_mask.shape[1]]
            near = np.zeros_like(frame_mask, bool)
            for hu, hv in hinge_px:
                near |= (xx - hu) ** 2 + (yy - hv) ** 2 < (3.0 / s) ** 2
            kill = (arm_img > 0) & ~near & (frame_mask > 0)
        removed = int(kill.sum())
        frame_mask = frame_mask.copy()
        frame_mask[kill] = 0
        # drop specks left behind
        n_, lab_, st_, _ = cv2.connectedComponentsWithStats(frame_mask, connectivity=8)
        keep_ = np.zeros(n_, bool)
        keep_[1:] = st_[1:, cv2.CC_STAT_AREA] >= 200
        frame_mask = keep_[lab_].astype(np.uint8)
    info["front_pixels_removed_as_arm"] = removed
    # ---- build meshes
    step = P["GRID"]
    parts = []
    mat = estimate_materials(ph, pl, frame_mask, lr, prod)
    info["materials"] = mat["info"]
    mats = mat["gltf"]
    exts = set()
    for m in mats:
        exts |= set(m.get("extensions", {}).keys())
    fm, lo = to_metric(frame_mask, 0, 0, s, cx, cy, tgt[1], step)
    V, T = extrude_mask(fm, lo, step, depth, P["SMOOTH"])
    V[:, 2] = V[:, 2] + wrap(V[:, 0])
    parts.append({"name": "frame_front", "positions": V / 1000.0, "triangles": T, "material": 0})
    zmid = -depth / 2
    for key in ("L", "R"):
        lm, llo = to_metric(lr[key], 0, 0, s, cx, cy, tgt[1], step)
        Vl, Tl = extrude_mask(lm, llo, step, P["LENS_T"], P["SMOOTH"])
        Vl[:, 2] = Vl[:, 2] + zmid + P["LENS_T"] / 2 + wrap(Vl[:, 0])
        parts.append({"name": f"lens_{key}", "positions": Vl / 1000.0, "triangles": Tl, "material": 1})
    for key, (path, Wd, Hh) in arm_paths.items():
        Va, Ta = mk.tube(path, Wd / 2, Hh / 2, segments=12, up=[0, 1, 0])
        parts.append({"name": f"arm_{key}", "positions": Va / 1000.0, "triangles": Ta, "material": 0})
        # hinge block where the arm meets the front (assumed shape)
        hb = [float(np.median(Wd)) + 1.5, float(np.median(Hh)) + 1.0, 6.0]
        Vh, Th = mk.box([path[1, 0], path[1, 1], wrap(path[1, 0]) - depth - 2.0], hb)
        parts.append({"name": f"hinge_{key}", "positions": Vh / 1000.0, "triangles": Th, "material": 0})
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, f"{fid}.glb")
    size = write_glb(path, parts, mats, exts, asset_note="r21 M1 parametric")
    info["glb_bytes"] = size
    info["triangles"] = int(sum(len(p["triangles"]) for p in parts))
    info["seconds"] = time.time() - t0
    # debug picture: front masks
    dbg = np.dstack([frame_mask * 255, lens_all * 255, O * 120]).astype(np.uint8)
    cv2.imwrite(os.path.join(out_dir, f"{fid}_m1_front_masks.png"), dbg)
    cv2.imwrite(os.path.join(out_dir, f"{fid}_m1_top_side_masks.png"), np.vstack([Ot * 255, Os * 255]).astype(np.uint8))
    with open(os.path.join(out_dir, f"{fid}_m1.json"), "w", encoding="utf-8") as f:
        json.dump(info, f, indent=1, default=float)
    print(f"{fid} {condition}: {path} {size:,} bytes, {info['triangles']} triangles, {info['seconds']:.1f} s; "
          f"scale {s:.4f} mm/px, depth {depth:.2f} mm, arms {[(k, v if isinstance(v, str) else round(v['path_length_mm'], 1)) for k, v in arm_info.items()]}")
    return info


def estimate_materials(ph, pl, frame_mask, lr, prod):
    """Frame colour: median colour of frame pixels (front photo), turned to linear. Metal or
    plastic and the shine: from the product-page frame type (not estimated). Lens tint: median of
    photo / plate inside the lens openings, in linear light, divided by 0.92 (two surfaces' reflection
    loss, assumed), used as the attenuation colour over the lens thickness."""
    fr = ph[frame_mask > 0]
    med = np.median(fr, axis=0)[::-1]          # BGR -> RGB
    base = srgb_to_lin(med)
    info = {"frame_median_srgb": med.tolist()}
    if prod["frame"] in ("metal", "rimless"):
        # metal: the photo shows reflections; brighten the base colour to a typical metal albedo
        b = np.clip(base / max(base.max(), 1e-3) * 0.9, 0.05, 1)
        frame_mat = {"name": "m1_metal", "pbrMetallicRoughness": {"baseColorFactor": b.tolist() + [1], "metallicFactor": 1.0, "roughnessFactor": 0.25}}
    else:
        frame_mat = {"name": "m1_acetate", "pbrMetallicRoughness": {"baseColorFactor": np.clip(base, 0, 1).tolist() + [1], "metallicFactor": 0.0, "roughnessFactor": 0.25},
                     "extensions": {"KHR_materials_clearcoat": {"clearcoatFactor": 1.0, "clearcoatRoughnessFactor": 0.05}}}
    lens_ratio = []
    for k in ("L", "R"):
        m = cv2.erode(lr[k], np.ones((9, 9), np.uint8)) > 0
        if m.sum() > 100:
            r = srgb_to_lin(ph[m][:, ::-1]) / np.maximum(srgb_to_lin(pl[m][:, ::-1]), 1e-4)
            lens_ratio.append(np.median(r, axis=0))
    T = np.clip(np.mean(lens_ratio, axis=0) / 0.92, 0.02, 1.0) if lens_ratio else np.ones(3)
    info["lens_transmission_rgb"] = T.tolist()
    lens_ext = {"KHR_materials_transmission": {"transmissionFactor": 1.0}, "KHR_materials_ior": {"ior": 1.5},
                "KHR_materials_volume": {"thicknessFactor": P["LENS_T"] / 1000.0}}
    if T.min() < 0.95:
        lens_ext["KHR_materials_volume"]["attenuationColor"] = T.tolist()
        lens_ext["KHR_materials_volume"]["attenuationDistance"] = P["LENS_T"] / 1000.0
    lens_mat = {"name": "m1_lens", "pbrMetallicRoughness": {"baseColorFactor": [1, 1, 1, 1], "metallicFactor": 0.0, "roughnessFactor": 0.03},
                "extensions": lens_ext}
    info["frame_material"] = frame_mat
    info["lens_material"] = lens_mat
    return {"gltf": [frame_mat, lens_mat], "info": info}


if __name__ == "__main__":
    run(sys.argv[1], sys.argv[2], sys.argv[3])
