"""Tuning runs of M1 on the TUNING frames only (T1, T2, T3; clean and degraded).
Usage: python tune_m1.py LABEL '{"T_OBJ": 20}'
Writes results/frame3d/m1/tuning/<LABEL>/... and appends one line per run to
results/frame3d/m1/tuning/tuning_log.csv (every tuning run is kept)."""
import csv
import json
import os
import subprocess
import sys
import time

S = os.path.dirname(os.path.abspath(__file__))
PROJECT = os.path.dirname(os.path.dirname(S))
R = os.path.join(PROJECT, "results", "frame3d")
label, params = sys.argv[1], sys.argv[2]
env = dict(os.environ, M1_PARAMS=params)
log = os.path.join(R, "m1", "tuning", "tuning_log.csv")
os.makedirs(os.path.dirname(log), exist_ok=True)
new = not os.path.exists(log)
with open(log, "a", newline="", encoding="utf-8") as f:
    w = csv.writer(f)
    if new:
        w.writerow(["time", "label", "params", "frame", "condition", "status", "A", "B", "DBL", "front_width", "temple_L15", "rim_thickness",
                    "front_depth", "overall_depth", "chamfer", "h95", "f05", "f10", "components_not_present"])
    for fid in ("T1", "T2", "T3"):
        for cond in ("clean", "degraded"):
            out = os.path.join(R, "m1", "tuning", label, cond)
            r = subprocess.run([sys.executable, os.path.join(S, "m1_parametric.py"), fid, cond, out], env=env, capture_output=True, text=True)
            stamp = time.strftime("%H:%M:%S")
            if r.returncode != 0:
                msg = (r.stderr.strip().splitlines() or ["?"])[-1]
                print(fid, cond, "FAILED:", msg)
                w.writerow([stamp, label, params, fid, cond, "FAILED: " + msg])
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
            row = [stamp, label, params, fid, cond, "ok"] + [None if e[k] is None else round(e[k], 2) for k in
                   ("A", "B", "DBL", "front_width", "temple_L15", "rim_thickness", "front_depth", "overall_depth")] + \
                  [round(geo["chamfer_mm"], 3), round(geo["h95_mm"], 3), round(geo["fscore_0.5"], 3), round(geo["fscore_1.0"], 3), " ".join(bad)]
            w.writerow(row)
            print(" ".join(str(x) for x in row[3:]))
