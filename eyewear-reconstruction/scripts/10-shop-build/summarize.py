"""Item 10: summary numbers for one set and variant (protocol P.1/P.7).
Per judged dimension: n measured, median and worst absolute error over the measured frames, and how
many of ALL frames in the set are within 0.5 / 1.0 / 2.0 mm (a failed or not-measured frame counts as
NOT within). Also per shop, time, file size, triangles.

Usage: python summarize.py OUT_DIR SET VARIANT   -> prints and writes OUT_DIR/summary_<set>_<variant>.json
"""
import json
import os
import sys

import numpy as np

DIMS = {"F": ["A_boxed", "DBL_boxed", "B_boxed", "temple_iso", "A_visible", "DBL_visible", "B_visible"],
        "C": ["W", "B_boxed", "temple_iso", "B_visible", "A_boxed", "DBL_boxed"]}


def stats(frames, dim):
    n_all = len(frames)
    errs = [f["error_mm"].get(dim) for f in frames if f.get("status") == "built"]
    errs = [abs(e) for e in errs if e is not None]
    out = {"n_set": n_all, "n_measured": len(errs)}
    if errs:
        out.update({"median_abs": float(np.median(errs)), "worst_abs": float(max(errs))})
    for t in (0.5, 1.0, 2.0):
        out[f"within_{t}"] = int(sum(e <= t for e in errs))
    return out


def main(out_dir, which, variant):
    d = json.load(open(os.path.join(out_dir, f"set_{which}_{variant}.json"), encoding="utf-8"))
    fr = d["frames"]
    res = {"set": which, "variant": variant, "all": {}, "by_shop": {}}
    for dim in DIMS[variant]:
        res["all"][dim] = stats(fr, dim)
    for shop, pre in (("eyebuydirect", "ebd-"), ("zenni", "zenni-")):
        sub = [f for f in fr if f["id"].startswith(pre)]
        res["by_shop"][shop] = {dim: stats(sub, dim) for dim in DIMS[variant]}
    built = [f for f in fr if f.get("status") == "built"]
    res["built"] = len(built)
    res["failed"] = [{"id": f["id"], "reason": f["reason"]} for f in fr if f.get("status") != "built"]
    if built:
        res["seconds_build"] = {"median": float(np.median([f["seconds_build"] for f in built])), "max": float(max(f["seconds_build"] for f in built))}
        res["seconds_total_with_judging"] = {"max": float(max(f["seconds_total"] for f in built))}
        res["glb_bytes"] = {"min": int(min(f["glb_bytes"] for f in built)), "max": int(max(f["glb_bytes"] for f in built))}
        res["triangles"] = {"min": int(min(f["triangles"] for f in built)), "max": int(max(f["triangles"] for f in built))}
        res["temple_status"] = {f["id"]: f["temple_status"] for f in built}
    with open(os.path.join(out_dir, f"summary_{which}_{variant}.json"), "w", encoding="utf-8") as f:
        json.dump(res, f, indent=1)
    print(json.dumps(res, indent=1))


if __name__ == "__main__":
    main(sys.argv[1], sys.argv[2], sys.argv[3])
