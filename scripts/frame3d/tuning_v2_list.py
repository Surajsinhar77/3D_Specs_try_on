"""List every tuning re-measure (<ID>_compare_v2.json) beside its v1 file (<ID>_compare.json) where that exists.
Writes results/frame3d/tuning_v2_list.json and prints one line per file. Usage: python tuning_v2_list.py"""
import glob
import json
import os

R = os.path.join(os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))), "results", "frame3d")
out = []
for p in sorted(glob.glob(os.path.join(R, "**", "*_compare_v2.json"), recursive=True)):
    g2 = json.load(open(p, encoding="utf-8"))
    v1p = p.replace("_compare_v2.json", "_compare.json")
    g1 = json.load(open(v1p, encoding="utf-8")) if os.path.exists(v1p) else None
    rel = os.path.relpath(p, R)
    a2 = g2["geometry_after_rigid_fit"]
    rec = {"file": rel, "v2": {k: round(a2[k], 3) for k in ("chamfer_mm", "h95_mm", "fscore_0.5", "fscore_1.0")}}
    if g1:
        a1 = g1["geometry_after_rigid_fit"]
        rec["v1"] = {k: round(a1[k], 3) for k in ("chamfer_mm", "h95_mm", "fscore_0.5", "fscore_1.0")}
    rec["components_not_present"] = [k for k, v in g2["components"].items() if v["state"] != "present"]
    out.append(rec)
    print(rel, "v2", rec["v2"], "v1", rec.get("v1", "none"))
json.dump(out, open(os.path.join(R, "tuning_v2_list.json"), "w", encoding="utf-8"), indent=1)
