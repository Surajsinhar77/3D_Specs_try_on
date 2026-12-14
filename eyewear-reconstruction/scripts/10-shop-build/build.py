"""Item 10: build a 3D frame (GLB) from shop product photos (front + side) and ONE listed number.

Usage: python build.py FRAME_ID VARIANT OUT_DIR       (VARIANT = F: total front width; C: A + DBL)
Writes OUT_DIR/FRAME_ID_VARIANT.glb and OUT_DIR/FRAME_ID_VARIANT_build.json.
Reads photos and the one scale number only through shopio.photos / shopio.scale_input (protocol P.2).
Camera: near-orthographic, one scale per photo (protocol P.5). Section P of
research/10-shop-build.md fixes every rule used here.
"""
import json
import math
import os
import struct
import sys
import time

import cv2
import numpy as np
from scipy import ndimage
from skimage.measure import marching_cubes

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import shopio  # noqa: E402

sys.path.insert(0, shopio.FRAME3D)
import meshkit as mk  # noqa: E402  (r21, reused unchanged)
from glb_io import write_glb  # noqa: E402  (r21, reused unchanged)

P = {
    "T_MIN": 40.0,          # lowest darkness threshold (0..255)
    "SMALL_HOLE_FRAC": 0.05,  # light holes smaller than this share of the biggest hole are filled
    "OPEN_MIN_FRAC": 0.03,  # an opening is at least this share of the front's box area
    "CLOSE_MM": 4.0,        # mm, closing radius of each opening (fills temple pieces seen through it)
    "DEPTH": 5.0,           # mm, front depth (INFERRED, JUDGEMENT)
    "LENS_T": 2.0,          # mm, lens thickness (INFERRED)
    "GRID": 0.6,            # mm, voxel size for the front and lens meshes
    "SMOOTH": 0.6,          # voxels, smoothing before marching cubes
    "H0": 6.0,              # mm, front surface to hinge axis (INFERRED, JUDGEMENT)
    "BAND": 0.06,           # share of the side mask's width taken as the near-rim band
    "END_BAND": 0.08,       # share used to decide which end of the side photo is the front
    "TEMPLE_W": 3.0,        # mm, temple width across (INFERRED)
    "MIN_TRACE": 30,        # columns
}
P.update(json.loads(os.environ.get("SHOP_PARAMS", "{}")))   # tuning runs only (logged in the json)


# ------------------------------------------------------------------ segmentation
def otsu(values):
    v = np.clip(values, 0, 255).astype(np.uint8).reshape(-1, 1)
    t, _ = cv2.threshold(v, 0, 255, cv2.THRESH_BINARY + cv2.THRESH_OTSU)
    return float(t)


def dark_mask(img):
    b = np.concatenate([img[0], img[-1], img[:, 0], img[:, -1]]).astype(float)
    bg = float(np.median(b.max(axis=1)))
    d = bg - img.min(axis=2).astype(float)
    t = max(otsu(d), P["T_MIN"])
    m = (d > t).astype(np.uint8)
    m = cv2.morphologyEx(m, cv2.MORPH_CLOSE, np.ones((3, 3), np.uint8))
    n, lab, st, _ = cv2.connectedComponentsWithStats(m, connectivity=8)
    if n <= 1:
        return m, {"bg": bg, "thr": t}
    big = st[1:, cv2.CC_STAT_AREA].max()
    keep = np.zeros(n, bool)
    keep[1:] = st[1:, cv2.CC_STAT_AREA] >= 0.01 * big
    return keep[lab].astype(np.uint8), {"bg": bg, "thr": t}


def enclosed_holes(m):
    inv = (m == 0).astype(np.uint8)
    n, lab, st, cen = cv2.connectedComponentsWithStats(inv, connectivity=4)
    h, w = m.shape
    out = []
    for k in range(1, n):
        x, y, ww, hh, a = st[k]
        if x == 0 or y == 0 or x + ww >= w or y + hh >= h:
            continue
        out.append({"k": int(k), "area": int(a), "cx": float(cen[k][0]), "box": (int(x), int(y), int(x + ww), int(y + hh))})
    return out, lab


def fill_small_holes(m, holes, lab, keep_ks):
    biggest = max([h["area"] for h in holes], default=0)
    out = m.copy()
    for h in holes:
        if h["k"] in keep_ks:
            continue
        if h["area"] < P["SMALL_HOLE_FRAC"] * biggest:
            out[lab == h["k"]] = 1
    return out


