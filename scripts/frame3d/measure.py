"""r21 measuring script: the SAME code measures the true model and each reconstruction.
Definitions are those of docs/research/r21-frame-to-3d.md section P.6 (fixed 17:30).

Usage:
  python measure.py dims  MODEL.glb [--labels gt|j4|recon]          -> prints JSON of dimensions
  python measure.py compare TRUE.glb TRUE_LABELS RECON.glb OUT.json  -> geometry, dimensions,
                                                                       components, mesh faults
Labels: 'gt' = node names are the part labels (rim_L ... arm_R, lens_L/R); 'j4' = Khronos
sunglasses node names mapped as in P.6; 'recon' = node names starting with 'lens' are lenses,
other names are kept as given (not used for judging).
"""
import json
import os
import sys
import time

import cv2
import numpy as np
from scipy.spatial import cKDTree

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from glb_io import read_glb  # noqa: E402
import meshkit as mk  # noqa: E402

FRONT_MM = 15.0
GRID_FRONT = 0.05
GRID_SIDE = 0.1
HOLE_MIN_MM2 = 200.0


def load(path, labels="recon"):
    g = read_glb(path)
    parts = []
    for p in g["parts"]:
        V = p["positions"] * 1000.0
        T = p["triangles"]
        name = p["node"] if p["node"] else p["mesh"]
        if labels == "j4":
            lab = {"EarhookLeft": "arm_L", "EarhookRight": "arm_R", "TempleLeft": "hinge_L", "TempleRight": "hinge_R",
                   "LensesExterior": "lens", "LensesInterior": "lens", "Nosepads": "pad", "Frames": "frame"}[name]
        else:
            lab = name
        parts.append({"label": lab, "V": V, "T": T, "is_lens": lab.startswith("lens"), "src": name})
    return parts


def tri_areas(V, T):
    v = V[T]
    return 0.5 * np.linalg.norm(np.cross(v[:, 1] - v[:, 0], v[:, 2] - v[:, 0]), axis=1)


def sample(parts, n, seed=0, which=None):
    rng = np.random.default_rng(seed)
    tris, owner = [], []
    for i, p in enumerate(parts):
        if which is not None and not which(p):
            continue
        tris.append(p["V"][p["T"]])
        owner.append(np.full(len(p["T"]), i))
    tris = np.concatenate(tris)
    owner = np.concatenate(owner)
    a = 0.5 * np.linalg.norm(np.cross(tris[:, 1] - tris[:, 0], tris[:, 2] - tris[:, 0]), axis=1)
    idx = rng.choice(len(tris), size=n, p=a / a.sum())
    r1, r2 = rng.random(n), rng.random(n)
    s = np.sqrt(r1)
    u, v, w = 1 - s, s * (1 - r2), s * r2
    t = tris[idx]
    pts = u[:, None] * t[:, 0] + v[:, None] * t[:, 1] + w[:, None] * t[:, 2]
    return pts, owner[idx], float(a.sum())


def raster_triangles(tris2d, origin, step, shape):
    img = np.zeros(shape, np.uint8)
    shift = 4
    pts = np.round((tris2d - origin) / step * (1 << shift)).astype(np.int32)
    for tri in pts:
        cv2.fillConvexPoly(img, tri, 1, lineType=cv2.LINE_8, shift=shift)
    return img


def front_projection(parts, zmax, frame_only=True, which=None):
    tris = []
    for p in parts:
        if frame_only and p["is_lens"]:
            continue
        if which is not None and not which(p):
            continue
        t = p["V"][p["T"]]
        keep = t[:, :, 2].max(1) >= zmax - FRONT_MM
        tris.append(t[keep])
    if not tris or sum(len(t) for t in tris) == 0:
        return None
    tris = np.concatenate(tris)
    xy = tris[:, :, :2]
    lo = xy.reshape(-1, 2).min(0) - 2
    hi = xy.reshape(-1, 2).max(0) + 2
    shape = (int((hi[1] - lo[1]) / GRID_FRONT) + 1, int((hi[0] - lo[0]) / GRID_FRONT) + 1)
    # image rows = y (row 0 = lo y), cols = x
    img = raster_triangles(xy, lo, GRID_FRONT, shape)
    return img, lo


