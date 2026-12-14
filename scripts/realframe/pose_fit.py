"""r22: fit the 3D copy's pose to a photo's frame mask, then measure silhouette agreement.

Usage: python pose_fit.py GLB MASK_DIR PHOTO_DIR OUT_DIR F_PX PHOTO_NUMBER [PHOTO_NUMBER ...]
       (F_PX = focal length in px; principal point = picture centre; no distortion; ASSUMED)

Per photo:
 - model: the copy's surface sampled (frame parts only: rims, bridge, pad arms, hinges, arms, tips;
   lenses and nose pads are see-through and left out of the silhouette, JUDGEMENT);
 - cost of a pose = symmetric truncated chamfer inside the compared region: mean distance (px, capped
   at 20) from the projected model points to the photo's frame pixels, plus the mean distance from the
   frame pixels to the projected model points; model points outside the compared region (hands, off
   the paper) are not counted;
 - global search: 2,400 turns (200 view directions x 12 turns in the picture), each placed on the
   mask's centre at the depth that matches the mask's spread; the best 8 refined (Powell, 6 numbers);
 - measures at the best pose (research file A.4): IoU, IoU with both masks widened by 2 px, mean edge
   distance both ways (px and mm, mm per px = depth / f), per-part median distance (components),
   all inside the compared region; a sheet: photo crop | the copy drawn at the pose | overlay.
Writes OUT_DIR/pose_<N>.json, OUT_DIR/sheet_<N>.jpg and appends OUT_DIR/summary.csv.
"""
import csv
import json
import math
import os
import sys
import time

import cv2
import numpy as np
from scipy.optimize import minimize
from scipy.spatial import cKDTree
from scipy.spatial.transform import Rotation

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
sys.path.insert(0, os.path.join(HERE, "..", "frame3d"))
from glb_io import read_glb  # noqa: E402
from segment import load_masks  # noqa: E402

SIL_EXCLUDE = ("lens", "pad_")
CAP = 20.0


def load_model(glb):
    g = read_glb(glb)
    parts = []
    for p in g["parts"]:
        parts.append({"name": p["node"], "V": p["positions"] * 1000.0, "T": p["triangles"]})
    return parts


def sample(parts, n, rng):
    tris, lab = [], []
    for i, p in enumerate(parts):
        if p["name"].startswith(SIL_EXCLUDE):
            continue
        tris.append(p["V"][p["T"]])
        lab.append(np.full(len(p["T"]), i))
    tris = np.concatenate(tris)
    lab = np.concatenate(lab)
    a = 0.5 * np.linalg.norm(np.cross(tris[:, 1] - tris[:, 0], tris[:, 2] - tris[:, 0]), axis=1)
    idx = rng.choice(len(tris), n, p=a / a.sum())
    r1, r2 = rng.random(n), rng.random(n)
    s = np.sqrt(r1)
    t = tris[idx]
    pts = (1 - s)[:, None] * t[:, 0] + (s * (1 - r2))[:, None] * t[:, 1] + (s * r2)[:, None] * t[:, 2]
    return pts, lab[idx]


def project(P, rv, tv, f, cx=640.0, cy=360.0):
    R = Rotation.from_rotvec(rv).as_matrix()
    X = P @ R.T + tv
    z = np.maximum(X[:, 2], 1.0)
    return np.c_[f * X[:, 0] / z + cx, f * X[:, 1] / z + cy], X[:, 2]


def trimmed(d, keep):
    """Mean of the smallest `keep` share of the distances (robust to parts that are not modelled
    right, e.g. the ASSUMED arms; chosen on build photo #2 only)."""
    if keep >= 1.0:
        return float(np.mean(d))
    k = max(int(len(d) * keep), 1)
    return float(np.mean(np.partition(d, k - 1)[:k]))


class Cost:
    trim = 0.8

    def __init__(self, masks, f, P, mask_pts):
        self.dt = cv2.distanceTransform((~masks["frame"]).astype(np.uint8), cv2.DIST_L2, 5)
        self.region = masks["region"]
        self.f = f
        self.P = P
        self.mpts = mask_pts
        self.H, self.W = self.region.shape

    def __call__(self, x, P=None, mpts=None):
        P = self.P if P is None else P
        mpts = self.mpts if mpts is None else mpts
        uv, z = project(P, x[:3], x[3:], self.f)
        if np.any(z < 50):
            return 1e3
        ui = np.round(uv).astype(int)
        inside = (ui[:, 0] >= 0) & (ui[:, 0] < self.W) & (ui[:, 1] >= 0) & (ui[:, 1] < self.H)
        ok = inside.copy()
        ok[inside] = self.region[ui[inside, 1], ui[inside, 0]]
        if ok.sum() < 30:
            c1 = CAP
        else:
            c1 = trimmed(np.minimum(self.dt[ui[ok, 1], ui[ok, 0]], CAP), self.trim)
        d, _ = cKDTree(uv).query(mpts, distance_upper_bound=CAP)
        c2 = trimmed(np.minimum(d, CAP), self.trim)
        return c1 + c2