def disk(r):
    r = max(1, int(round(r)))
    return cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (2 * r + 1, 2 * r + 1))


# ------------------------------------------------------------------ mesh helpers
def extrude(mask, s, u0, v0, z0, z1, step):
    """mask on photo pixels -> closed surface. Pixel (u, v) -> X = (u-u0)*s, Y = (v0-v)*s (mm);
    the slab spans z1 (front) .. z0 (back). Marching cubes on a 'step' mm grid (r21 M1's method)."""
    ys, xs = np.nonzero(mask)
    X = (xs - u0) * s
    Y = (v0 - ys) * s
    lo = np.array([X.min() - 1, Y.min() - 1])
    hi = np.array([X.max() + 1, Y.max() + 1])
    W = int((hi[0] - lo[0]) / step) + 1
    H = int((hi[1] - lo[1]) / step) + 1
    gx = lo[0] + (np.arange(W) + 0.5) * step
    gy = lo[1] + (np.arange(H) + 0.5) * step
    mapx, mapy = np.meshgrid((gx / s + u0).astype(np.float32), (v0 - gy / s).astype(np.float32))
    g = cv2.remap(mask.astype(np.float32), mapx, mapy, cv2.INTER_LINEAR)       # rows = y up
    depth = z1 - z0
    nz = max(2, int(math.ceil(depth / step)))
    pad = 3
    vol = np.zeros((W + 2 * pad, H + 2 * pad, nz + 2 * pad), np.float32)
    vol[pad:pad + W, pad:pad + H, pad:pad + nz] = g.T[:, :, None]
    if P["SMOOTH"] > 0:
        vol = ndimage.gaussian_filter(vol, P["SMOOTH"])
    verts, faces, _, _ = marching_cubes(vol, 0.5, spacing=(step, step, step))
    x = verts[:, 0] - pad * step + lo[0] - 0.5 * step
    y = verts[:, 1] - pad * step + lo[1] - 0.5 * step
    zz = (verts[:, 2] - pad * step) * (depth / (nz * step))
    V = np.c_[x, y, z1 - zz]
    return V, mk.fix_orientation(V, faces[:, ::-1].astype(np.int64), consistent=False)


