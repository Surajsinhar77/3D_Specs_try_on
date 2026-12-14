"""Checker v9: re-apply r21's pass limits (P.7) to every judging result, from the raw numbers.

Reads results/frame3d/eval/<method>_judging_<cond>_<ID>/summary_v2.json (and summary.json if no v2)
and results/frame3d/<method>/judging/<cond>/<ID>_time.json. Recomputes each limit from the raw
numbers (not from r21's own "checks"), compares with r21's checks and passed_all, and prints
per-run facts used by sections S and R (budget, pieces, IoU / SSIM per view, time).
Usage: python limits_v9.py RESULTS_FRAME3D_DIR
"""
import glob
import json
import os
import sys

LIM = {"A": 0.5, "DBL": 0.5, "B": 0.5, "front_width": 0.5, "rim_thickness": 0.5, "front_depth": 0.5,
       "temple_L15": 2.0, "overall_depth": 2.0}


def main():
    root = sys.argv[1]
    runs = sorted(glob.glob(os.path.join(root, "eval", "*_judging_*")))
    n_pass = 0
    n_runs = 0
    mism = []
    all_ssim, budget = [], []
    for d in runs:
        name = os.path.basename(d)
        meth, rest = name.split("_judging_")
        cond, fid = rest.rsplit("_", 1)
        f = os.path.join(d, "summary_v2.json")
        ver = "v2"
        if not os.path.exists(f):
            f = os.path.join(d, "summary.json")
            ver = "v1"
        if not os.path.exists(f):
            print(f"{name}: NO SUMMARY")
            continue
        s = json.load(open(f))
        n_runs += 1
        tf = os.path.join(root, meth, "judging", cond, f"{fid}_time.json")
        secs = json.load(open(tf, encoding="utf-8-sig")).get("wall_seconds") if os.path.exists(tf) else None
        mine = {}
        de = s["dim_errors_mm"]
        rimless = s["components"].get("rim_L") == "n/a"
        for k, lim in LIM.items():
            v = de.get(k)
            if rimless and k in ("rim_thickness", "front_depth"):
                continue
            mine[k] = "pass" if (v is not None and abs(v) <= lim) else "FAIL"
        g = s["geometry"]
        mine["chamfer"] = "pass" if g["chamfer_mm"] <= 0.25 else "FAIL"
        mine["h95"] = "pass" if g["h95_mm"] <= 1.0 else "FAIL"
        mine["f05"] = "pass" if g["fscore_0.5"] >= 0.80 else "FAIL"
        mine["f10"] = "pass" if g["fscore_1.0"] >= 0.95 else "FAIL"
        comps = [v for v in s["components"].values() if v != "n/a"]
        mine["components"] = "pass" if all(v == "present" for v in comps) else "FAIL"
        pv = s["visual"]["per_view"]
        ious = [pv[v]["silhouette_iou"] for v in sorted(pv)]
        ssims = [pv[v]["ssim"] for v in sorted(pv)]
        all_ssim += ssims
        mine["visual_iou"] = "pass" if min(ious) >= 0.90 else "FAIL"
        mine["visual_ssim"] = "pass" if min(ssims) >= 0.90 else "FAIL"
        theirs = s.get("checks", {})
        mine["loads_in_threejs"] = theirs.get("loads_in_threejs", "?")
        t_ok = secs is not None and isinstance(secs, (int, float)) and secs <= 600
        mine_all = all(v == "pass" for v in mine.values()) and t_ok
        n_pass += mine_all
        diff = {k: (mine.get(k), theirs.get(k)) for k in set(mine) | set(theirs) if mine.get(k) != theirs.get(k)}
        if diff or mine_all != s.get("passed_all"):
            mism.append((name, diff, mine_all, s.get("passed_all")))
        faults = s.get("faults", {})
        pieces = {k: v.get("pieces") for k, v in faults.items()}
        wt = all(v.get("watertight") for v in faults.values()) if faults else None
        inb = s["glb_bytes"] <= 3_000_000 and s["triangles"] <= 150_000
        budget.append((name, inb, s["glb_bytes"], s["triangles"]))
        failed = sorted(k for k, v in mine.items() if v == "FAIL")
        print(f"{name} [{ver}] t={secs} chamfer={g['chamfer_mm']} f1={g['fscore_1.0']} "
              f"A={de.get('A')} DBL={de.get('DBL')} B={de.get('B')} temple={de.get('temple_L15')} "
              f"iou={min(ious):.3f}..{max(ious):.3f} ssim={min(ssims):.3f}..{max(ssims):.3f} "
              f"bytes={s['glb_bytes']} tri={s['triangles']} budget_ok={inb} watertight={wt} pieces={pieces} "
              f"fails={failed} passed_all={s.get('passed_all')}")
    tfiles = sorted(glob.glob(os.path.join(root, "m*", "judging", "*", "J*_time.json")))
    print(f"\njudging time files: {len(tfiles)}")
    for tf in tfiles:
        t = json.load(open(tf, encoding="utf-8-sig"))
        if t.get("exit") != 0:
            print("  NON-ZERO EXIT:", os.path.relpath(tf, root), t)
    print(f"runs with a summary: {n_runs}; passing every limit by my recomputation: {n_pass}")
    print(f"mismatches between my recomputation and r21's checks: {len(mism)}")
    for m in mism:
        print("  MISMATCH", m)
    print(f"per-view SSIM over all runs: {min(all_ssim):.3f} to {max(all_ssim):.3f} ({len(all_ssim)} views)")
    inb = [b for b in budget if b[1]]
    print(f"within 3 MB and 150,000 triangles: {len(inb)} of {len(budget)}")
    for b in inb:
        print("  ", b)


if __name__ == "__main__":
    main()