def openings(img, lo):
    inv = (img == 0).astype(np.uint8)
    n, lab, stats, cent = cv2.connectedComponentsWithStats(inv, connectivity=4)
    h, w = img.shape
    out = []
    min_px = HOLE_MIN_MM2 / GRID_FRONT ** 2
    for k in range(1, n):
        x, y, ww, hh, area = stats[k]
        if x == 0 or y == 0 or x + ww >= w or y + hh >= h:
            continue
        if area < min_px:
            continue
        x0 = lo[0] + x * GRID_FRONT
        y0 = lo[1] + y * GRID_FRONT
        out.append({"k": k, "area_mm2": area * GRID_FRONT ** 2, "box": [x0, y0, x0 + ww * GRID_FRONT, y0 + hh * GRID_FRONT],
                    "cx": lo[0] + cent[k][0] * GRID_FRONT})
    return out, lab


def side_length(parts, zmax, side, halfw):
    tris = []
    for p in parts:
        t = p["V"][p["T"]]
        c = t.mean(1)
        keep = (c[:, 0] * side > 0.5 * halfw) & (c[:, 2] < zmax - FRONT_MM)
        tris.append(t[keep])
    tris = np.concatenate(tris)
    if len(tris) == 0:
        return None
    zy = tris[:, :, [2, 1]]
    lo = zy.reshape(-1, 2).min(0) - 2
    hi = zy.reshape(-1, 2).max(0) + 2
    shape = (int((hi[1] - lo[1]) / GRID_SIDE) + 1, int((hi[0] - lo[0]) / GRID_SIDE) + 1)
    img = raster_triangles(zy, lo, GRID_SIDE, shape)
    cut_col = int(((zmax - FRONT_MM) - lo[0]) / GRID_SIDE)
    img[:, max(cut_col, 0):] = 0
    from skimage.morphology import skeletonize
    sk = skeletonize(img > 0)
    ys, xs = np.nonzero(sk)
    if len(xs) < 10:
        return None
    # largest 8-connected skeleton component
    n, lab = cv2.connectedComponents(sk.astype(np.uint8), connectivity=8)
    counts = np.bincount(lab[ys, xs])
    counts[0] = 0
    big = np.argmax(counts)
    sel = lab[ys, xs] == big
    ys, xs = ys[sel], xs[sel]
    index = {(y, x): i for i, (y, x) in enumerate(zip(ys, xs))}
    start = int(np.argmin(xs))          # rearmost (smallest z)
    import heapq
    dist = np.full(len(xs), np.inf)
    dist[start] = 0
    h = [(0.0, start)]
    while h:
        d, i = heapq.heappop(h)
        if d > dist[i]:
            continue
        y, x = ys[i], xs[i]
        for dy in (-1, 0, 1):
            for dx in (-1, 0, 1):
                if dy == 0 and dx == 0:
                    continue
                j = index.get((y + dy, x + dx))
                if j is None:
                    continue
                nd = d + (1.4142135 if dy and dx else 1.0)
                if nd < dist[j]:
                    dist[j] = nd
                    heapq.heappush(h, (nd, j))
    fin = np.isfinite(dist)
    far = np.argmax(np.where(fin, xs, -1))   # most forward skeleton pixel reached
    return float(dist[far] * GRID_SIDE)


