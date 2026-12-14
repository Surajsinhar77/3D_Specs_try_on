"""r22: measures over a subset of a held-out run, chosen by eye (for example "photos where the copy's
front lies on the photo's rims", judged on the sheets). The subset is an input, recorded in OUT.

Usage: python subset_stats.py RUN_DIR OUT.json LABEL N [N ...]
"""
import json
import os
import sys

import numpy as np

run, out, label = sys.argv[1], sys.argv[2], sys.argv[3]
nums = sys.argv[4:]
rows = [json.load(open(os.path.join(run, f"pose_{n}.json"), encoding="utf-8")) for n in nums]
rows = [r for r in rows if "measures" in r]
res = {"run": run, "subset_label": label, "photos": nums, "n_with_pose": len(rows)}
for key in ("iou", "iou_tol2px", "mean_edge_dist_px", "mean_edge_dist_mm", "dist_model_to_photo_px", "dist_photo_to_model_px"):
    v = np.array([r["measures"][key] for r in rows], float)
    res[key] = {"median": float(np.median(v)), "min": float(v.min()), "max": float(v.max())} if len(v) else None
parts = {}
for name in ("rim_L", "rim_R", "bridge", "padarm_L", "padarm_R", "hinge_L", "hinge_R", "arm_L", "arm_R", "tip_L", "tip_R"):
    vals = [r["measures"]["components"][name]["median_dist_px"] for r in rows
            if name in r["measures"]["components"] and r["measures"]["components"][name]["median_dist_px"] is not None]
    parts[name] = {"views": len(vals), "median_of_medians_px": float(np.median(vals)) if vals else None,
                   "views_within_3px": int(sum(1 for x in vals if x <= 3.0))}
res["parts"] = parts
res["verdicts"] = {r["photo"][:3]: r["verdict"] for r in rows}
json.dump(res, open(out, "w", encoding="utf-8"), indent=1)
print(json.dumps(res, indent=1))
