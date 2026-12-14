"""Checker v9: small extra reads.
1. Tuning re-measure: every *_compare.json with a *_compare_v2.json beside it: Chamfer and F@1 change.
2. Lens coverage in M2 J1/J2 clean (are the clear lenses missing?) and the components of M2b J4 backlit.
3. E.0b floors: Chamfer, H95, max, F-scores of the 7 v2 floor files.
Usage: python extra_v9.py RESULTS_FRAME3D_DIR"""
import glob
import json
import os
import sys

R = sys.argv[1]
mx_c, mx_f = 0.0, 0.0
n = 0
for v2 in sorted(glob.glob(os.path.join(R, "**", "*_compare_v2.json"), recursive=True)):
    v1 = v2.replace("_compare_v2.json", "_compare.json")
    if not os.path.exists(v1):
        print("no v1 for", os.path.relpath(v2, R))
        continue
    a = json.load(open(v1, encoding="utf-8"))["geometry_after_rigid_fit"]
    b = json.load(open(v2, encoding="utf-8"))["geometry_after_rigid_fit"]
    dc, df = abs(a["chamfer_mm"] - b["chamfer_mm"]), abs(a["fscore_1.0"] - b["fscore_1.0"])
    df5 = abs(a["fscore_0.5"] - b["fscore_0.5"])
    mx_c, mx_f = max(mx_c, dc), max(mx_f, df, df5)
    n += 1
    print(f"{os.path.relpath(v2, R)}: chamfer {a['chamfer_mm']:.3f} -> {b['chamfer_mm']:.3f}; F@1 {a['fscore_1.0']:.3f} -> {b['fscore_1.0']:.3f}")
print(f"pairs {n}; largest Chamfer change {mx_c:.3f} mm; largest F-score change {mx_f:.3f}")
for run in ("m2_judging_clean_J1", "m2_judging_clean_J2", "m2b_judging_backlit_J4", "m2b_judging_backlit_J1"):
    s = json.load(open(os.path.join(R, "eval", run, "summary_v2.json"), encoding="utf-8"))
    print(run, "coverage:", s["coverage"], "| components:", s["components"])
for f in sorted(glob.glob(os.path.join(R, "floor", "*_vs_itself_v2.json"))):
    g = json.load(open(f, encoding="utf-8"))["geometry_after_rigid_fit"]
    print(os.path.basename(f), {k: round(v, 3) for k, v in g.items() if k in ("chamfer_mm", "h95_mm", "hausdorff_mm", "fscore_0.5", "fscore_1.0")})