def dims(parts):
    allV = np.vstack([p["V"] for p in parts])
    zmax, zmin = allV[:, 2].max(), allV[:, 2].min()
    res = {"overall_depth": float(zmax - zmin)}
    fr = front_projection(parts, zmax, frame_only=True)
    front_pts = allV[allV[:, 2] >= zmax - FRONT_MM]
    halfw = float(max(abs(front_pts[:, 0].min()), abs(front_pts[:, 0].max())))
    res["front_width"] = float(front_pts[:, 0].max() - front_pts[:, 0].min())
    boxes = {}
    holes_img = None
    if fr is not None:
        img, lo = fr
        ops, lab = openings(img, lo)
        for side, key in ((1, "L"), (-1, "R")):
            cand = [o for o in ops if o["cx"] * side > 0]
            if cand:
                o = max(cand, key=lambda o: o["area_mm2"])
                boxes[key] = {"box": o["box"], "from": "opening", "k": o["k"]}
        holes_img = (img, lo, lab)
    # rimless fallback: lens parts
    for side, key in ((1, "L"), (-1, "R")):
        if key in boxes:
            continue
        lens_pts = []
        for p in parts:
            if p["is_lens"]:
                v = p["V"]
                v = v[(v[:, 0] * side > 0) & (v[:, 2] >= zmax - FRONT_MM)]
                if len(v):
                    lens_pts.append(v)
        if lens_pts:
            v = np.vstack(lens_pts)
            boxes[key] = {"box": [v[:, 0].min(), v[:, 1].min(), v[:, 0].max(), v[:, 1].max()], "from": "lens_part"}
    res["lens_boxes"] = boxes
    if "L" in boxes and "R" in boxes:
        bl, br = boxes["L"]["box"], boxes["R"]["box"]
        res["A"] = float(((bl[2] - bl[0]) + (br[2] - br[0])) / 2)
        res["B"] = float(((bl[3] - bl[1]) + (br[3] - br[1])) / 2)
        res["DBL"] = float(bl[0] - br[2])
        res["A_L"], res["A_R"] = float(bl[2] - bl[0]), float(br[2] - br[0])
    else:
        res["A"] = res["B"] = res["DBL"] = None
    # rim thickness and front depth (only for openings found as holes)
    rims, depths = [], []
    if holes_img is not None:
        img, lo, lab = holes_img
        for side, key in ((1, "L"), (-1, "R")):
            b = boxes.get(key)
            if not b or b["from"] != "opening":
                continue
            x0, y0, x1, y1 = b["box"]
            row = int(((y0 + y1) / 2 - lo[1]) / GRID_FRONT)
            if side > 0:
                c = int((x1 - lo[0]) / GRID_FRONT)
                line = img[row, c:]
            else:
                c = int((x0 - lo[0]) / GRID_FRONT)
                line = img[row, :c + 1][::-1]
            k = 0
            while k < len(line) and line[k] == 0:
                k += 1
            w = 0
            while k + w < len(line) and line[k + w] == 1:
                w += 1
            rims.append(w * GRID_FRONT)
            xc = (x0 + x1) / 2
            col = allV[(np.abs(allV[:, 0] - xc) <= 1.0) & (allV[:, 1] > y1) & (allV[:, 2] >= zmax - FRONT_MM)]
            pts = None
            for p in parts:
                if p["is_lens"]:
                    continue
            # use dense surface samples for the column
            depths.append(None)
    res["rim_thickness"] = float(np.mean(rims)) if rims else None
    res["_rims"] = rims
    res["halfw"] = halfw
    res["zmax"] = float(zmax)
    tl = [side_length(parts, zmax, s, halfw) for s in (1, -1)]
    res["temple_L15_L"], res["temple_L15_R"] = tl
    res["temple_L15"] = float(np.mean([t for t in tl if t is not None])) if any(t is not None for t in tl) else None
    return res


def front_depth(parts, res, pts):
    """z extent above each opening in a 2 mm column, from dense surface samples (frame parts)."""
    out = []
    zmax = res["zmax"]
    for key in ("L", "R"):
        b = res["lens_boxes"].get(key)
        if not b or b["from"] != "opening":
            continue
        x0, y0, x1, y1 = b["box"]
        xc = (x0 + x1) / 2
        sel = pts[(np.abs(pts[:, 0] - xc) <= 1.0) & (pts[:, 1] > y1) & (pts[:, 2] >= zmax - FRONT_MM)]
        if len(sel) > 20:
            out.append(float(sel[:, 2].max() - sel[:, 2].min()))
    return float(np.mean(out)) if out else None


