"""Cross-method overview from the v2 judging summaries (results/frame3d/eval/<m>_judging_<cond>_<ID>/summary_v2.json)
and the run times (<m>/judging/<cond>/<ID>_time.json). Writes results/frame3d/methods_overview_v2.json and prints
one plain line per method and condition. Usage: python compare_methods.py"""
import json
import os

import numpy as np

PROJECT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
R = os.path.join(PROJECT, "results", "frame3d")
PLAN = {"m1": ["clean", "degraded"], "m2": ["clean", "degraded"], "m2b": ["backlit", "backlit_degraded"],
        "m5": ["clean", "degraded"], "m4": ["clean", "degraded"]}
out = {}
for m, conds in PLAN.items():
    for c in conds:
        rows = []
        for fid in ("J1", "J2", "J3", "J4"):
            tj = os.path.join(R, m, "judging", c, f"{fid}_time.json")
            sj = os.path.join(R, "eval", f"{m}_judging_{c}_{fid}", "summary_v2.json")
            t = json.load(open(tj, encoding="utf-8-sig")) if os.path.exists(tj) else None
            s = json.load(open(sj, encoding="utf-8")) if os.path.exists(sj) else None
            rows.append((fid, t, s))
        ok = [(f, t, s) for f, t, s in rows if s is not None]
        failed = [f for f, t, s in rows if t is not None and s is None and not os.path.exists(os.path.join(R, m, "judging", c, f"{f}.glb"))]
        pending = [f for f, t, s in rows if t is not None and s is None and os.path.exists(os.path.join(R, m, "judging", c, f"{f}.glb"))]
        notrun = [f for f, t, s in rows if t is None]
        if not ok and not failed:
            continue
        rec = {"runs_ok": [f for f, _, _ in ok], "failed": failed, "not_measured_v2_yet": pending, "not_run": notrun}
        if ok:
            ch = [s["geometry"]["chamfer_mm"] for _, _, s in ok]
            f1 = [s["geometry"]["fscore_1.0"] for _, _, s in ok]
            aerr = [s["dim_errors_mm"]["A"] for _, _, s in ok]
            derr = [s["dim_errors_mm"]["DBL"] for _, _, s in ok]
            iou = [s["visual"]["min_iou"] for _, _, s in ok]
            ssim = [s["visual"]["min_ssim"] for _, _, s in ok]
            secs = [t["wall_seconds"] for _, t, _ in ok]
            mb = [s["glb_bytes"] / 1e6 for _, _, s in ok]
            tris = [s["triangles"] for _, _, s in ok]
            passed = [f for f, _, s in ok if s["passed_all"]]
            rec.update({"chamfer_mm": dict(zip([f for f, _, _ in ok], ch)), "f1": dict(zip([f for f, _, _ in ok], f1)),
                        "A_err": dict(zip([f for f, _, _ in ok], aerr)), "DBL_err": dict(zip([f for f, _, _ in ok], derr)),
                        "min_iou": dict(zip([f for f, _, _ in ok], iou)), "min_ssim": dict(zip([f for f, _, _ in ok], ssim)),
                        "seconds": dict(zip([f for f, _, _ in ok], secs)), "glb_mb": dict(zip([f for f, _, _ in ok], mb)),
                        "triangles": dict(zip([f for f, _, _ in ok], tris)), "passed_all": passed,
                        "a_within_05": sum(1 for x in aerr if x is not None and abs(x) <= 0.5),
                        "dbl_within_05": sum(1 for x in derr if x is not None and abs(x) <= 0.5)})
            fmt = lambda d: ", ".join(f"{k} {v:.3f}" if isinstance(v, float) else f"{k} {v}" for k, v in d.items())  # noqa: E731
            print(f"{m} {c}: Chamfer {fmt(rec['chamfer_mm'])} | F@1 {fmt(rec['f1'])} | A err {fmt(rec['A_err'])} | DBL err {fmt(rec['DBL_err'])} "
                  f"| IoU min {fmt(rec['min_iou'])} | SSIM min {fmt(rec['min_ssim'])} | s {fmt(rec['seconds'])} | MB {fmt(rec['glb_mb'])} "
                  f"| passed all: {passed or 'none'} | failed: {failed or 'none'}")
        else:
            print(f"{m} {c}: no measured run; failed {failed}")
        out[f"{m}_{c}"] = rec
json.dump(out, open(os.path.join(R, "methods_overview_v2.json"), "w", encoding="utf-8"), indent=1, default=float)
