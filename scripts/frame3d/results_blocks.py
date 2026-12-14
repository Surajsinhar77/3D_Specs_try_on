"""Collect the judging results of one method into plain-text blocks (no tables) for the research file,
and one CSV with every number. Reads results/frame3d/eval/<method>_judging_<cond>_<ID>/summary.json and
results/frame3d/<method>/judging/<cond>/<ID>_time.json.
Usage: python results_blocks.py METHOD   -> prints blocks; writes results/frame3d/<METHOD>_judging_summary.csv"""
import csv
import json
import os
import sys

PROJECT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
R = os.path.join(PROJECT, "results", "frame3d")
method = sys.argv[1]
conds = sys.argv[2].split(",") if len(sys.argv) > 2 else ["clean", "degraded"]
rows = []
for cond in conds:
    for fid in ("J1", "J2", "J3", "J4"):
        tj = os.path.join(R, method, "judging", cond, f"{fid}_time.json")
        sj = os.path.join(R, "eval", f"{method}_judging_{cond}_{fid}", "summary_v2.json")
        t = json.load(open(tj, encoding="utf-8-sig")) if os.path.exists(tj) else None
        s = json.load(open(sj, encoding="utf-8")) if os.path.exists(sj) else None
        print(f"- {method.upper()} {fid} {cond} (synthetic renders):", end=" ")
        if t is None:
            print("NOT RUN")
            continue
        secs = t.get("wall_seconds")
        glb = os.path.join(R, method, "judging", cond, f"{fid}.glb")
        if s is None and t.get("exit") == 0 and os.path.exists(glb):
            print(f"3D file made ({secs:.1f} s) but no v2 measurement yet")
            continue
        if s is None or t.get("exit") != 0:
            print(f"FAILED (exit {t.get('exit')}, {secs:.1f} s); no 3D file; kept on record")
            rows.append({"method": method, "frame": fid, "condition": cond, "status": "FAILED", "seconds": secs})
            continue
        g, e, c, v, ch = s["geometry"], s["dim_errors_mm"], s["components"], s["visual"], s["checks"]
        fmt = lambda x: "n/a" if x is None else f"{x:+.2f}"  # noqa: E731
        notp = [k for k, st in c.items() if st not in ("present", "n/a")]
        failed = [k for k, st in ch.items() if st.startswith("FAIL")]
        print(f"time {secs:.1f} s; geometry Chamfer {g['chamfer_mm']:.3f} mm, H95 {g['h95_mm']:.2f} mm, max {g['hausdorff_mm']:.1f} mm, "
              f"F@0.5 {g['fscore_0.5']:.3f}, F@1 {g['fscore_1.0']:.3f}; dimension errors (mm) A {fmt(e['A'])}, B {fmt(e['B'])}, "
              f"DBL {fmt(e['DBL'])}, front width {fmt(e['front_width'])}, temple {fmt(e['temple_L15'])}, rim {fmt(e['rim_thickness'])}, "
              f"front depth {fmt(e['front_depth'])}, overall depth {fmt(e['overall_depth'])}; components not present: "
              f"{', '.join(f'{k} {c[k]}' for k in notp) or 'none'}; visual (held-out views) silhouette IoU min {v['min_iou']:.3f} "
              f"mean {v['mean_iou']:.3f}, SSIM min {v['min_ssim']:.3f} mean {v['mean_ssim']:.3f}; file {s['glb_bytes']:,} bytes, "
              f"{s['triangles']:,} triangles; limits failed: {', '.join(failed) or 'none'}; PASSED ALL: {'yes' if s['passed_all'] else 'no'}")
        rows.append({"method": method, "frame": fid, "condition": cond, "status": "ok", "seconds": secs, **{f"geo_{k}": x for k, x in g.items()},
                     **{f"err_{k}": x for k, x in e.items()}, **{f"comp_{k}": x for k, x in c.items()},
                     **{f"vis_{k}": x for k, x in v.items() if k != "per_view"}, "glb_bytes": s["glb_bytes"], "triangles": s["triangles"],
                     "failed_limits": " ".join(failed), "passed_all": s["passed_all"]})
keys = []
for r in rows:
    for k in r:
        if k not in keys:
            keys.append(k)
with open(os.path.join(R, f"{method}_judging_summary_v2.csv"), "w", newline="", encoding="utf-8") as f:
    w = csv.DictWriter(f, fieldnames=keys)
    w.writeheader()
    w.writerows(rows)
