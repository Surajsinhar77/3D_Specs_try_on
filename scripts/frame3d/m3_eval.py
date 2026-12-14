"""Judge M3's 3D points against the true surface (points only, no file, so only part of the five
measures applies): precision = share of points within 0.5 / 1.0 mm of the true surface; coverage =
share of the (visible) true surface within 1.0 mm of any point; mean point error.
Usage: python m3_eval.py ID POINTS.npy OUT.json"""
import json
import os
import sys

import numpy as np
from scipy.spatial import cKDTree

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import measure as ms  # noqa: E402
import meshkit as mk  # noqa: E402

PROJECT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
fid, pts_path, out = sys.argv[1:4]
if fid == "J4":
    G = ms.load(os.path.join(PROJECT, "work", "downloads", "sunglasses-khronos", "SunglassesKhronos.glb"), "j4")
else:
    G = ms.load(os.path.join(PROJECT, "results", "frame3d", "gt", fid, f"{fid}.glb"), "gt")
gp, gown, _ = ms.sample(G, 1500000, seed=12)
closed = [mk.mesh_faults(p["V"], p["T"], weld_tol=1e-4)["watertight"] for p in G]
Gocc = [p if c else {"V": np.zeros((3, 3)), "T": np.array([[0, 1, 2]])} for p, c in zip(G, closed)]
hid = ms.hidden_mask(Gocc, gp, gown)
gp = gp[~hid]
P = np.load(pts_path)
res = {"id": fid, "points": int(len(P))}
if len(P):
    d, _ = cKDTree(gp).query(P)
    res.update({"precision_0.5": float((d < 0.5).mean()), "precision_1.0": float((d < 1.0).mean()), "mean_error_mm": float(d.mean()),
                "median_error_mm": float(np.median(d))})
    sub = gp[np.random.default_rng(3).choice(len(gp), 200000, replace=False)]
    dc, _ = cKDTree(P).query(sub)
    res["coverage_1.0"] = float((dc < 1.0).mean())
else:
    res.update({"precision_0.5": None, "precision_1.0": None, "coverage_1.0": 0.0})
json.dump(res, open(out, "w", encoding="utf-8"), indent=1)
print(json.dumps(res))
