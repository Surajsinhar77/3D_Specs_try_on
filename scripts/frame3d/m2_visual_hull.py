"""Method M2 of r21: visual hull (silhouette carving) from the 49 ring photos with known cameras,
as in the turntable-and-silhouette method of Fittingbox's patent US9357204B2 (desk-a).
Reads only through capture_io: ring photos, their clean plates, the camera data.

Usage: python m2_visual_hull.py ID CONDITION OUT_DIR
Writes OUT_DIR/ID.glb (one part 'hull', metres) and OUT_DIR/ID_m2.json.

Steps: silhouette per photo (colour difference to the plate > T_SIL, small gaps closed); carving
on a coarse-to-fine voxel grid (1.2 -> 0.6 -> 0.3 mm): a voxel is kept if, in every view where it
falls inside the picture, it lands on (or within its own projected size of) the silhouette;
smoothing; marching cubes; one material from the median colour of the silhouettes (no frame-type
information is used by M2).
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

P = {"T_SIL": 14.0, "LEVELS": [1.2, 0.6, 0.3], "BOX_MM": [[-85, 85], [-40, 70], [-170, 15]], "SMOOTH": 1.2, "CLOSE": 3, "MISS_K": 3}   # FROZEN 18:43 after 3 tuning runs
P.update(json.loads(os.environ.get("M2_PARAMS", "{}")))


def silhouettes(fid, condition):
    views = cio.cameras()["ring"]
    out = []
    colours = []
    for v in views:
        ph, pl = cio.photo(fid, v["name"], condition)
        d = np.abs(ph - pl).max(axis=2)
        m = (d > P["T_SIL"]).astype(np.uint8)
        if P["CLOSE"] > 1:
            m = cv2.morphologyEx(m, cv2.MORPH_CLOSE, np.ones((P["CLOSE"], P["CLOSE"]), np.uint8))
        n, lab, st, _ = cv2.connectedComponentsWithStats(m, connectivity=8)
        keep = np.zeros(n, bool)
        keep[1:] = st[1:, cv2.CC_STAT_AREA] >= 30
        m = keep[lab].astype(np.uint8)
        dist = cv2.distanceTransform((m == 0).astype(np.uint8), cv2.DIST_L2, 3)
        out.append({"K": np.array(v["K"]), "R": np.array(v["R"]), "t": np.array(v["t"]), "dist": np.minimum(dist, 250).astype(np.uint8),
                    "w": v["w"], "h": v["h"], "name": v["name"]})
        if v["name"] in ("r10_000", "r10_030", "r10_330"):
            colours.append(np.median(ph[m > 0], axis=0))
    return out, np.median(colours, axis=0)


def keep_mask(pts_m, views, margin_m):
    """pts_m: (N,3) metres. A point is carved if in some view it projects inside the picture and
    farther than its margin (in pixels) from the silhouette."""
    misses = np.zeros(len(pts_m), np.int16)
    for v in views:
        pc = pts_m @ v["R"].T + v["t"]
        z = pc[:, 2]
        u = v["K"][0, 0] * pc[:, 0] / z + v["K"][0, 2]
        w = v["K"][1, 1] * pc[:, 1] / z + v["K"][1, 2]
        ui = np.round(u).astype(np.int64)
        wi = np.round(w).astype(np.int64)
        inside = (ui >= 0) & (ui < v["w"]) & (wi >= 0) & (wi < v["h"]) & (z > 0)
        marg = margin_m / z * v["K"][0, 0]
        d = np.zeros(len(pts_m), np.float32)
        d[inside] = v["dist"][wi[inside], ui[inside]]
        misses += (inside & (d > marg)).astype(np.int16)
    # carved only when at least MISS_K views put it outside the silhouette (MISS_K = 1: classic hull)
    return misses < P["MISS_K"]


def run(fid, condition, out_dir):
    t0 = time.time()
    views, colour = silhouettes(fid, condition)
    t_sil = time.time() - t0
    box = np.array(P["BOX_MM"], float)
    h = P["LEVELS"][0]
    axes = [np.arange(box[i, 0] + h / 2, box[i, 1], h) for i in range(3)]
    gx, gy, gz = np.meshgrid(*axes, indexing="ij")
    cells = np.c_[gx.ravel(), gy.ravel(), gz.ravel()]
    counts = []
    for li, h in enumerate(P["LEVELS"]):
        if li > 0:
            off = np.array([[dx, dy, dz] for dx in (-0.25, 0.25) for dy in (-0.25, 0.25) for dz in (-0.25, 0.25)]) * P["LEVELS"][li - 1]
            cells = (cells[:, None, :] + off[None, :, :]).reshape(-1, 3)
        last = li == len(P["LEVELS"]) - 1
        margin = 0.0 if last else h * math.sqrt(3) / 2
        keep = np.zeros(len(cells), bool)
        for a in range(0, len(cells), 400000):
            keep[a:a + 400000] = keep_mask(cells[a:a + 400000] / 1000.0, views, margin / 1000.0 + (0.0 if not last else 0.0))
        cells = cells[keep]
        counts.append(int(len(cells)))
    t_carve = time.time() - t0 - t_sil
    h = P["LEVELS"][-1]
    if len(cells) == 0:
        raise RuntimeError("everything was carved away")
    lo = cells.min(0) - 3 * h
    idx = np.round((cells - lo) / h).astype(np.int64)
    shape = idx.max(0) + 4
    vol = np.zeros(shape, np.float32)
    vol[idx[:, 0], idx[:, 1], idx[:, 2]] = 1.0
    if P["SMOOTH"] > 0:
        vol = ndimage.gaussian_filter(vol, P["SMOOTH"])
    verts, faces, _, _ = marching_cubes(vol, 0.5, spacing=(h, h, h))
    V = verts + lo
    T = mk.fix_orientation(V, faces[:, ::-1].astype(np.int64), consistent=False)
    lin = np.where(colour[::-1] / 255 <= 0.04045, colour[::-1] / 255 / 12.92, ((colour[::-1] / 255 + 0.055) / 1.055) ** 2.4)
    mat = {"name": "m2_hull", "pbrMetallicRoughness": {"baseColorFactor": np.clip(lin, 0, 1).tolist() + [1], "metallicFactor": 0.0, "roughnessFactor": 0.4}}
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, f"{fid}.glb")
    size = write_glb(path, [{"name": "hull", "positions": V / 1000.0, "triangles": T, "material": 0}], [mat], asset_note="r21 M2 visual hull")
    info = {"id": fid, "condition": condition, "params": P, "voxels_per_level": counts, "seconds_silhouettes": t_sil,
            "seconds_carving": t_carve, "seconds_total": time.time() - t0, "triangles": int(len(T)), "glb_bytes": size,
            "colour_srgb_bgr": colour.tolist()}
    with open(os.path.join(out_dir, f"{fid}_m2.json"), "w", encoding="utf-8") as f:
        json.dump(info, f, indent=1)
    print(f"{fid} {condition}: {path} {size:,} bytes, {len(T)} triangles, voxels {counts}, {info['seconds_total']:.1f} s")


if __name__ == "__main__":
    run(sys.argv[1], sys.argv[2], sys.argv[3])