def rotations(n_dirs=200, n_roll=12):
    out = []
    k = np.arange(n_dirs) + 0.5
    phi = np.arccos(1 - 2 * k / n_dirs)
    th = np.pi * (1 + 5 ** 0.5) * k
    dirs = np.c_[np.cos(th) * np.sin(phi), np.sin(th) * np.sin(phi), np.cos(phi)]
    for d in dirs:
        # rotation taking the model's +Z (front normal) to d, then a roll about d
        base = Rotation.align_vectors([d], [[0, 0, 1]])[0]
        for r in range(n_roll):
            out.append((Rotation.from_rotvec(d * (2 * np.pi * r / n_roll)) * base).as_rotvec())
    return out


def raster(parts, x, f, shape, which=None):
    H, W = shape
    R = Rotation.from_rotvec(x[:3]).as_matrix()
    sil = np.zeros(shape, np.uint8)
    per = {}
    for p in parts:
        if p["name"].startswith(SIL_EXCLUDE):
            continue
        X = p["V"] @ R.T + x[3:]
        z = np.maximum(X[:, 2], 1.0)
        uv = np.c_[f * X[:, 0] / z + 640.0, f * X[:, 1] / z + 360.0]
        m = np.zeros(shape, np.uint8)
        pts = np.round(uv[p["T"]] * 16).astype(np.int32)
        for tri in pts:
            cv2.fillConvexPoly(m, tri, 1, lineType=cv2.LINE_8, shift=4)
        per[p["name"]] = m
        sil |= m
    return sil, per


def render(parts, x, f, shape, materials_rgb):
    """Simple flat-shaded drawing (painter's order), for the eye only."""
    H, W = shape
    R = Rotation.from_rotvec(x[:3]).as_matrix()
    img = np.full((H, W, 3), 235, np.uint8)
    tris_all = []
    light = np.array([0.3, -0.5, -0.8])
    light /= np.linalg.norm(light)
    for p in parts:
        X = p["V"] @ R.T + x[3:]
        z = np.maximum(X[:, 2], 1.0)
        uv = np.c_[f * X[:, 0] / z + 640.0, f * X[:, 1] / z + 360.0]
        t = X[p["T"]]
        nrm = np.cross(t[:, 1] - t[:, 0], t[:, 2] - t[:, 0])
        nrm /= np.maximum(np.linalg.norm(nrm, axis=1, keepdims=True), 1e-9)
        shade = 0.35 + 0.65 * np.abs(nrm @ light)
        col = np.array(materials_rgb(p["name"]), float)
        for k, tri in enumerate(p["T"]):
            tris_all.append((float(t[k, :, 2].mean()), uv[tri], col * shade[k], p["name"]))
    tris_all.sort(key=lambda q: -q[0])
    for _, uv, col, name in tris_all:
        if name.startswith("lens"):
            continue
        cv2.fillConvexPoly(img, np.round(uv * 16).astype(np.int32), tuple(int(c) for c in col[::-1]), lineType=cv2.LINE_AA, shift=4)
    return img


def colour(name):
    if name.startswith("tip"):
        return (20, 20, 20)
    if name.startswith("pad_"):
        return (220, 170, 90)
    return (70, 72, 78)


