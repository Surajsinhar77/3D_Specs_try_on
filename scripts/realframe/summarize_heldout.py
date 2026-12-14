"""r22: summary of a held-out pose-fit run (measures 1, 3, 5 of the research file A.4 / A.5).

Usage: python summarize_heldout.py RUN_DIR OUT.json

- verdict counts (fits / rough / fails / pose not found), the share that "fits" against the 75% pass
  limit of A.5;
- IoU, IoU with 2 px tolerance, mean edge distance (px, mm): median and range over the photos with a
  pose;
- components (rule A.4.3): a part matches in a view if at least 30 of its pixels are in the compared
  region and their median distance to the photo's frame pixels is at most 3 px; present = matches in
  at least half of the views where it is in the region (at least 2 views); distorted = fewer than
  half; not checkable = in the region in fewer than 2 views. Parts not in the silhouette (lenses, nose
  pads) are judged elsewhere.
"""
import glob
import json
import os
import sys

import numpy as np

GROUPS = {"rim_L": ["rim_L"], "rim_R": ["rim_R"], "bridge": ["bridge"], "pad_arms (nose-pad arms)": ["padarm_L", "padarm_R"],
          "hinge_L": ["hinge_L"], "hinge_R": ["hinge_R"], "arm_L (with tip)": ["arm_L", "tip_L"], "arm_R (with tip)": ["arm_R", "tip_R"]}


def main():
    run, out = sys.argv[1], sys.argv[2]
    rows = []
    for p in sorted(glob.glob(os.path.join(run, "pose_*.json"))):
        rows.append(json.load(open(p, encoding="utf-8")))
    n = len(rows)
    verdicts = {}
    for r in rows:
        v = r.get("verdict", "?")
        verdicts[v] = verdicts.get(v, 0) + 1
    posed = [r for r in rows if "measures" in r]
    def stat(key):
        vals = np.array([r["measures"][key] for r in posed], float)
        vals = vals[np.isfinite(vals)]
        if len(vals) == 0:
            return None
        return {"median": float(np.median(vals)), "min": float(vals.min()), "max": float(vals.max()), "n": int(len(vals))}
    comp = {}
    for g, names in GROUPS.items():
        visible, match = 0, 0
        per = []
        for r in posed:
            cs = r["measures"]["components"]
            px = sum(cs.get(nm, {}).get("px_in_region", 0) for nm in names)
            meds = [cs[nm]["median_dist_px"] for nm in names if nm in cs and cs[nm]["median_dist_px"] is not None]
            if px >= 30 and meds:
                visible += 1
                md = float(np.median(meds))
                per.append((r["photo"][:3], round(md, 2)))
                if md <= 3.0:
                    match += 1
        if visible < 2:
            status = "not checkable (in the compared region in fewer than 2 posed views)"
        elif match * 2 >= visible:
            status = "present"
        else:
            status = "distorted"
        comp[g] = {"views_in_region": visible, "views_matching": match, "status": status, "per_view_median_px": per}
    res = {"run": run, "photos": n, "verdicts": verdicts, "posed": len(posed),
           "share_fits": verdicts.get("fits", 0) / n if n else None, "pass_limit_share_fits": 0.75,
           "shape_passes": (verdicts.get("fits", 0) / n >= 0.75) if n else None,
           "iou": stat("iou"), "iou_tol2px": stat("iou_tol2px"), "mean_edge_dist_px": stat("mean_edge_dist_px"),
           "mean_edge_dist_mm": stat("mean_edge_dist_mm"), "components": comp,
           "per_photo": [{"photo": r["photo"], "verdict": r.get("verdict"), "iou": r.get("measures", {}).get("iou"),
                          "iou_tol2px": r.get("measures", {}).get("iou_tol2px"), "edge_mm": r.get("measures", {}).get("mean_edge_dist_mm"),
                          "rim_within_2px": r.get("rim_within_2px"), "rim_points": r.get("rim_points"),
                          "symmetric_choice": r.get("symmetric_choice"), "note": r.get("note")} for r in rows]}
    with open(out, "w", encoding="utf-8") as f:
        json.dump(res, f, indent=1)
    print(json.dumps({k: res[k] for k in ("photos", "verdicts", "posed", "share_fits", "shape_passes", "iou", "iou_tol2px",
                                          "mean_edge_dist_px", "mean_edge_dist_mm")}, indent=1))
    for g, c in comp.items():
        print(g, c["status"], c["views_matching"], "/", c["views_in_region"], c["per_view_median_px"])


if __name__ == "__main__":
    main()
