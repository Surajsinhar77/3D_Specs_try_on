"""Tuning runs of a method on the TUNING frames only (T1, T2, T3; clean and/or degraded).
Usage: python tune.py METHOD SCRIPT LABEL PARAMS_JSON [FRAMES] [CONDITIONS]
  e.g. python tune.py m2 m2_visual_hull.py base '{}' T1,T2,T3 clean,degraded
The params go to the method through the environment variable <METHOD upper>_PARAMS.
Appends one line per run to results/frame3d/<METHOD>/tuning/tuning_log.csv (every run kept)."""
import csv
import json
import os
import subprocess
import sys
import time

S = os.path.dirname(os.path.abspath(__file__))
PROJECT = os.path.dirname(os.path.dirname(S))
R = os.path.join(PROJECT, "results", "frame3d")
method, script, label, params = sys.argv[1:5]
if params == "@":                              # params from work/frame3d-tmp/params_<method>_<label>.json (no shell quoting)
    params = open(os.path.join(PROJECT, "work", "frame3d-tmp", f"params_{method}_{label}.json"), encoding="utf-8").read().strip()
frames = sys.argv[5].split(",") if len(sys.argv) > 5 else ["T1", "T2", "T3"]
conds = sys.argv[6].split(",") if len(sys.argv) > 6 else ["clean", "degraded"]
for f in frames:
    assert f.startswith("T"), "tuning frames only"
env = dict(os.environ, **{f"{method.upper()}_PARAMS": params})
log = os.path.join(R, method, "tuning", "tuning_log.csv")
os.makedirs(os.path.dirname(log), exist_ok=True)
new = not os.path.exists(log)
with open(log, "a", newline="", encoding="utf-8") as fh:
    w = csv.writer(fh)
    if new:
        w.writerow(["time", "label", "params", "frame", "condition", "status", "seconds", "A", "B", "DBL", "front_width", "temple_L15",
                    "rim_thickness", "front_depth", "overall_depth", "chamfer", "h95", "f05", "f10", "components_not_present"])
    for fid in frames:
        for cond in conds:
            out = os.path.join(R, method, "tuning", label, cond)
            t0 = time.time()
            r = subprocess.run([sys.executable, os.path.join(S, script), fid, cond, out], env=env, capture_output=True, text=True)
            secs = round(time.time() - t0, 1)
            stamp = time.strftime("%H:%M:%S")
            if r.returncode != 0:
                msg = (r.stderr.strip().splitlines() or ["?"])[-1]
                print(fid, cond, "FAILED:", msg)
                w.writerow([stamp, label, params, fid, cond, "FAILED: " + msg, secs])
                fh.flush()
                continue
            js = os.path.join(out, f"{fid}_compare.json")
            r2 = subprocess.run([sys.executable, os.path.join(S, "measure.py"), "compare", os.path.join(R, "gt", fid, f"{fid}.glb"), "gt",
                                 os.path.join(out, f"{fid}.glb"), js], capture_output=True, text=True)
            if r2.returncode != 0:
                print(fid, cond, "MEASURE FAILED", r2.stderr[-300:])
                continue
            g = json.load(open(js, encoding="utf-8"))
            e = g["dim_errors_mm"]
            geo = g["geometry_after_rigid_fit"]
            bad = [k for k, v in g["components"].items() if v["state"] != "present" and not k.startswith("lens_") or (k.startswith("lens_opening") and v["state"] != "present")]
            row = [stamp, label, params, fid, cond, "ok", secs] + [None if e[k] is None else round(e[k], 2) for k in
                   ("A", "B", "DBL", "front_width", "temple_L15", "rim_thickness", "front_depth", "overall_depth")] + \
                  [round(geo["chamfer_mm"], 3), round(geo["h95_mm"], 3), round(geo["fscore_0.5"], 3), round(geo["fscore_1.0"], 3), " ".join(bad)]
            w.writerow(row)
            fh.flush()
            print(" ".join(str(x) for x in row[3:]))