def icp(src, dst_tree, dst, iters=30, trim=5.0):
    R = np.eye(3)
    t = np.zeros(3)
    rng = np.random.default_rng(1)
    sub = src[rng.choice(len(src), size=min(20000, len(src)), replace=False)]
    for _ in range(iters):
        cur = sub @ R.T + t
        d, j = dst_tree.query(cur, distance_upper_bound=trim)   # speed only: pairs at or beyond trim are dropped anyway
        m = d < trim
        if m.sum() < 100:
            break
        a, b = cur[m], dst[j[m]]
        ca, cb = a.mean(0), b.mean(0)
        H = (a - ca).T @ (b - cb)
        U, S, Vt = np.linalg.svd(H)
        D = np.diag([1, 1, np.sign(np.linalg.det(Vt.T @ U.T))])
        Ri = Vt.T @ D @ U.T
        ti = cb - Ri @ ca
        R, t = Ri @ R, Ri @ t + ti
    return R, t


def inside_part(points, part, cell=1.0):
    """Ray-parity test: True where a point lies inside the closed mesh 'part' (ray toward +z).
    Triangles are binned by their x-y box on a grid of 'cell' mm."""
    V, T = part["V"], part["T"]
    tri = V[T]
    lo = tri[:, :, :2].min(1)
    hi = tri[:, :, :2].max(1)
    inside = np.zeros(len(points), bool)
    bmin = lo.min(0) - cell
    bmax = hi.max(0) + cell
    zmin = tri[:, :, 2].min()
    zmax = tri[:, :, 2].max()
    sel = np.nonzero((points[:, 0] > bmin[0]) & (points[:, 0] < bmax[0]) & (points[:, 1] > bmin[1]) & (points[:, 1] < bmax[1])
                     & (points[:, 2] > zmin) & (points[:, 2] < zmax))[0]
    if len(sel) == 0:
        return inside
    P = points[sel]
    ci = ((P[:, :2] - bmin) / cell).astype(int)
    from collections import defaultdict
    bins = defaultdict(list)
    i0 = ((lo - bmin) / cell).astype(int)
    i1 = ((hi - bmin) / cell).astype(int)
    for t in range(len(tri)):
        for a in range(i0[t, 0], i1[t, 0] + 1):
            for b in range(i0[t, 1], i1[t, 1] + 1):
                bins[(a, b)].append(t)
    keys = ci[:, 0] * 100000 + ci[:, 1]
    order = np.argsort(keys)
    ks = keys[order]
    splits = np.nonzero(np.diff(ks))[0] + 1
    for grp in np.split(order, splits):
        a, b = ci[grp[0]]
        cand = bins.get((a, b))
        if not cand:
            continue
        t = tri[cand]                      # (m,3,3)
        v0, v1, v2 = t[:, 0, :2], t[:, 1, :2], t[:, 2, :2]
        d = (v1[:, 1] - v2[:, 1]) * (v0[:, 0] - v2[:, 0]) + (v2[:, 0] - v1[:, 0]) * (v0[:, 1] - v2[:, 1])
        ok = np.abs(d) > 1e-12
        t, v0, v1, v2, d = t[ok], v0[ok], v1[ok], v2[ok], d[ok]
        if len(t) == 0:
            continue
        step_k = max(1, int(2e6 // max(len(t), 1)))
        for a0 in range(0, len(grp), step_k):
            g2 = grp[a0:a0 + step_k]
            p = P[g2]
            px, py = p[:, 0][:, None], p[:, 1][:, None]
            l1 = ((v1[:, 1] - v2[:, 1]) * (px - v2[:, 0]) + (v2[:, 0] - v1[:, 0]) * (py - v2[:, 1])) / d
            l2 = ((v2[:, 1] - v0[:, 1]) * (px - v2[:, 0]) + (v0[:, 0] - v2[:, 0]) * (py - v2[:, 1])) / d
            l3 = 1 - l1 - l2
            hit = (l1 >= 0) & (l2 >= 0) & (l3 >= 0)
            zt = l1 * t[:, 0, 2] + l2 * t[:, 1, 2] + l3 * t[:, 2, 2]
            cross = hit & (zt > p[:, 2][:, None])
            inside[sel[g2]] = (cross.sum(1) % 2) == 1
    return inside


def hidden_mask(parts, pts, owner):
    """True for sample points of one part that lie inside another (closed) part of the same
    model: surfaces nobody can see (e.g. a bridge end inside a rim). Only used on true models."""
    hid = np.zeros(len(pts), bool)
    for j, q in enumerate(parts):
        others = owner != j
        if not others.any():
            continue
        idx = np.nonzero(others & ~hid)[0]
        hid[idx] |= inside_part(pts[idx], q)
    return hid


def gt_components(parts, labels):
    """Return dict component -> list of part indexes (or point filters) for the checklist."""
    comps = {}
    for i, p in enumerate(parts):
        lab = p["label"]
        comps.setdefault(lab, []).append(i)
    return comps


def nn_dist(tree, tree_pts, q, bound=5.0):
    """Nearest distances; points farther than 'bound' mm get their distance from a 1-in-20 subsample
    of the tree's points (exact search far from thin structures is very slow; the subsample's spacing
    error is small next to distances over 5 mm)."""
    d, _ = tree.query(q, distance_upper_bound=bound)
    far = ~np.isfinite(d)
    if far.any():
        sub = tree_pts[::20]
        d2, _ = cKDTree(sub).query(q[far])
        d[far] = d2
    return d


def _st(msg, t0):
    print(f"[measure] {msg} {time.time() - t0:.1f} s", file=sys.stderr, flush=True)


def compare(true_path, true_labels, recon_path, out_path, n=200000, recon_labels="recon"):
    t0 = time.time()
    G = load(true_path, true_labels)
    Rr = load(recon_path, recon_labels)
    gp, gown, garea = sample(G, n, seed=11)
    gp_dense, gown_dense, _ = sample(G, 1500000, seed=12)
    # protocol change 2 (see research file P.8): true-model surface points hidden inside another
    # closed part of the true model are left out of the true samples
    closed = [mk.mesh_faults(p["V"], p["T"], weld_tol=1e-4)["watertight"] for p in G]
    Gocc = [p if c else {"V": np.zeros((3, 3)), "T": np.array([[0, 1, 2]])} for p, c in zip(G, closed)]
    # the samples use fixed seeds, so the hidden masks of one true model are always the same: cache them
    import hashlib
    key = hashlib.sha256(open(true_path, "rb").read()).hexdigest()[:16]
    cache = os.path.join(os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))),
                         "results", "frame3d", "gt", "_hidden_cache", f"{key}_{n}.npz")
    if os.path.exists(cache):
        z = np.load(cache)
        hid, hid_d = z["hid"], z["hid_d"]
    else:
        hid = hidden_mask(Gocc, gp, gown)
        hid_d = hidden_mask(Gocc, gp_dense, gown_dense)
        os.makedirs(os.path.dirname(cache), exist_ok=True)
        np.savez_compressed(cache, hid=hid, hid_d=hid_d)
    hidden_share = float(hid.mean())
    # BUG FIX (r21, see research file P.8 change 3): hidden points are removed ONLY from the recall /
    # coverage side (gp). The dense true surface used for precision and as the rigid-fit target stays whole.
    gp, gown = gp[~hid], gown[~hid]
    rp, rown, rarea = sample(Rr, n, seed=13)
    rp_dense, _, _ = sample(Rr, 1500000, seed=14)
    gtree_dense = cKDTree(gp_dense)
    R, t = icp(rp, gtree_dense, gp_dense)
    rp_a = rp @ R.T + t
    rp_dense_a = rp_dense @ R.T + t
    rtree_dense_a = cKDTree(rp_dense_a)
    d_r2g = nn_dist(gtree_dense, gp_dense, rp_a)        # accuracy direction
    d_g2r = nn_dist(rtree_dense_a, rp_dense_a, gp)      # completeness direction
    # before fit
    d_r2g0 = nn_dist(gtree_dense, gp_dense, rp)
    d_g2r0 = nn_dist(cKDTree(rp_dense), rp_dense, gp)

    def geo(dr, dg):
        out = {"chamfer_mm": float((dr.mean() + dg.mean()) / 2), "acc_mean_mm": float(dr.mean()), "comp_mean_mm": float(dg.mean()),
               "h95_mm": float(np.percentile(np.concatenate([dr, dg]), 95)), "hausdorff_mm": float(max(dr.max(), dg.max()))}
        for th in (0.5, 1.0):
            P = float((dr < th).mean())
            Rc = float((dg < th).mean())
            out[f"precision_{th}"] = P
            out[f"recall_{th}"] = Rc
            out[f"fscore_{th}"] = 0.0 if P + Rc == 0 else 2 * P * Rc / (P + Rc)
        return out
    geom_fit = geo(d_r2g, d_g2r)
    geom_raw = geo(d_r2g0, d_g2r0)
    # components (J4 frame split, pads split by side)
    comp_pts = {}
    for i, p in enumerate(G):
        sel = gown == i
        pts = gp[sel]
        d = d_g2r[sel]
        lab = p["label"]
        if lab == "frame":   # J4
            x = pts[:, 0]
            for name, m in (("rim_L", x > 10), ("rim_R", x < -10), ("bridge", np.abs(x) <= 10)):
                comp_pts.setdefault(name, []).append(d[m])
        elif lab in ("pad", "pad_L", "pad_R"):
            comp_pts.setdefault("nose_pads", []).append(d)
        elif lab == "lens":
            x = pts[:, 0]
            comp_pts.setdefault("lens_L", []).append(d[x > 0])
            comp_pts.setdefault("lens_R", []).append(d[x < 0])
        else:
            comp_pts.setdefault(lab, []).append(d)
    comps = {}
    for name, lst in comp_pts.items():
        d = np.concatenate(lst)
        cov = float((d <= 1.0).mean()) if len(d) else 0.0
        state = "present" if cov >= 0.90 else ("distorted" if cov >= 0.50 else "missing")
        comps[name] = {"coverage_1mm": cov, "points": int(len(d)), "state": state}
    # dimensions
    _st("before dims", t0)
    dg = dims(G)
    dr = dims(Rr)
    _st("after dims", t0)
    dg["front_depth"] = front_depth(G, dg, gp_dense)
    dr["front_depth"] = front_depth(Rr, dr, rp_dense)
    # lens opening IoU in the front projection (as delivered)
    for key in ("L", "R"):
        bg, br = dg["lens_boxes"].get(key), dr["lens_boxes"].get(key)
        state, iou = "missing", 0.0
        if bg and br:
            iou = opening_iou(G, dg, key, Rr, dr)
            state = "present" if iou >= 0.90 else ("distorted" if iou >= 0.50 else "missing")
        comps[f"lens_opening_{key}"] = {"iou": iou, "state": state, "true_from": bg["from"] if bg else None,
                                        "recon_from": br["from"] if br else None}
    errors = {}
    for k in ("A", "B", "DBL", "front_width", "temple_L15", "rim_thickness", "front_depth", "overall_depth"):
        a, b = dr.get(k), dg.get(k)
        errors[k] = None if (a is None or b is None) else float(a - b)
    _st("before faults", t0)
    faults = {p["src"]: mk.mesh_faults(p["V"], p["T"], weld_tol=1e-4) for p in Rr}
    _st("after faults", t0)
    out = {"true": true_path, "recon": recon_path, "geometry_after_rigid_fit": geom_fit, "geometry_as_delivered": geom_raw,
           "rigid_fit": {"R": R.tolist(), "t_mm": t.tolist(), "rotation_deg": float(np.degrees(np.arccos(np.clip((np.trace(R) - 1) / 2, -1, 1))))},
           "dims_true": strip(dg), "dims_recon": strip(dr), "dim_errors_mm": errors, "components": comps,
           "recon_faults": faults, "recon_triangles": int(sum(len(p["T"]) for p in Rr)),
           "recon_glb_bytes": os.path.getsize(recon_path), "true_area_mm2": garea, "recon_area_mm2": rarea,
           "true_hidden_share": hidden_share, "true_closed_parts": {p["src"]: c for p, c in zip(G, closed)},
           "measure_seconds": time.time() - t0, "measure_version": "v2 (fix of 19:17: hidden true points left out of recall and coverage only)", "recon_labels": recon_labels}
    with open(out_path, "w", encoding="utf-8") as f:
        json.dump(out, f, indent=1)
    return out


