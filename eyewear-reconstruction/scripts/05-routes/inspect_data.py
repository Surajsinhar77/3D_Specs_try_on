"""Item 5: look at glasses_002 before any run: cameras, render alpha, GLB extent, and which axis
convention maps the GLB onto the renders (checked by projecting the GLB into the alpha masks).

Usage: python inspect_data.py
Writes results/05-routes/inspect.json and results/05-routes/inspect_overlay_<view>.png
"""
import json
import os
import sys

import cv2
import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import common as C  # noqa: E402


def main():
    os.makedirs(C.RES, exist_ok=True)
    cams = C.cameras()
    out = {"views": []}
    for c in cams:
        pos = c["center"]
        r = np.linalg.norm(pos)
        el = np.degrees(np.arcsin(pos[2] / r))
        az = np.degrees(np.arctan2(pos[1], pos[0]))
        out["views"].append({"i": c["i"], "file": c["file"], "radius": float(r), "elev_deg": float(el), "azim_deg": float(az),
                             "f_px": float(c["K"][0, 0])})
    img = cv2.imread(os.path.join(C.RENDERS, "000.png"), cv2.IMREAD_UNCHANGED)
    out["render_shape"] = list(img.shape)
    a = img[:, :, 3] if img.shape[2] == 4 else None
    out["alpha_values"] = None if a is None else [int(a.min()), int(a.max()), int((a > 0).sum()), int((a == 255).sum())]
    V, T = C.load_truth_render_units()
    out["glb_extent_render_units"] = (V.max(0) - V.min(0)).tolist()
    out["glb_min"] = V.min(0).tolist()
    out["glb_max"] = V.max(0).tolist()
    # try axis conventions: GLB (glTF, Y-up) -> Blender world (Z-up)
    convs = C.AXIS_CANDIDATES
    scores = {}
    for name, M in convs.items():
        W = V @ M.T
        ious = []
        for c in cams:
            mask = C.mask(c["i"])
            proj = C.render_points_mask(W, c, mask.shape)
            inter = np.logical_and(mask, proj).sum()
            uni = np.logical_or(mask, proj).sum()
            ious.append(inter / max(uni, 1))
        scores[name] = [float(np.mean(ious)), float(np.min(ious))]
    out["axis_iou_mean_min"] = scores
    best = max(scores, key=lambda k: scores[k][0])
    out["best_axis"] = best
    W = V @ convs[best].T
    for c in cams[:3]:
        mask = C.mask(c["i"])
        proj = C.render_points_mask(W, c, mask.shape)
        vis = np.zeros(mask.shape + (3,), np.uint8)
        vis[mask] = (0, 255, 0)
        vis[proj] = (vis[proj] * 0.5 + np.array((0, 0, 255)) * 0.5).astype(np.uint8)
        cv2.imwrite(os.path.join(C.RES, f"inspect_overlay_{c['i']:03d}.png"), vis)
    with open(os.path.join(C.RES, "inspect.json"), "w", encoding="utf-8") as f:
        json.dump(out, f, indent=1)
    print(json.dumps({k: v for k, v in out.items() if k != "views"}, indent=1))
    for v in out["views"]:
        print(v)


if __name__ == "__main__":
    main()