# ------------------------------------------------------------------ front photo
def front_analysis(img, scale_in, variant):
    info = {}
    m, seg = dark_mask(img)
    info["seg_front"] = seg
    h, w = m.shape
    xs = np.nonzero(m.any(0))[0]
    ys_ = np.nonzero(m.any(1))[0]
    info["front_px_box"] = [int(xs.min()), int(ys_.min()), int(xs.max()), int(ys_.max())]
    info["front_touches_side_edge"] = bool(xs.min() <= 3 or xs.max() >= w - 4)
    info["front_touches_top_bottom"] = bool(ys_.min() <= 3 or ys_.max() >= h - 4)
    W_px = float(xs.max() - xs.min() + 1)
    xmid = (xs.min() + xs.max()) / 2
    holes, lab = enclosed_holes(m)
    boxarea = W_px * (ys_.max() - ys_.min() + 1)
    sel = {}
    for side, key in ((1, "L"), (-1, "R")):          # L = wearer's left = image right
        c = [hh for hh in holes if (hh["cx"] - xmid) * side > 0 and hh["area"] >= P["OPEN_MIN_FRAC"] * boxarea]
        if c:
            sel[key] = max(c, key=lambda t: t["area"])
    if "L" not in sel or "R" not in sel:
        raise RuntimeError(f"lens openings not found in the front photo (found {list(sel)})")
    mf = fill_small_holes(m, holes, lab, {sel["L"]["k"], sel["R"]["k"]})
    # first boxes (raw holes) give the centre distance for variant C
    def bc(b):
        return ((b[0] + b[2]) / 2.0, (b[1] + b[3]) / 2.0)
    if variant == "F":
        if info["front_touches_side_edge"]:
            raise RuntimeError("front cut by the photo's side edge: total width not measurable (variant F)")
        s = scale_in["W"] / W_px
    opens = {}
    for key in ("L", "R"):
        o = (lab == sel[key]["k"]).astype(np.uint8)
        opens[key] = o
    if variant == "C":
        # centre distance from the closed openings needs a scale for the closing radius: use the raw
        # holes' centres for a first scale, then close, then the final centres
        c_raw = abs(bc(sel["L"]["box"])[0] - bc(sel["R"]["box"])[0])
        s = scale_in["A_plus_DBL"] / c_raw
    r_px = P["CLOSE_MM"] / s
    ker = disk(r_px)
    boxes = {}
    for key in ("L", "R"):
        pad = ker.shape[0] // 2 + 2          # pad with background so the closing cannot stick to the photo edge
        o = cv2.copyMakeBorder(opens[key], pad, pad, pad, pad, cv2.BORDER_CONSTANT, value=0)
        o = cv2.morphologyEx(o, cv2.MORPH_CLOSE, ker)[pad:-pad, pad:-pad]
        o = ndimage.binary_fill_holes(o).astype(np.uint8)
        opens[key] = o
        yy, xx = np.nonzero(o)
        boxes[key] = (int(xx.min()), int(yy.min()), int(xx.max() + 1), int(yy.max() + 1))
    cL, cR = bc(boxes["L"]), bc(boxes["R"])
    c_px = math.hypot(cL[0] - cR[0], cL[1] - cR[1])
    if variant == "C":
        s = scale_in["A_plus_DBL"] / c_px
    info["W_px"], info["c_px"], info["mm_per_px_front"] = W_px, c_px, s
    ring = (mf > 0) & (opens["L"] == 0) & (opens["R"] == 0)
    ring = ring.astype(np.uint8)
    u0 = (cL[0] + cR[0]) / 2.0
    # split columns: between the R opening's right edge and the L opening's left edge = bridge
    xb0, xb1 = boxes["R"][2], boxes["L"][0]
    cols = np.arange(w)
    bridge_cols = (cols >= xb0) & (cols < xb1)
    # nose-rest point: lowest ring pixel in the 3 columns around the bridge centre
    cc = int(round(u0))
    rows = np.nonzero(ring[:, max(cc - 1, 0):cc + 2].any(1))[0]
    v_nose = float(rows.max() + 1) if len(rows) else float((boxes["L"][1] + boxes["L"][3]) / 2)
    info.update({"u0": u0, "v_nose": v_nose, "boxes_px": boxes, "bridge_cols": [int(xb0), int(xb1)]})
    ddf = info["seg_front"]["bg"] - img.min(axis=2).astype(float)
    coref = (ddf >= 0.7 * float(np.median(ddf[m > 0]))) & (mf > 0)
    yy = np.nonzero(coref.any(1))[0]
    info["H_front_px"] = float(yy.max() - yy.min() + 1)
    info["H_front_mm"] = info["H_front_px"] * s
    info["v_top_front"] = float(yy.min())
    return info, ring, opens, bridge_cols, mf


# ------------------------------------------------------------------ side photo
def runs_of(col):
    idx = np.nonzero(col)[0]
    if len(idx) == 0:
        return []
    return np.split(idx, np.nonzero(np.diff(idx) > 1)[0] + 1)


