"""Item 5: measure a reconstruction against the truth with r21's measure.py, unchanged.
Only two adaptations, both outside measure.py:
  1. measure.py keeps a cache under <its folder>/../../results/frame3d/gt/_hidden_cache, which is in
     try-ON's results (not ours). Its module __file__ is pointed into work/05-tmp so the cache lands
     there (deleted at the end). The measuring code itself is not touched.
  2. The truth scan is one mesh (no part names), so measure.py's parts checklist has only "scan".
     A REGION checklist is added here (my own split, JUDGEMENT, fixed before any route ran):
     front region = z >= zmax - 15 mm (measure.py's own front rule); in it rim_R x < -10 mm, bridge
     |x| <= 10 mm, rim_L x > 10 mm; behind it temple_R x < 0, temple_L x > 0; hinge_L/R = points with
     zmax - 25 <= z < zmax - 10 and |x| >= 0.8 * half width. Coverage = share of the truth region's
     points within 1.0 mm of the reconstruction after measure.py's rigid fit; present >= 0.90,
     distorted 0.50 to 0.90, missing < 0.50 (r21 P.6.3 thresholds). Nose pads: the scan has no
     separate pads (moulded plastic front), so "not applicable".

Usage: python measure_wrap.py RECON.glb OUT.json      (truth = results/05-routes/truth_mm.glb)
"""
import json
import os
import sys

import numpy as np
from scipy.spatial import cKDTree

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import common as C  # noqa: E402
import measure as M  # noqa: E402  (r21, try-ON/scripts/frame3d/measure.py, via common's sys.path)

M.__file__ = os.path.join(C.ROOT, "work", "05-tmp", "a", "b", "measure.py")
TRUTH = os.path.join(C.RES, "truth_mm.glb")


def regions(P, zmax, halfw):
    x, z = P[:, 0], P[:, 2]
    front = z >= zmax - 15
    out = {"rim_R": front & (x < -10), "bridge": front & (np.abs(x) <= 10), "rim_L": front & (x > 10),
           "temple_R": ~front & (x < 0), "temple_L": ~front & (x > 0)}
    hz = (z >= zmax - 25) & (z < zmax - 10)
    out["hinge_R"] = hz & (x <= -0.8 * halfw)
    out["hinge_L"] = hz & (x >= 0.8 * halfw)
    return out


def main(recon, out_path):
    o = M.compare(TRUTH, "recon", recon, out_path)
    G = M.load(TRUTH)
    Rr = M.load(recon)
    gp, _, _ = M.sample(G, 200000, seed=21)
    rp, _, _ = M.sample(Rr, 600000, seed=22)
    R = np.array(o["rigid_fit"]["R"])
    t = np.array(o["rigid_fit"]["t_mm"])
    rp = rp @ R.T + t
    d, _ = cKDTree(rp).query(gp, distance_upper_bound=5.0)
    allV = np.vstack([p["V"] for p in G])
    zmax = allV[:, 2].max()
    halfw = o["dims_true"]["halfw"]
    comps = {}
    for name, m in regions(gp, zmax, halfw).items():
        cov = float((d[m] <= 1.0).mean()) if m.any() else 0.0
        comps[name] = {"coverage_1mm": cov, "points": int(m.sum()),
                       "state": "present" if cov >= 0.9 else ("distorted" if cov >= 0.5 else "missing")}
    o["region_components"] = comps
    o["region_rule"] = "item 5 measure_wrap.py docstring (JUDGEMENT, fixed before any route ran)"
    with open(out_path, "w", encoding="utf-8") as f:
        json.dump(o, f, indent=1)
    g = o["geometry_after_rigid_fit"]
    print(json.dumps({"chamfer": g["chamfer_mm"], "h95": g["h95_mm"], "f05": g["fscore_0.5"], "f1": g["fscore_1.0"],
                      "dim_errors_mm": o["dim_errors_mm"], "dims_true": {k: o["dims_true"].get(k) for k in ("A", "B", "DBL", "front_width", "temple_L15", "rim_thickness", "front_depth", "overall_depth")},
                      "dims_recon": {k: o["dims_recon"].get(k) for k in ("A", "B", "DBL", "front_width", "temple_L15")},
                      "regions": {k: (round(v["coverage_1mm"], 3), v["state"]) for k, v in comps.items()},
                      "lens_openings": {k: (round(v["iou"], 3), v["state"]) for k, v in o["components"].items() if k.startswith("lens_opening")},
                      "triangles": o["recon_triangles"], "bytes": o["recon_glb_bytes"]}, indent=1, default=float))


if __name__ == "__main__":
    main(sys.argv[1], sys.argv[2])
