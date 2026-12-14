"""Method M5 of r21: M2's visual hull for the frame, plus lenses put into the hull's own lens
openings (for clear lenses the silhouettes do not contain the lens, so the hull has open rims).
Inputs: the same as M2 (ring photos, plates, camera data) plus the product-page lens type.

Usage: python m5_hull_lenses.py ID CONDITION OUT_DIR
Lens step: project the hull's front part (z within 15 mm of its front-most point) from the front on a
0.1 mm grid; enclosed empty regions of at least 200 mm^2, one per side, are the lens openings; a plane
is fitted to the hull points around each opening's edge (a 1.5 mm band); the lens is the opening
extruded 2 mm thick, centred on that plane. For tinted lenses the hull already holds the lens volume,
so nothing is added (and the lens is not a separate part: a known limit of this method).
"""
import json
import os
import sys
import time

import cv2
import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import capture_io as cio  # noqa: E402
import m2_visual_hull as m2  # noqa: E402
from glb_io import read_glb, write_glb  # noqa: E402
from m1_parametric import extrude_mask  # noqa: E402

LENS_T = 2.0
GRID = 0.1


def run(fid, condition, out_dir):
    t0 = time.time()
    tmp = os.path.join(out_dir, "_hull")
    m2.run(fid, condition, tmp)
    g = read_glb(os.path.join(tmp, f"{fid}.glb"))
    V = g["parts"][0]["positions"] * 1000.0
    T = g["parts"][0]["triangles"]
    hull_mat = g["json"]["materials"][0]
    zmax = V[:, 2].max()
    front = T[(V[T][:, :, 2].max(1) >= zmax - 15.0)]
    tri2 = V[front][:, :, :2]
    lo = tri2.reshape(-1, 2).min(0) - 2
    hi = tri2.reshape(-1, 2).max(0) + 2
    shape = (int((hi[1] - lo[1]) / GRID) + 1, int((hi[0] - lo[0]) / GRID) + 1)
    img = np.zeros(shape, np.uint8)
    pts = np.round((tri2 - lo) / GRID * 16).astype(np.int32)
    for t in pts:
        cv2.fillConvexPoly(img, t, 1, lineType=cv2.LINE_8, shift=4)
    inv = (img == 0).astype(np.uint8)
    n, lab, st, cen = cv2.connectedComponentsWithStats(inv, connectivity=4)
    holes = []
    for k in range(1, n):
        x, y, w, h, a = st[k]
        if x == 0 or y == 0 or x + w >= shape[1] or y + h >= shape[0] or a * GRID * GRID < 200:
            continue
        holes.append((k, a, lo[0] + cen[k][0] * GRID))
    parts = [{"name": "frame_hull", "positions": V / 1000.0, "triangles": T, "material": 0}]
    lens_type = cio.PRODUCT[fid]["lens"]
    added = []
    if lens_type == "clear":
        for side, key in ((1, "L"), (-1, "R")):
            c = [h for h in holes if h[2] * side > 0]
            if not c:
                continue
            k = max(c, key=lambda h: h[1])[0]
            m = (lab == k).astype(np.uint8)
            ring = cv2.dilate(m, np.ones((31, 31), np.uint8)) - m          # 1.5 mm band around the opening
            ys, xs = np.nonzero(ring)
            bx, by = lo[0] + xs * GRID, lo[1] + ys * GRID
            # hull points near the band (front part only)
            sel = V[V[:, 2] >= zmax - 15.0]
            from scipy.spatial import cKDTree
            tr = cKDTree(np.c_[bx, by])
            d, _ = tr.query(sel[:, :2])
            near = sel[d < GRID * 1.5]
            if len(near) < 50:
                continue
            A = np.c_[np.ones(len(near)), near[:, 0], near[:, 1]]
            coef = np.linalg.lstsq(A, near[:, 2], rcond=None)[0]
            Vl, Tl = extrude_mask(m.astype(np.float32), lo, GRID, LENS_T, 0.8)
            Vl[:, 2] = Vl[:, 2] + LENS_T / 2 + coef[0] + coef[1] * Vl[:, 0] + coef[2] * Vl[:, 1]
            parts.append({"name": f"lens_{key}", "positions": Vl / 1000.0, "triangles": Tl, "material": 1})
            added.append(key)
    lens_mat = {"name": "m5_lens_clear", "pbrMetallicRoughness": {"baseColorFactor": [1, 1, 1, 1], "metallicFactor": 0.0, "roughnessFactor": 0.03},
                "extensions": {"KHR_materials_transmission": {"transmissionFactor": 1.0}, "KHR_materials_ior": {"ior": 1.5},
                               "KHR_materials_volume": {"thicknessFactor": LENS_T / 1000.0}}}
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, f"{fid}.glb")
    size = write_glb(path, parts, [hull_mat, lens_mat], {"KHR_materials_transmission", "KHR_materials_ior", "KHR_materials_volume"},
                     asset_note="r21 M5 hull + lenses")
    info = {"id": fid, "condition": condition, "lens_type": lens_type, "lenses_added": added, "holes_found": len(holes),
            "seconds_total": time.time() - t0, "glb_bytes": size, "triangles": int(sum(len(p["triangles"]) for p in parts))}
    with open(os.path.join(out_dir, f"{fid}_m5.json"), "w", encoding="utf-8") as f:
        json.dump(info, f, indent=1)
    print(f"{fid} {condition}: {path} {size:,} bytes, lenses added {added}, {info['seconds_total']:.1f} s")


if __name__ == "__main__":
    run(sys.argv[1], sys.argv[2], sys.argv[3])
