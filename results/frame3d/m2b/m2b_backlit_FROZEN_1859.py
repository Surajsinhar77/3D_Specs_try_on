"""Method M2b of r21: visual hull from a BACKLIT turntable capture (white glowing backdrop, dark
room), as in the "backlit neutral background" of Fittingbox's patent US9357204B2 (desk-a 1.6).
Two carvings: (1) "all" = every pixel darker than the backdrop by more than T_ALL (frame + lenses);
(2) "frame" = pixels darker by more than T_DARK (opaque frame only; a clear or tinted lens lets the
backdrop through and stays lighter). Lens = all minus frame (split at x = 0 into left and right).
Inputs: the 49 backlit ring photos and plates (condition backlit / backlit_degraded), camera data,
one lit studio photo (r10_000) for the frame colour, the product-page frame type.
Lens tint: photo / plate inside the lens pixels of the backlit front-most view (backdrop seen through
the lens), in linear light.

Usage: python m2b_backlit.py ID CONDITION OUT_DIR    (CONDITION = backlit | backlit_degraded)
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

P = {"T_ALL": 12.0, "T_DARK": 120.0, "LEVELS": [1.2, 0.6, 0.3], "BOX_MM": [[-85, 85], [-40, 70], [-170, 15]], "SMOOTH": 1.0,
     "CLOSE": 3, "MISS_K": 2, "LENS_MIN_VOX": 2000}
P.update(json.loads(os.environ.get("M2B_PARAMS", "{}")))


def srgb_lin(c):
    c = np.asarray(c, float) / 255.0
    return np.where(c <= 0.04045, c / 12.92, ((c + 0.055) / 1.055) ** 2.4)


def sil_views(fid, condition, thr):
    out = []
    for v in cio.cameras()["ring"]:
        ph, pl = cio.photo(fid, v["name"], condition)
        d = (pl - ph).max(axis=2)                       # how much darker than the glowing backdrop
        m = (d > thr).astype(np.uint8)
        if P["CLOSE"] > 1:
            m = cv2.morphologyEx(m, cv2.MORPH_CLOSE, np.ones((P["CLOSE"], P["CLOSE"]), np.uint8))
        n, lab, st, _ = cv2.connectedComponentsWithStats(m, connectivity=8)
        keep = np.zeros(n, bool)
        keep[1:] = st[1:, cv2.CC_STAT_AREA] >= 30
        m = keep[lab].astype(np.uint8)
        dist = cv2.distanceTransform((m == 0).astype(np.uint8), cv2.DIST_L2, 3)
        out.append({"K": np.array(v["K"]), "R": np.array(v["R"]), "t": np.array(v["t"]), "dist": np.minimum(dist, 250).astype(np.uint8),
                    "w": v["w"], "h": v["h"], "name": v["name"]})
    return out


def keep_mask(pts_m, views, margin_m):
    misses = np.zeros(len(pts_m), np.int16)
    for v in views:
        pc = pts_m @ v["R"].T + v["t"]
        z = pc[:, 2]
        u = v["K"][0, 0] * pc[:, 0] / z + v["K"][0, 2]
        w = v["K"][1, 1] * pc[:, 1] / z + v["K"][1, 2]
        ui, wi = np.round(u).astype(np.int64), np.round(w).astype(np.int64)
        inside = (ui >= 0) & (ui < v["w"]) & (wi >= 0) & (wi < v["h"]) & (z > 0)
        d = np.zeros(len(pts_m), np.float32)
        d[inside] = v["dist"][wi[inside], ui[inside]]
        misses += (inside & (d > margin_m / z * v["K"][0, 0])).astype(np.int16)
    return misses < P["MISS_K"]


def carve(views):
    box = np.array(P["BOX_MM"], float)
    h = P["LEVELS"][0]
    axes = [np.arange(box[i, 0] + h / 2, box[i, 1], h) for i in range(3)]
    g = np.meshgrid(*axes, indexing="ij")
    cells = np.c_[g[0].ravel(), g[1].ravel(), g[2].ravel()]
    for li, h in enumerate(P["LEVELS"]):
        if li > 0:
            off = np.array([[dx, dy, dz] for dx in (-0.25, 0.25) for dy in (-0.25, 0.25) for dz in (-0.25, 0.25)]) * P["LEVELS"][li - 1]
            cells = (cells[:, None, :] + off[None, :, :]).reshape(-1, 3)
        margin = 0.0 if li == len(P["LEVELS"]) - 1 else h * math.sqrt(3) / 2
        keep = np.zeros(len(cells), bool)
        for a in range(0, len(cells), 400000):
            keep[a:a + 400000] = keep_mask(cells[a:a + 400000] / 1000.0, views, margin / 1000.0)
        cells = cells[keep]
    return cells


def mesh_from(vol, lo, h):
    if P["SMOOTH"] > 0:
        vol = ndimage.gaussian_filter(vol.astype(np.float32), P["SMOOTH"])
    verts, faces, _, _ = marching_cubes(vol, 0.5, spacing=(h, h, h))
    V = verts + lo
    return V, mk.fix_orientation(V, faces[:, ::-1].astype(np.int64), consistent=False)


def run(fid, condition, out_dir):
    t0 = time.time()
    all_cells = carve(sil_views(fid, condition, P["T_ALL"]))
    frame_cells = carve(sil_views(fid, condition, P["T_DARK"]))
    h = P["LEVELS"][-1]
    lo = all_cells.min(0) - 3 * h
    ia = np.round((all_cells - lo) / h).astype(np.int64)
    shape = ia.max(0) + 4
    va = np.zeros(shape, bool)
    va[ia[:, 0], ia[:, 1], ia[:, 2]] = True
    vf = np.zeros(shape, bool)
    fi = np.round((frame_cells - lo) / h).astype(np.int64)
    ok = np.all((fi >= 0) & (fi < shape), axis=1)
    vf[fi[ok, 0], fi[ok, 1], fi[ok, 2]] = True
    vl = va & ~ndimage.binary_dilation(vf, iterations=1)
    vl = ndimage.binary_opening(vl, iterations=1)
    t_carve = time.time() - t0
    parts = []
    Vf, Tf = mesh_from(vf, lo, h)
    parts.append({"name": "frame_hull", "positions": Vf / 1000.0, "triangles": Tf, "material": 0})
    xs = lo[0] + np.arange(shape[0]) * h
    lens_info = {}
    for key, sel in (("L", xs > 0), ("R", xs < 0)):
        part = vl.copy()
        part[~sel] = False
        lab, n = ndimage.label(part)
        if n == 0:
            lens_info[key] = "none"
            continue
        sizes = ndimage.sum(part, lab, range(1, n + 1))
        k = int(np.argmax(sizes)) + 1
        if sizes[k - 1] < P["LENS_MIN_VOX"]:
            lens_info[key] = f"too small ({int(sizes[k - 1])} voxels)"
            continue
        Vl, Tl = mesh_from(lab == k, lo, h)
        parts.append({"name": f"lens_{key}", "positions": Vl / 1000.0, "triangles": Tl, "material": 1})
        lens_info[key] = int(sizes[k - 1])
    # materials
    lit, lit_plate = cio.photo(fid, "r10_000", "clean" if condition == "backlit" else "degraded")
    m = (np.abs(lit - lit_plate).max(axis=2) > 40)
    col = srgb_lin(np.median(lit[m], axis=0)[::-1]) if m.any() else np.array([0.2, 0.2, 0.2])
    ftype = cio.PRODUCT[fid]["frame"]
    if ftype in ("metal", "rimless"):
        b = np.clip(col / max(col.max(), 1e-3) * 0.9, 0.05, 1)
        fmat = {"name": "m2b_metal", "pbrMetallicRoughness": {"baseColorFactor": b.tolist() + [1], "metallicFactor": 1.0, "roughnessFactor": 0.25}}
    else:
        fmat = {"name": "m2b_acetate", "pbrMetallicRoughness": {"baseColorFactor": np.clip(col, 0, 1).tolist() + [1], "metallicFactor": 0.0, "roughnessFactor": 0.25},
                "extensions": {"KHR_materials_clearcoat": {"clearcoatFactor": 1.0, "clearcoatRoughnessFactor": 0.05}}}
    ph, pl = cio.photo(fid, "r10_000", condition)
    dd = (pl - ph).max(axis=2)
    lensmask = (dd > P["T_ALL"]) & (dd < P["T_DARK"])
    lensmask = cv2.erode(lensmask.astype(np.uint8), np.ones((7, 7), np.uint8)) > 0
    T = np.clip(np.median(srgb_lin(ph[lensmask][:, ::-1]) / np.maximum(srgb_lin(pl[lensmask][:, ::-1]), 1e-4), axis=0) / 0.92, 0.02, 1.0) \
        if lensmask.sum() > 200 else np.ones(3)
    lext = {"KHR_materials_transmission": {"transmissionFactor": 1.0}, "KHR_materials_ior": {"ior": 1.5},
            "KHR_materials_volume": {"thicknessFactor": 0.002}}
    if T.min() < 0.95:
        lext["KHR_materials_volume"].update({"attenuationColor": T.tolist(), "attenuationDistance": 0.002})
    lmat = {"name": "m2b_lens", "pbrMetallicRoughness": {"baseColorFactor": [1, 1, 1, 1], "metallicFactor": 0.0, "roughnessFactor": 0.03}, "extensions": lext}
    exts = set(lext) | set(fmat.get("extensions", {}))
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, f"{fid}.glb")
    size = write_glb(path, parts, [fmat, lmat], exts, asset_note="r21 M2b backlit hull")
    info = {"id": fid, "condition": condition, "params": P, "voxels_all": int(len(all_cells)), "voxels_frame": int(len(frame_cells)),
            "lens_voxels": lens_info, "lens_transmission_rgb": T.tolist(), "seconds_carving": t_carve, "seconds_total": time.time() - t0,
            "triangles": int(sum(len(p["triangles"]) for p in parts)), "glb_bytes": size}
    with open(os.path.join(out_dir, f"{fid}_m2b.json"), "w", encoding="utf-8") as f:
        json.dump(info, f, indent=1)
    print(f"{fid} {condition}: {path} {size:,} bytes, lenses {lens_info}, T {np.round(T, 3).tolist()}, {info['seconds_total']:.1f} s")


if __name__ == "__main__":
    run(sys.argv[1], sys.argv[2], sys.argv[3])