def opening_iou(G, dg, key, Rr, dr):
    """IoU of the opening regions (holes, or lens-part boxes) on a shared 0.1 mm grid."""
    def region(parts, d, key, lo, shape):
        b = d["lens_boxes"][key]
        img = np.zeros(shape, np.uint8)
        if b["from"] == "opening":
            fr = front_projection(parts, d["zmax"], frame_only=True)
            im, flo = fr
            ops, lab = openings(im, flo)
            m = (lab == b["k"]).astype(np.uint8)
            # resample to the shared grid
            ys, xs = np.nonzero(m)
            X = flo[0] + xs * GRID_FRONT
            Y = flo[1] + ys * GRID_FRONT
            c = ((X - lo[0]) / 0.1).astype(int)
            r = ((Y - lo[1]) / 0.1).astype(int)
            ok = (c >= 0) & (c < shape[1]) & (r >= 0) & (r < shape[0])
            img[r[ok], c[ok]] = 1
        else:
            tris = []
            for p in parts:
                if p["is_lens"]:
                    t = p["V"][p["T"]]
                    side = 1 if key == "L" else -1
                    keep = (t[:, :, 0].mean(1) * side > 0) & (t[:, :, 2].max(1) >= d["zmax"] - FRONT_MM)
                    tris.append(t[keep][:, :, :2])
            tris = np.concatenate(tris)
            img = raster_triangles(tris, lo, 0.1, shape)
        return img
    bg, br = dg["lens_boxes"][key]["box"], dr["lens_boxes"][key]["box"]
    lo = np.array([min(bg[0], br[0]) - 3, min(bg[1], br[1]) - 3])
    hi = np.array([max(bg[2], br[2]) + 3, max(bg[3], br[3]) + 3])
    shape = (int((hi[1] - lo[1]) / 0.1) + 1, int((hi[0] - lo[0]) / 0.1) + 1)
    a = region(G, dg, key, lo, shape)
    b = region(Rr, dr, key, lo, shape)
    inter = np.logical_and(a, b).sum()
    uni = np.logical_or(a, b).sum()
    return float(inter / uni) if uni else 0.0


def strip(d):
    return {k: v for k, v in d.items() if not k.startswith("_")}


if __name__ == "__main__":
    if sys.argv[1] == "dims":
        lab = sys.argv[sys.argv.index("--labels") + 1] if "--labels" in sys.argv else "recon"
        P = load(sys.argv[2], lab)
        d = dims(P)
        pts, _, _ = sample(P, 500000, seed=12)
        d["front_depth"] = front_depth(P, d, pts)
        print(json.dumps(strip(d), indent=1, default=float))
    elif sys.argv[1] == "compare":
        o = compare(sys.argv[2], sys.argv[3], sys.argv[4], sys.argv[5], recon_labels=(sys.argv[6] if len(sys.argv) > 6 else "recon"))
        print(json.dumps({k: o[k] for k in ("geometry_after_rigid_fit", "dim_errors_mm")}, indent=1))
        print({k: v["state"] for k, v in o["components"].items()})
