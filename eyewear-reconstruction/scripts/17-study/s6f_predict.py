"""Study 17, S6 production test (research/17-study.md 5b, last rule): can seller sizes predict a photo-derived value
better than the plain median? Leave-one-out over all measured true-side frames of the given mirror sets.
Targets: single_arm_mm (s4_side_values), tip_direct_mm (s6e_side_tip). Predictors, one at a time and all together:
lens width A, lens height B, bridge DBL, temple length L, weight (seller). Model: least squares with intercept.
Usage: python s6f_predict.py OUT.json SET [SET ...]    (reads only the mirror sets; writes OUT.json)
"""
import json
import pathlib
import re
import statistics as st
import sys

import numpy as np

ER = pathlib.Path(__file__).resolve().parents[2]


def num(x):
    m = re.search(r"\d+(\.\d+)?", str(x)) if x is not None else None
    return float(m.group(0)) if m else None


def feats(s):
    if "listed_sizes_as_written" in s:
        L = s["listed_sizes_as_written"]; d = s.get("frame_design_as_written") or {}
        return {"A": num(L.get("Lens Width")), "B": num(L.get("Lens Height")), "DBL": num(L.get("Bridge width")),
                "L": num(L.get("Temple Length")), "weight": num(re.search(r"\((\d+)\s*grams", str(d.get("Weight", ""))) and
                                                             re.search(r"\((\d+)\s*grams", str(d.get("Weight"))).group(1))}
    L = s["listed_sizes_mm"]
    return {"A": num(L.get("Lens Width")), "B": num(L.get("Lens Height")), "DBL": num(L.get("Bridge Width")),
            "L": num(L.get("Arm Width (temple length; EyeBuyDirect's own label)")), "weight": num(L.get("Weight (g)"))}


rows = []
for name in sys.argv[2:]:
    M = ER / "work/17-study/mirror" / name
    sizes = {}
    for sz in (M / "data").glob("shop-frames*/*/*/sizes.json"):
        s = json.loads(sz.read_text(encoding="utf-8")); sizes[str(s["product_id"])] = s
    sv = json.loads((M / "results/17-study/side_values.json").read_text(encoding="utf-8"))
    tp = json.loads((M / "results/17-study/side_tip.json").read_text(encoding="utf-8"))
    for pid, v in sv.items():
        if v.get("status") == "measured":
            rows.append({"set": name, "pid": pid, **feats(sizes[pid]), "single_arm_mm": v.get("single_arm_mm"),
                         "tip_direct_mm": tp.get(pid, {}).get("tip_direct_mm")})

out = {"n_frames": len(rows), "targets": {}}
for target in ("single_arm_mm", "tip_direct_mm"):
    res = {}
    for preds in (["A"], ["B"], ["DBL"], ["L"], ["weight"], ["A", "B", "DBL", "L", "weight"]):
        R = [r for r in rows if r[target] is not None and all(r[p] is not None for p in preds)]
        if len(R) < 8:
            continue
        y = np.array([r[target] for r in R]); X = np.array([[1.0] + [r[p] for p in preds] for r in R])
        em, ed = [], []
        for i in range(len(R)):
            k = np.ones(len(R), bool); k[i] = False
            c, *_ = np.linalg.lstsq(X[k], y[k], rcond=None)
            em.append(abs(y[i] - X[i] @ c)); ed.append(abs(y[i] - np.median(y[k])))
        res["+".join(preds)] = {"n": len(R), "loo_median_abs_err_model": round(float(np.median(em)), 2),
                                "loo_median_abs_err_median": round(float(np.median(ed)), 2),
                                "beats_median": bool(np.median(em) < np.median(ed))}
    vals = [r[target] for r in rows if r[target] is not None]
    out["targets"][target] = {"n": len(vals), "median": round(st.median(vals), 2), "min": min(vals), "max": max(vals),
                              "loo": res}
    print(target, "n", len(vals), "median", round(st.median(vals), 2))
    for k, v in res.items():
        print(f"   {k:22s} n {v['n']:2d} model {v['loo_median_abs_err_model']:5.2f} | median {v['loo_median_abs_err_median']:5.2f}"
              f" | beats median: {v['beats_median']}")
json.dump(out, open(sys.argv[1], "w", encoding="utf-8"), indent=1)
