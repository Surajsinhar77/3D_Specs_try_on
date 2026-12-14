"""Item 5, route A (baseline): r21's M2 visual hull, its own code (try-ON/scripts/frame3d/
m2_visual_hull.py, run() and keep_mask() unchanged), fed with the 12 BUILD views of glasses_002.

Only the input door is replaced: M2's silhouettes() (photo minus clean plate) becomes alpha > 127,
followed by M2's own post-processing (close 3 px, drop pieces under 30 px), and the cameras come
from transforms.json, converted to metres with the renders' mm per render unit (P.2 of the doc).
Working space for M2 = Blender world in mm. The box is +-80 mm (the dataset normalises objects to
+-0.4 render units; 0.43 x 159.8 = 69 mm, plus margin). After M2 writes its GLB, the mesh is moved
to project axes (common.render_to_project_m) and written again as <name>.glb.

Usage: python route_a_hull.py NAME MISS_K
Writes results/05-routes/route_a/<NAME>/<NAME>.glb, run.json; log logs/05-route-a-<NAME>.log
"""
import json
import os
import sys
import time

import cv2
import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import common as C  # noqa: E402
import m2_visual_hull as M2  # noqa: E402  (r21 code, via common's sys.path)


def main(name, miss_k):
    out_dir = os.path.join(C.RES, "route_a", name)
    os.makedirs(out_dir, exist_ok=True)
    LOG = os.path.join(C.ROOT, "logs", f"05-route-a-{name}.log")
    t0 = time.time()
    C.log(LOG, f"start route A {name}: r21 M2 frozen settings, MISS_K={miss_k}, build views {C.BUILD}")
    a = C.alignment()
    mm = a["mm_per_render_unit_renders"]
    cams = C.cameras()

    def silhouettes(fid, condition):
        out, cols = [], []
        for i in C.BUILD:
            cam = cams[i]
            m = C.mask(i).astype(np.uint8)
            if M2.P["CLOSE"] > 1:
                m = cv2.morphologyEx(m, cv2.MORPH_CLOSE, np.ones((M2.P["CLOSE"], M2.P["CLOSE"]), np.uint8))
            n, lab, st, _ = cv2.connectedComponentsWithStats(m, connectivity=8)
            keep = np.zeros(n, bool)
            keep[1:] = st[1:, cv2.CC_STAT_AREA] >= 30
            m = keep[lab].astype(np.uint8)
            dist = cv2.distanceTransform((m == 0).astype(np.uint8), cv2.DIST_L2, 3)
            out.append({"K": cam["K"], "R": cam["R"], "t": cam["t"] * mm / 1000.0,
                        "dist": np.minimum(dist, 250).astype(np.uint8), "w": cam["w"], "h": cam["h"], "name": f"v{i}"})
            ph = C.rgba(i)[:, :, :3].astype(np.float32)
            cols.append(np.median(ph[m > 0], axis=0))
        return out, np.median(cols, axis=0)

    M2.silhouettes = silhouettes
    M2.P["MISS_K"] = int(miss_k)
    M2.P["BOX_MM"] = [[-80, 80], [-80, 80], [-80, 80]]
    M2.run("glasses_002", "alpha", out_dir)
    raw = os.path.join(out_dir, "glasses_002.glb")
    g = C.read_glb(raw)
    p = g["parts"][0]
    Vr = p["positions"] * 1000.0 / mm                 # back to render units, Blender world
    Vp = C.render_to_project_m(Vr)
    mat = g["json"]["materials"]
    path = os.path.join(out_dir, f"{name}.glb")
    size = C.write_glb(path, [{"name": "hull", "positions": Vp, "triangles": p["triangles"], "material": 0}], mat,
                       asset_note="item 5 route A: r21 M2 visual hull, project axes, metres")
    os.remove(raw)
    secs = time.time() - t0
    mem = C.peak_mem_mb()
    info = json.load(open(os.path.join(out_dir, "glasses_002_m2.json"), encoding="utf-8"))
    run = {"name": name, "miss_k": int(miss_k), "seconds_total": secs, "m2_info": info, "glb": path, "glb_bytes": size,
           "triangles": int(len(p["triangles"])), "peak_memory": mem}
    with open(os.path.join(out_dir, "run.json"), "w", encoding="utf-8") as f:
        json.dump(run, f, indent=1, default=float)
    C.log(LOG, f"end route A {name}: {secs:.1f} s, {size:,} bytes, {len(p['triangles']):,} triangles, peak {mem}")


if __name__ == "__main__":
    main(sys.argv[1], sys.argv[2])