def side_analysis(img, H_front_mm):
    info = {}
    m, seg = dark_mask(img)
    info["seg_side"] = seg
    h, w = m.shape
    xs = np.nonzero(m.any(0))[0]
    x0, x1 = int(xs.min()), int(xs.max())
    Wpx = x1 - x0 + 1
    eb = max(3, int(P["END_BAND"] * Wpx))

    def vext(a, b):
        r = np.nonzero(m[:, a:b].any(1))[0]
        return (r.max() - r.min() + 1) if len(r) else 0
    left_h, right_h = vext(x0, x0 + eb), vext(x1 - eb + 1, x1 + 1)
    front_at_left = left_h >= right_h
    info["front_end"] = "left" if front_at_left else "right"
    u_front = x0 if front_at_left else x1
    u_tip = x1 if front_at_left else x0
    info["front_cut_side_edge"] = bool((front_at_left and x0 <= 3) or ((not front_at_left) and x1 >= w - 4))
    bw = max(3, int(P["BAND"] * Wpx))
    a, b = (x0, x0 + bw) if front_at_left else (x1 - bw + 1, x1 + 1)
    # tuning try 6 (dark-core idea, 2nd try, clock about 23:07): the band height counts only CORE frame
    # pixels (soft shadow under the near rim inflated it on tuning frame Spencer); the front photo's
    # height H uses the same rule
    dd0 = seg["bg"] - img.min(axis=2).astype(float)
    core0 = (dd0 >= 0.7 * float(np.median(dd0[m > 0]))) & (m > 0)
    r = np.nonzero(core0[:, a:b].any(1))[0]
    info["front_cut_top_bottom"] = bool(r.min() <= 3 or r.max() >= h - 4)
    H_side_px = float(r.max() - r.min() + 1)
    s_side = H_front_mm / H_side_px
    info.update({"H_side_px": H_side_px, "mm_per_px_side": s_side, "v_top_side": float(r.min()), "u_front": u_front, "u_tip": u_tip})
    # trace the near temple. Tuning try 3 (clock about 23:02): the start is the LOWEST frame pixel in the tip-side
    # 15% of the mask (the near temple's tip, lower than the far one's), not the extreme column (which
    # can be the far temple's tip, SEEN on tuning frame Romy); first traced backward to the tip end.
    step = 1 if not front_at_left else -1           # direction of travel in u (toward the front)
    stop_u = (x0 + bw) if front_at_left else (x1 - bw)
    jump = max(10.0, 2.0 / s_side)
    tb = max(3, int(0.15 * Wpx))
    ta, tb_ = (x1 - tb + 1, x1 + 1) if front_at_left else (x0, x0 + tb)
    # tuning try 4 (third try of the temple-start idea, clock about 23:04): only pixels of the
    # largest connected component (the frame itself) can be the start; on tuning frame Spencer the
    # lowest pixel was a separate shadow streak under the tip
    n_c, lab_c, st_c, _ = cv2.connectedComponentsWithStats(m, connectivity=8)
    big_c = 1 + int(np.argmax(st_c[1:, cv2.CC_STAT_AREA]))
    # tuning try 5 (new idea "dark core", clock about 23:07): the start must also be a CORE frame pixel
    # (darkness at least 0.7 x the median darkness of the mask); soft shadows touching the tip are lighter
    dd = seg["bg"] - img.min(axis=2).astype(float)
    core = dd >= 0.7 * float(np.median(dd[m > 0]))
    sub = (lab_c[:, ta:tb_] == big_c) & core[:, ta:tb_]
    vv, uu = np.nonzero(sub)
    k = int(np.argmax(vv))
    u_start, v_start = int(uu[k] + ta), float(vv[k])
    # backward: from the start toward the tip end, following the run nearest the previous centre
    back = []
    prev = v_start
    u = u_start - step
    while 0 <= u < w:
        rs = runs_of(m[:, u])
        if not rs:
            break
        rr = min(rs, key=lambda q: abs((q.min() + q.max()) / 2 - prev))
        c = (rr.min() + rr.max()) / 2.0
        if abs(c - prev) > jump:
            break
        back.append((u, c))
        prev = c
        u -= step
    info["tip_start_px"] = [u_start, v_start]
    info["trace_back_columns"] = len(back)
    pts = list(back[::-1])          # tip end first, then toward the start column
    hs = []
    prev = None
    gaps = 0
    u = u_start
    stop_reason = "reached the front band"
    while (u > stop_u if front_at_left else u < stop_u):
        rs = runs_of(m[:, u])
        if rs:
            if prev is None:
                rr = min(rs, key=lambda q: abs((q.min() + q.max()) / 2 - v_start))   # run holding the start
            else:
                rr = min(rs, key=lambda q: abs((q.min() + q.max()) / 2 - prev))
            c = (rr.min() + rr.max()) / 2.0
            hh = rr.max() - rr.min() + 1
            if prev is not None and abs(c - prev) > jump:
                gaps += 1
            elif len(hs) > P["MIN_TRACE"] and hh > 2.5 * np.median(hs):
                stop_reason = "run merged (front or other temple)"
                break
            else:
                pts.append((u, c))
                hs.append(hh)
                prev = c
                gaps = 0
        else:
            gaps += 1
        if gaps > 20:
            stop_reason = "lost the temple (gap)"
            break
        u += step
    info["trace_columns"], info["trace_stop"] = len(pts), stop_reason
    if len(pts) < P["MIN_TRACE"]:
        info["temple_status"] = "not measured (trace too short)"
        return info, None
    pts = np.array(pts, float)
    vs = ndimage.gaussian_filter1d(ndimage.median_filter(pts[:, 1], 5), 3.0)
    pts[:, 1] = vs
    # tip-end extension (same try 5): from the traced tip-end point, march along the local direction of
    # the last 15 traced columns while still on frame pixels (the rounded end is not one column run)
    kk = min(15, len(pts) - 1)
    dvec = pts[0] - pts[kk]
    dvec = dvec / max(np.linalg.norm(dvec), 1e-6)
    ext = 0.0
    q = pts[0].copy()
    while True:
        q2 = q + dvec
        ui, vi = int(round(q2[0])), int(round(q2[1]))
        if not (0 <= ui < w and 0 <= vi < h) or m[vi, ui] == 0 or ext > 4.0 / s_side * 5:
            break
        q, ext = q2, ext + 1.0
    if ext > 0:
        pts = np.vstack([q[None, :], pts])
    info["tip_extension_px"] = ext
    seg_len = np.linalg.norm(np.diff(pts, axis=0), axis=1).sum()
    straight = abs(pts[-1, 0] - u_front)
    info["trace_px"], info["straight_px"] = float(seg_len), float(straight)
    info["temple_height_mm"] = float(np.median(hs) * s_side)
    info["temple_from_front_surface_mm"] = float((seg_len + straight) * s_side)
    info["temple_iso_mm"] = info["temple_from_front_surface_mm"] - P["H0"]
    if info["front_cut_side_edge"] or info["front_cut_top_bottom"]:
        info["temple_status"] = "not measured (front cut by the photo edge; value is a lower bound)"
    else:
        info["temple_status"] = "measured"
    # 3D path in (z, y) mm: z from the front surface (0) backward (negative); y relative to the front top
    zz = -np.abs(pts[:, 0] - u_front) * s_side
    yv = -(pts[:, 1] - info["v_top_side"]) * s_side          # 0 at the front's top, negative below
    info["_path_zy_from_tip"] = np.c_[zz, yv]
    return info, pts