def fit_photo(parts, masks, f, rng, n_coarse=1500, n_fine=5000):
    P_fine, lab = sample(parts, n_fine, rng)
    P_coarse = P_fine[:n_coarse]
    ys, xs = np.nonzero(masks["frame"])
    mp = np.c_[xs, ys].astype(float)
    if len(mp) < 50:
        return None, {"error": f"only {len(mp)} frame pixels in the compared region"}
    mp_fine = mp[rng.choice(len(mp), min(len(mp), 3000), replace=False)]
    mp_coarse = mp_fine[:800]
    cost = Cost(masks, f, P_fine, mp_fine)
    cen = P_fine.mean(0)
    Pc = P_coarse - cen
    m_c = mp.mean(0)
    m_spread = float(np.sqrt(np.mean(np.sum((mp - m_c) ** 2, 1))))
    cands = []
    for rv in rotations(150, 24):
        R = Rotation.from_rotvec(rv).as_matrix()
        X = Pc @ R.T
        s_model = float(np.sqrt(np.mean(np.sum((X[:, :2] - X[:, :2].mean(0)) ** 2, 1))))
        dirv = np.array([(m_c[0] - 640.0) / f, (m_c[1] - 360.0) / f, 1.0])
        for zf in (0.8, 1.25):
            z = zf * f * s_model / max(m_spread, 5.0)
            # place the model centre on the ray through the mask centre
            tv = dirv * z - (cen @ R.T)
            x = np.r_[rv, tv]
            cands.append((cost(x, P=P_coarse, mpts=mp_coarse), x))
    cands.sort(key=lambda q: q[0])
    best = None
    # v3 of the fit (01:30, chosen on build photo #2 only): Powell (v1, v2) stopped in wrong poses;
    # now least squares with numerical gradients on the residual vector (bilinear distance map for
    # model points, nearest-model-point distances for photo pixels), soft-L1 loss at 3 px.
    dtb = cost.dt

    def resid(x):
        uv, z = project(P_fine, x[:3], x[3:], f)
        if np.any(z < 50):
            return np.full(len(P_fine) + len(mp_fine), CAP)
        ui = np.round(uv).astype(int)
        H, W = cost.H, cost.W
        inside = (uv[:, 0] >= 0) & (uv[:, 0] < W - 1) & (uv[:, 1] >= 0) & (uv[:, 1] < H - 1)
        ok = inside.copy()
        ok[inside] = cost.region[ui[inside, 1].clip(0, H - 1), ui[inside, 0].clip(0, W - 1)]
        r1 = np.zeros(len(P_fine))
        if ok.any():
            r1[ok] = np.minimum(cv2.remap(dtb, uv[ok, 0].astype(np.float32).reshape(-1, 1), uv[ok, 1].astype(np.float32).reshape(-1, 1),
                                          cv2.INTER_LINEAR).ravel(), CAP)
        d, _ = cKDTree(uv).query(mp_fine, distance_upper_bound=CAP)
        r2 = np.minimum(d, CAP)
        # fixed length; each half weighted as its mean (points outside the compared region give 0)
        n_ok = int(ok.sum())
        if n_ok < 30:
            r1 = np.full(len(P_fine), CAP)
            n_ok = len(P_fine)
        return np.r_[r1 / math.sqrt(n_ok), r2 / math.sqrt(len(r2))]

    from scipy.optimize import least_squares
    # keep the 24 best coarse poses that are not near-duplicates (turn apart by at least 20 degrees)
    picked = []
    for c0, x0 in cands:
        Rx = Rotation.from_rotvec(x0[:3])
        if all((Rx * Rotation.from_rotvec(q[1][:3]).inv()).magnitude() > math.radians(20) for q in picked):
            picked.append((c0, x0))
        if len(picked) >= 24:
            break
    global CAP
    for c0, x0 in picked:
        # v5 of the fit (01:33, chosen on build photos #2 and #9 only): graduated, as in the card fit
        # that worked: a wide distance cap and loss scale first (60 px, 15 px), then 30 / 5 px, then
        # 20 / 2 px, so a pose far from the rims can still slide onto them.
        xr = np.asarray(x0, float)
        for cap, fs in ((60.0, 15.0), (30.0, 5.0), (20.0, 2.0)):
            CAP = cap
            r = least_squares(resid, xr, loss="soft_l1", f_scale=fs / math.sqrt(1000), diff_step=1e-3, max_nfev=150)
            xr = r.x
        CAP = 20.0
        cval = cost(xr)
        if best is None or cval < best[0]:
            best = (float(cval), xr, c0)
    return best, {"n_mask_px": int(len(mp)), "coarse_best": float(cands[0][0])}


def measures(parts, masks, x, f):
    shape = masks["region"].shape
    sil, per = raster(parts, x, f, shape)
    reg = masks["region"]
    S = (sil > 0) & reg
    M = masks["frame"] & reg
    inter = (S & M).sum()
    union = (S | M).sum()
    k = cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (5, 5))
    Sd = (cv2.dilate(S.astype(np.uint8), k) > 0) & reg
    Md = (cv2.dilate(M.astype(np.uint8), k) > 0) & reg
    iou_tol = float((Sd & Md).sum() / max((Sd | Md).sum(), 1))
    dtM = cv2.distanceTransform((~M).astype(np.uint8), cv2.DIST_L2, 5)
    dtS = cv2.distanceTransform((~S).astype(np.uint8), cv2.DIST_L2, 5)
    d_s2m = float(dtM[S].mean()) if S.any() else float("nan")
    d_m2s = float(dtS[M].mean()) if M.any() else float("nan")
    R = Rotation.from_rotvec(x[:3]).as_matrix()
    allV = np.vstack([p["V"] for p in parts])
    zc = float((allV.mean(0) @ R.T + x[3:])[2])
    mm_px = zc / f
    comp = {}
    for name, m in per.items():
        mm = (m > 0) & reg
        n = int(mm.sum())
        comp[name] = {"px_in_region": n, "median_dist_px": float(np.median(dtM[mm])) if n >= 30 else None}
    return {"iou": float(inter / max(union, 1)), "iou_tol2px": iou_tol, "dist_model_to_photo_px": d_s2m, "dist_photo_to_model_px": d_m2s,
            "mean_edge_dist_px": float(np.nanmean([d_s2m, d_m2s])), "mm_per_px": mm_px,
            "mean_edge_dist_mm": float(np.nanmean([d_s2m, d_m2s]) * mm_px), "depth_mm": zc,
            "model_px_in_region": int(S.sum()), "photo_frame_px_in_region": int(M.sum()), "components": comp}, sil


