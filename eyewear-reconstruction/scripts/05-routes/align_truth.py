"""Item 5, step 0: put the truth scan in the same frame as the official renders, using the 12 BUILD
views only (never the 4 held-out views). The GLB is first mapped glTF->Blender axes (decided by
inspect_data.py). Then a similarity (scale s, rotation r, shift t) is fitted so that the scan's
projected silhouette matches the render alpha masks (symmetric distance-transform chamfer, Powell).

Why: the projection test gave mean IoU 0.62 only (the dataset's own "alpha consistency" is 0.858),
so the GLB and the renders do not share one exact frame. The fitted s tells how the render frame's
units relate to the GLB's, which is needed to put any reconstruction from the renders into mm.

Usage: python align_truth.py
Writes results/05-routes/truth_alignment.json, results/05-routes/truth_mm.glb (truth in metres,
project axes), overlays truth_align_<view>.png, and logs/05-align-truth.log
"""
import json
import os
import sys
import time

import cv2
import numpy as np
from scipy.optimize import minimize
from scipy.spatial.transform import Rotation

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import common as C  # noqa: E402

LOG = os.path.join(C.ROOT, "logs", "05-align-truth.log")


def surface_points(V, T, n, seed=0):
    rng = np.random.default_rng(seed)
    tri = V[T]
    a = 0.5 * np.linalg.norm(np.cross(tri[:, 1] - tri[:, 0], tri[:, 2] - tri[:, 0]), axis=1)
    idx = rng.choice(len(T), n, p=a / a.sum())
    r1, r2 = rng.random(n), rng.random(n)
    s = np.sqrt(r1)
    t = tri[idx]
    return (1 - s)[:, None] * t[:, 0] + (s * (1 - r2))[:, None] * t[:, 1] + (s * r2)[:, None] * t[:, 2]


def apply(p, X, c0):
    s = np.exp(p[0])
    R = Rotation.from_rotvec(p[1:4]).as_matrix()
    return s * ((X - c0) @ R.T) + c0 + p[4:7]


def main():
    t0 = time.time()
    C.log(LOG, "start align_truth (build views only: %s)" % C.BUILD)
    cams = C.cameras()
    V, T = C.load_truth_render_units()
    W = V @ C.AXIS_CANDIDATES["gltf_to_blender"].T
    c0 = W.mean(0)
    P = surface_points(W, T, 40000)
    data = []
    for i in C.BUILD:
        m = C.mask(i)
        dt_out = cv2.distanceTransform((~m).astype(np.uint8), cv2.DIST_L2, 3)
        ys, xs = np.nonzero(m)
        data.append((cams[i], m, dt_out, np.c_[xs, ys]))

    def loss(p):
        X = apply(p, P, c0)
        tot = 0.0  # float
        for cam, m, dt_out, mpix in data:
            uv, z = C.project(X, cam)
            ui = np.clip(np.round(uv).astype(int), 0, 511)
            a = dt_out[ui[:, 1], ui[:, 0]].mean()
            img = np.ones((512, 512), np.uint8)
            img[ui[:, 1], ui[:, 0]] = 0
            dt_p = cv2.distanceTransform(img, cv2.DIST_L2, 3)
            b = dt_p[mpix[:, 1], mpix[:, 0]].mean()
            tot += a + b
        return tot / len(data)

    p0 = np.zeros(7)
    l0 = loss(p0)
    res = minimize(loss, p0, method="Powell", options={"maxiter": 4000, "xtol": 1e-4, "ftol": 1e-5})
    p = res.x
    C.log(LOG, f"loss before {l0:.3f} px, after {res.fun:.3f} px, evals {res.nfev}, scale {np.exp(p[0]):.5f}, "
               f"rot {np.degrees(np.linalg.norm(p[1:4])):.3f} deg, shift {p[4:7].tolist()}")
    Wa = apply(p, W, c0)
    ious = {}
    for i in range(16):
        sil = C.silhouette(Wa, T, cams[i])
        sil0 = C.silhouette(W, T, cams[i])
        ious[i] = {"before": C.iou(sil0, C.mask(i)), "after": C.iou(sil, C.mask(i)), "held_out": i in C.HELD_OUT}
        if i in (0, 3, 7):
            vis = np.zeros((512, 512, 3), np.uint8)
            vis[C.mask(i)] = (0, 255, 0)
            vis[sil] = (vis[sil] * 0.5 + np.array((0, 0, 255)) * 0.5).astype(np.uint8)
            cv2.imwrite(os.path.join(C.RES, f"truth_align_{i:03d}.png"), vis)
    # truth in mm, project axes (+Y up, front +Z, temples -Z, +X wearer's left).
    # Blender world: Z up. Long horizontal axis of the frame = front width; the other = depth.
    ext = Wa.max(0) - Wa.min(0)
    depth_ax = 0 if ext[0] < ext[1] else 1
    d = Wa[:, depth_ax]
    lo_end = Wa[d < d.min() + 5 * C.SCALE]       # 5 mm slices at both ends
    hi_end = Wa[d > d.max() - 5 * C.SCALE]
    zext = lambda Q: Q[:, 2].max() - Q[:, 2].min()   # noqa: E731
    sign = 1.0 if zext(hi_end) > zext(lo_end) else -1.0   # the front is the tall end
    Zp = np.zeros(3); Zp[depth_ax] = sign
    Yp = np.array([0.0, 0.0, 1.0])
    Xp = np.cross(Yp, Zp)
    A = np.vstack([Xp, Yp, Zp])
    center = 0.5 * (Wa.max(0) + Wa.min(0))
    mm_per_ru = C.MM_PER_RENDER_UNIT / float(np.exp(p[0]))
    Vp = (Wa - center) @ A.T * mm_per_ru / 1000.0
    C.write_glb(os.path.join(C.RES, "truth_mm.glb"), [{"name": "scan", "positions": Vp, "triangles": T, "material": 0}],
                [{"name": "scan", "pbrMetallicRoughness": {"baseColorFactor": [0.5, 0.4, 0.7, 1]}}],
                asset_note="item 5 truth: OmniObject3D glasses_002 scan, metres, project axes")
    out_proj = {"A_render_to_project": A.tolist(), "center_render": center.tolist(), "mm_per_render_unit_renders": mm_per_ru,
                "truth_extent_mm_project_xyz": ((Vp.max(0) - Vp.min(0)) * 1000).tolist(),
                "front_end_zext_mm": [float(zext(lo_end) * mm_per_ru), float(zext(hi_end) * mm_per_ru)]}
    C.log(LOG, f"project frame: {out_proj}")
    out = {**out_proj,"params": p.tolist(), "scale": float(np.exp(p[0])), "rot_deg": float(np.degrees(np.linalg.norm(p[1:4]))),
           "shift_render_units": p[4:7].tolist(), "c0": c0.tolist(), "loss_before_px": float(l0), "loss_after_px": float(res.fun),
           "iou": ious, "seconds": time.time() - t0, "mm_per_render_unit_glb": C.MM_PER_RENDER_UNIT}
    with open(os.path.join(C.RES, "truth_alignment.json"), "w", encoding="utf-8") as f:
        json.dump(out, f, indent=1)
    for i, v in ious.items():
        C.log(LOG, f"view {i:2d} held_out={v['held_out']} IoU before {v['before']:.3f} after {v['after']:.3f}")
    C.log(LOG, f"end align_truth {time.time() - t0:.1f} s")


if __name__ == "__main__":
    main()