# ------------------------------------------------------------------ GLB extras
def add_extras(path, node_extras, anchors, asset_extras):
    data = open(path, "rb").read()
    jl = struct.unpack_from("<I", data, 12)[0]
    gj = json.loads(data[20:20 + jl].decode("utf-8"))
    binchunk = data[20 + jl:]
    for n in gj["nodes"]:
        if n["name"] in node_extras:
            n["extras"] = node_extras[n["name"]]
    for name, (pos, ex) in anchors.items():
        gj["nodes"].append({"name": name, "translation": [float(v) / 1000.0 for v in pos], "extras": ex})
        gj["scenes"][0]["nodes"].append(len(gj["nodes"]) - 1)
    gj["asset"]["extras"] = asset_extras
    js = json.dumps(gj, separators=(",", ":")).encode("utf-8")
    js += b" " * ((-len(js)) % 4)
    total = 12 + 8 + len(js) + len(binchunk)
    with open(path, "wb") as f:
        f.write(struct.pack("<4sII", b"glTF", 2, total))
        f.write(struct.pack("<II", len(js), 0x4E4F534A))
        f.write(js)
        f.write(binchunk)
    return total


def srgb_to_lin(c):
    c = np.asarray(c, float) / 255.0
    return np.where(c <= 0.04045, c / 12.92, ((c + 0.055) / 1.055) ** 2.4)