def verdict(m):
    if m["iou_tol2px"] >= 0.60 and m["mean_edge_dist_mm"] <= 1.0:
        return "fits"
    if m["iou_tol2px"] >= 0.40 or m["mean_edge_dist_mm"] <= 2.0:
        return "rough"
    return "fails"


def sheet(photo, masks, sil, ren, out_path, label):
    M = masks["frame"] & masks["region"]
    ys, xs = np.nonzero(M | (sil > 0))
    if len(xs) == 0:
        return
    x0, x1 = max(xs.min() - 30, 0), min(xs.max() + 30, photo.shape[1])
    y0, y1 = max(ys.min() - 30, 0), min(ys.max() + 30, photo.shape[0])
    ov = (photo * 0.45).astype(np.uint8)
    ov[~masks["region"]] = (ov[~masks["region"]] * 0.5).astype(np.uint8)
    S = sil > 0
    ov[M & ~S] = (0, 220, 0)
    ov[S & ~M] = (0, 0, 255)
    ov[S & M] = (0, 255, 255)
    tiles = [photo[y0:y1, x0:x1], ren[y0:y1, x0:x1], ov[y0:y1, x0:x1]]
    h = 300
    tiles = [cv2.resize(t, (int(t.shape[1] * h / t.shape[0]), h)) for t in tiles]
    img = np.hstack(tiles)
    cv2.rectangle(img, (0, 0), (img.shape[1], 20), (0, 0, 0), -1)
    cv2.putText(img, label, (4, 15), cv2.FONT_HERSHEY_SIMPLEX, 0.45, (0, 255, 255), 1, cv2.LINE_AA)
    cv2.imwrite(out_path, img, [cv2.IMWRITE_JPEG_QUALITY, 88])


def main():
    glb, mask_dir, photo_dir, out = sys.argv[1:5]
    f = float(sys.argv[5])
    nums = sys.argv[6:]
    os.makedirs(out, exist_ok=True)
    parts = load_model(glb)
    summ = os.path.join(out, "summary.csv")
    new = not os.path.exists(summ)
    with open(summ, "a", newline="", encoding="utf-8") as fh:
        w = csv.writer(fh)
        if new:
            w.writerow(["photo", "f_px", "cost", "iou", "iou_tol2px", "mean_edge_dist_px", "mean_edge_dist_mm", "verdict", "seconds", "error"])
        for num in nums:
            t0 = time.time()
            name = [n for n in os.listdir(photo_dir) if n.startswith(num + "_") and n.endswith(".jpg")][0]
            stem = os.path.splitext(name)[0]
            masks = load_masks(os.path.join(mask_dir, stem + "_masks.png"))
            photo = cv2.imread(os.path.join(photo_dir, name))
            rng = np.random.default_rng(int(num))
            best, extra = fit_photo(parts, masks, f, rng)
            if best is None:
                res = {"photo": name, "f_px": f, "error": extra["error"], "verdict": "fails (pose not found)"}
                w.writerow([num, f, "", "", "", "", "", res["verdict"], round(time.time() - t0, 1), extra["error"]])
            else:
                c, x, c0 = best
                m, sil = measures(parts, masks, x, f)
                v = verdict(m)
                ren = render(parts, x, f, masks["region"].shape, colour)
                res = {"photo": name, "f_px": f, "cost": c, "coarse_cost": c0, "pose_rotvec": x[:3].tolist(), "pose_t_mm": x[3:].tolist(),
                       "measures": m, "verdict": v, **extra}
                sheet(photo, masks, sil, ren, os.path.join(out, f"sheet_{num}.jpg"),
                      f"#{num} f={f:.0f} IoU {m['iou']:.2f} IoU2px {m['iou_tol2px']:.2f} edge {m['mean_edge_dist_mm']:.2f} mm -> {v}")
                w.writerow([num, f, round(c, 3), round(m["iou"], 3), round(m["iou_tol2px"], 3), round(m["mean_edge_dist_px"], 2),
                            round(m["mean_edge_dist_mm"], 3), v, round(time.time() - t0, 1), ""])
            res["seconds"] = time.time() - t0
            with open(os.path.join(out, f"pose_{num}.json"), "w", encoding="utf-8") as fj:
                json.dump(res, fj, indent=1, default=float)
            fh.flush()
            print(num, res.get("verdict"), round(res["seconds"], 1), "s", flush=True)


if __name__ == "__main__":
    main()
