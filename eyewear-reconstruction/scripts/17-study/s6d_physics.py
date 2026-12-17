"""Study 17, S6-D: weight physics on a frame set (research/17-study.md 5b). Reads only; prints and writes RESULT_OUT.

Usage: python s6d_physics.py FRONT_RESULT.json RESULT_OUT.json
Model (as mass_fit.py, 16-temple-tip.md 13): seller weight W = a x (rho x A_front)/1000 + c
  A_front = front solid area from s6_front_ratio.py (mm^2; visible temple pieces included: known bias)
  rho = 1.31 g/cm3 (acetate middle) for every material: a then absorbs the density difference, so a is read
  as "effective thickness at acetate density" and judged against 3 to 8 mm only for acetate.
  c = temples + metal (g).
Fitted per material group from the page's attrs (acetate / plastic / tr90) when n >= 8 (else not fitted).
Checks: leave-one-out |err| of the model vs leave-one-out |err| of predicting the group's median weight.
Physical-range check: a outside 3 to 8 mm (acetate) or c < 0 -> "not identifiable", not a result.
"""
import json
import os
import statistics as st
import sys

import numpy as np

RHO = 1.31


def material(folder):
    s = json.load(open(os.path.join(folder, "sizes.json"), encoding="utf-8"))
    attrs = set(s.get("attrs_from_page_json") or [])
    for m in ("acetate", "tr90", "plastic"):
        if m in attrs:
            return m, float(s["listed_sizes_mm"]["Weight (g)"])
    return None, None


def loo(X, y):
    e_m, e_med = [], []
    for i in range(len(y)):
        k = np.ones(len(y), bool); k[i] = False
        coef, *_ = np.linalg.lstsq(X[k], y[k], rcond=None)
        e_m.append(abs(y[i] - X[i] @ coef)); e_med.append(abs(y[i] - np.median(y[k])))
    return float(np.median(e_m)), float(np.median(e_med)), float(np.percentile(e_m, 90)), float(np.percentile(e_med, 90))


def main():
    rows = json.load(open(sys.argv[1], encoding="utf-8"))
    groups = {}
    for r in rows:
        if r.get("status") != "measured" or r.get("solid_area_mm2") is None:
            continue
        m, w = material(r["folder"])
        if m:
            groups.setdefault(m, []).append((r["product_id"], w, r["solid_area_mm2"]))
    out = {}
    for m, g in sorted(groups.items()):
        rec = {"n": len(g), "weight_g_range": [min(x[1] for x in g), max(x[1] for x in g)]}
        if len(g) >= 8:
            y = np.array([x[1] for x in g]); A = np.array([x[2] for x in g])
            X = np.stack([RHO * A / 1000, np.ones(len(g))], 1)
            (a, c), *_ = np.linalg.lstsq(X, y, rcond=None)
            lm, lmed, p9m, p9med = loo(X, y)
            ok = c >= 0 and (3 <= a <= 8 if m == "acetate" else True)
            jk = []                                   # jackknife: coefficients with each frame left out
            for i in range(len(y)):
                k = np.ones(len(y), bool); k[i] = False
                jk.append(np.linalg.lstsq(X[k], y[k], rcond=None)[0])
            jk = np.array(jk); n = len(y)
            se = np.sqrt((n - 1) / n * ((jk - jk.mean(0)) ** 2).sum(0))
            rec["jackknife_se_a_mm_c_g"] = [round(float(se[0]), 2), round(float(se[1]), 2)]
            rec.update({"a_mm": round(float(a), 2), "c_g": round(float(c), 2),
                        "corr_weight_area": round(float(np.corrcoef(y, A)[0, 1]), 3),
                        "loo_median_abs_err_model_g": round(lm, 2), "loo_median_abs_err_median_g": round(lmed, 2),
                        "loo_p90_model_g": round(p9m, 2), "loo_p90_median_g": round(p9med, 2),
                        "physically_identifiable": bool(ok)})
        out[m] = rec
        print(m, rec)
    json.dump(out, open(sys.argv[2], "w", encoding="utf-8"), indent=1)


if __name__ == "__main__":
    main()