# ------------------------------------------------------------------ main
def run(fid, variant, out_dir):
    t0 = time.time()
    ph = shopio.photos(fid)
    sc = shopio.scale_input(fid, variant)
    info = {"id": fid, "variant": variant, "scale_input": sc, "params": dict(P), "shop": ph["_shop"],
            "photos_used": {"front": ph["_file_front"], "side": ph["_file_side"]},
            "photos_not_used": {"three-quarter": ph.get("_file_three-quarter")}}
    fi, ring, opens, bridge_cols, mf = front_analysis(ph["front"], sc, variant)
    info["front"] = {k: v for k, v in fi.items()}
    s, u0, v0 = fi["mm_per_px_front"], fi["u0"], fi["v_nose"]
    D = P["DEPTH"]
    zf, zb = D / 2.0, -D / 2.0
    step = P["GRID"]
    parts, node_extras = [], {}
    single = "single front photo outline, near-orthographic, scaled by listed " + ("total width" if variant == "F" else "A + DBL")
    h, w = ring.shape
    cols = np.arange(w)[None, :]
    regions = {"rim_R": ring * (cols < fi["bridge_cols"][0]), "bridge": ring * ((cols >= fi["bridge_cols"][0]) & (cols < fi["bridge_cols"][1])),
               "rim_L": ring * (cols >= fi["bridge_cols"][1])}
    for name, msk in regions.items():
        if msk.sum() < 20:
            continue
        V, T = extrude(msk, s, u0, v0, zb, zf, step)
        parts.append({"name": name, "positions": V / 1000.0, "triangles": T, "material": 0})
        node_extras[name] = {"label": "INFERRED", "rule": single + "; depth INFERRED %.1f mm; wrap INFERRED flat" % D,
                             "note": "item 4: MEASURED needs 2 views with rays >= 10 deg; only one view here"}
    for key in ("L", "R"):
        lt = P["LENS_T"]
        V, T = extrude(opens[key], s, u0, v0, -lt / 2, lt / 2, step)
        parts.append({"name": f"lens_{key}", "positions": V / 1000.0, "triangles": T, "material": 1})
        node_extras[f"lens_{key}"] = {"label": "INFERRED", "rule": "lens = visible opening, %.1f mm thick, plano" % lt}
    halfw = fi["W_px"] * s / 2.0
    # front outer box in model coordinates
    yy = np.nonzero(mf.any(1))[0]
    Y_top = (v0 - yy.min()) * s
    info["front"]["Y_top_mm"] = Y_top
    # side photo -> temples
    si, pts = side_analysis(ph["side"], fi["H_front_mm"])
    if fi["front_touches_top_bottom"] and si.get("temple_status") == "measured":
        # tuning try 7 (clock about 23:07): the front photo is cut at the top or bottom, so its height H
        # (the scale carried to the side photo) is not known; seen on tuning Zenni frames
        si["temple_status"] = "not measured (front photo cut at top or bottom: height H for the side scale unknown)"
    path_zy = si.pop("_path_zy_from_tip", None)
    info["side"] = si
    temple_len_model = None
    anchors = {}
    xT = halfw - P["TEMPLE_W"] / 2.0
    if path_zy is not None:
        zy = path_zy[::-1]                       # from the front toward the tip
        zy = np.c_[zy[:, 0] + zf, zy[:, 1] + Y_top]
        hinge = np.array([zf - P["H0"], zy[0, 1]])
        # keep only points behind the hinge
        zy = zy[zy[:, 0] < hinge[0] - 0.5]
        zy = zy[::max(1, len(zy) // 120)]
        path2 = np.vstack([hinge, zy])
        temple_len_model = float(np.linalg.norm(np.diff(path2, axis=0), axis=1).sum())
        ry = float(np.clip(si["temple_height_mm"] / 2.0, 1.0, 5.0))
        for side, key in ((1, "L"), (-1, "R")):
            path = np.c_[np.full(len(path2), side * xT), path2[:, 1], path2[:, 0]]
            V, T = mk.tube(path, P["TEMPLE_W"] / 2.0, ry, segments=12, up=[0, 1, 0])
            parts.append({"name": f"temple_{key}", "positions": V / 1000.0, "triangles": T, "material": 0})
            node_extras[f"temple_{key}"] = {"label": "INFERRED", "rule": "single side photo centre line (near temple, mirrored to both sides), near-orthographic, side scale carried by the frame height; temples parallel (opening angle INFERRED 0); width INFERRED %.1f mm" % P["TEMPLE_W"],
                                            "iso_length_mm": temple_len_model, "temple_status": si["temple_status"],
                                            "centreline_m": (path / 1000.0).round(6).tolist()}
            Vh, Th = mk.box([side * xT, hinge[1], hinge[0]], [P["TEMPLE_W"], 2 * ry + 1.0, 5.0])
            parts.append({"name": f"hinge_{key}", "positions": Vh / 1000.0, "triangles": Th, "material": 0})
            node_extras[f"hinge_{key}"] = {"label": "INFERRED", "rule": "block at the hinge axis, H0 = %.1f mm behind the front surface (JUDGEMENT)" % P["H0"]}
            anchors[f"anchor_hinge_{key}"] = ([side * xT, hinge[1], hinge[0]], {"label": "INFERRED", "rule": "hinge axis by H0"})
            # ear rest: first point where the temple has dropped 3 mm below the hinge height
            drop = np.nonzero(path2[:, 1] < hinge[1] - 3.0)[0]
            if len(drop):
                q = path2[drop[0]]
                anchors[f"anchor_ear_{key}"] = ([side * xT, q[1], q[0]], {"label": "INFERRED", "rule": "start of the temple drop (3 mm below the hinge height)"})
    # nose pads (D10: placed by rule, labelled INFERRED)
    bl = fi["boxes_px"]
    dbl_half = (bl["L"][0] - bl["R"][2]) * s / 2.0
    for side, key in ((1, "L"), (-1, "R")):
        c = [side * max(dbl_half - 1.5, 1.0), -7.0, zb - 1.5]
        Vp, Tp = mk.box(c, [2.0, 10.0, 3.0])
        parts.append({"name": f"pad_{key}", "positions": Vp / 1000.0, "triangles": Tp, "material": 0})
        node_extras[f"pad_{key}"] = {"label": "INFERRED", "rule": "D10 rule: pad block 2x10x3 mm at the bridge's lower inner corner, 1.5 mm inside the opening edge, behind the front"}
        anchors[f"anchor_nose_{key}"] = (c, {"label": "INFERRED", "rule": "pad centre"})
        b = bl[key]
        anchors[f"anchor_optical_centre_{key}"] = ([((b[0] + b[2]) / 2 - u0) * s, (v0 - (b[1] + b[3]) / 2) * s, 0.0],
                                                   {"label": "INFERRED", "rule": "visible opening box centre"})
    anchors["anchor_front_plane"] = ([0.0, 0.0, zf], {"label": "INFERRED", "rule": "front surface plane z = +depth/2, normal +Z"})
    # materials
    fr = ph["front"][ring > 0]
    med = np.median(fr, axis=0)[::-1]
    base = np.clip(srgb_to_lin(med), 0, 1).tolist() + [1.0]
    mats = [{"name": "frame_opaque_plastic_estimate", "pbrMetallicRoughness": {"baseColorFactor": base, "metallicFactor": 0.0, "roughnessFactor": 0.35}},
            {"name": "lens_clear_estimate", "pbrMetallicRoughness": {"baseColorFactor": [1, 1, 1, 1], "metallicFactor": 0.0, "roughnessFactor": 0.03},
             "extensions": {"KHR_materials_transmission": {"transmissionFactor": 1.0}, "KHR_materials_ior": {"ior": 1.5}}}]
    os.makedirs(out_dir, exist_ok=True)
    gpath = os.path.join(out_dir, f"{fid}_{variant}.glb")
    write_glb(gpath, parts, mats, {"KHR_materials_transmission", "KHR_materials_ior"}, asset_note="item 10 shop build")
    asset_extras = {"units": "metres", "axes": "+Y up, front +Z, temples -Z, +X wearer's left", "origin": "bridge nose-rest point (bridge centre, lowest frame point of the bridge, middle of the depth)",
                    "scale_source": "listed total front width" if variant == "F" else "listed A + DBL", "camera_model": "near-orthographic per photo (JUDGEMENT)",
                    "photos_used": info["photos_used"], "missing_views": ["top", "three-quarter not used", "inside/back not used"],
                    "frame_type": "full-rim opaque plastic (first scope)", "confidence": "LOW CONFIDENCE",
                    "confidence_rule": "every part INFERRED (single view per part); item 4: a gate-1 dimension INFERRED gives LOW CONFIDENCE at best",
                    "temple_status": si.get("temple_status"), "internal_rnd_only": True}
    size = add_extras(gpath, node_extras, anchors, asset_extras)
    info["temple_iso_model_mm"] = temple_len_model
    info["glb"] = gpath
    info["glb_bytes"] = size
    info["triangles"] = int(sum(len(p["triangles"]) for p in parts))
    info["parts"] = [p["name"] for p in parts]
    info["anchors"] = list(anchors)
    info["seconds"] = time.time() - t0
    with open(os.path.join(out_dir, f"{fid}_{variant}_build.json"), "w", encoding="utf-8") as f:
        json.dump(info, f, indent=1, default=lambda o: o.tolist() if hasattr(o, "tolist") else float(o))
    if pts is not None:
        np.save(os.path.join(out_dir, f"{fid}_{variant}_trace.npy"), pts)
    print(f"{fid} {variant}: {size:,} bytes, {info['triangles']} triangles, {info['seconds']:.1f} s, temple {temple_len_model}")
    return info


if __name__ == "__main__":
    run(sys.argv[1], sys.argv[2], sys.argv[3])
