"""Print a short summary of one evaluation folder and judge it against the pass limits of
protocol P.7 (fixed 17:30). Writes summary.json beside the inputs.
Usage: python summarize.py EVAL_DIR [METHOD_JSON_WITH_SECONDS]"""
import json
import os
import sys

d = sys.argv[1]
suf = sys.argv[2] if len(sys.argv) > 2 else ""   # "_v2" = measured with measure.py v2 (19:17 fix)
g = json.load(open(os.path.join(d, f"geometry_dims_components{suf}.json"), encoding="utf-8"))
v = json.load(open(os.path.join(d, "visual.json"), encoding="utf-8")) if os.path.exists(os.path.join(d, "visual.json")) else {}
geo = g["geometry_after_rigid_fit"]
err = g["dim_errors_mm"]
LIM = {"A": 0.5, "DBL": 0.5, "temple_L15": 2.0, "B": 0.5, "front_width": 0.5, "rim_thickness": 0.5,
       "front_depth": 0.5, "overall_depth": 2.0}
checks = {}
for k, lim in LIM.items():
    e = err.get(k)
    tv = g["dims_true"].get(k)
    if tv is None:
        checks[k] = "n/a"
    elif e is None:
        checks[k] = "FAIL (not measurable)"
    else:
        checks[k] = "pass" if abs(e) <= lim else "FAIL"
checks["chamfer"] = "pass" if geo["chamfer_mm"] <= 0.25 else "FAIL"
checks["h95"] = "pass" if geo["h95_mm"] <= 1.0 else "FAIL"
checks["f05"] = "pass" if geo["fscore_0.5"] >= 0.80 else "FAIL"
checks["f10"] = "pass" if geo["fscore_1.0"] >= 0.95 else "FAIL"
comp_items = ["rim_L", "rim_R", "lens_opening_L", "lens_opening_R", "bridge", "nose_pads", "hinge_L", "hinge_R", "arm_L", "arm_R"]
comps = {}
for c in comp_items:
    if c in g["components"]:
        comps[c] = g["components"][c]["state"]
    else:
        comps[c] = "n/a"
checks["components"] = "pass" if all(s in ("present", "n/a") for s in comps.values()) else "FAIL"
if v.get("min_iou") is not None:
    checks["visual_iou"] = "pass" if v["min_iou"] >= 0.90 else "FAIL"
    checks["visual_ssim"] = "pass" if v["min_ssim"] >= 0.90 else "FAIL"
else:
    checks["visual"] = "FAIL (no render)"
render_log = os.path.join(d, "render.log")
loads = os.path.exists(render_log) and "FAILED" not in open(render_log, encoding="utf-8", errors="ignore").read()
checks["loads_in_threejs"] = "pass" if loads else "FAIL"
out = {"geometry": {k: round(geo[k], 3) for k in ("chamfer_mm", "h95_mm", "hausdorff_mm", "fscore_0.5", "fscore_1.0", "precision_1.0", "recall_1.0")},
       "geometry_as_delivered_chamfer_mm": round(g["geometry_as_delivered"]["chamfer_mm"], 3),
       "rigid_fit_rotation_deg": round(g["rigid_fit"]["rotation_deg"], 2), "rigid_fit_shift_mm": [round(x, 2) for x in g["rigid_fit"]["t_mm"]],
       "dim_errors_mm": {k: (None if e is None else round(e, 2)) for k, e in err.items()},
       "dims_true": {k: (round(x, 2) if isinstance(x, float) else x) for k, x in g["dims_true"].items() if k in LIM},
       "components": comps, "coverage": {k: round(x.get("coverage_1mm", x.get("iou", 0)), 3) for k, x in g["components"].items()},
       "faults": g["recon_faults"], "triangles": g["recon_triangles"], "glb_bytes": g["recon_glb_bytes"],
       "visual": {"min_iou": v.get("min_iou"), "min_ssim": v.get("min_ssim"), "mean_iou": v.get("mean_iou"), "mean_ssim": v.get("mean_ssim"),
                  "per_view": v.get("views")},
       "checks": checks, "passed_all": all(c in ("pass", "n/a") for c in checks.values())}
json.dump(out, open(os.path.join(d, f"summary{suf}.json"), "w", encoding="utf-8"), indent=1)
print(json.dumps({k: out[k] for k in ("geometry", "dim_errors_mm", "components", "checks")}, indent=None))
print("visual:", {k: (round(x, 3) if isinstance(x, float) else x) for k, x in out["visual"].items() if k != "per_view"}, "passed_all:", out["passed_all"])
