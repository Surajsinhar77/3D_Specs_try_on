"""Part 10 counter test of T1 (2026-12-17; written AFTER T1's run, so a DIAGNOSTIC, not a pass rule). Reads exp_weight.json.
C1 front area replaced by the set's median front area (everything else as T1): does the per-frame front shape carry the
   agreement, or would any constant front do?
C2 metal set to 0 g (plastic only).
C3 the 2 frames with the largest |error|, and the error share per frame (|pred - seller| / seller).
Writes results/22-final-check/exp/exp_weight_counter.json."""
import json, pathlib, statistics

ROOT = pathlib.Path(__file__).resolve().parents[2]
d = json.loads((ROOT / "results/22-final-check/exp/exp_weight.json").read_text(encoding="utf-8"))
R = d["rows"]; sel = [r["seller_g"] for r in R]
mae = lambda pred: round(statistics.mean(abs(p - s) for p, s in zip(pred, sel)), 2)
med_front = statistics.median(r["v_front_cm3"] for r in R)
c1 = [1.30 * (med_front + r["v_temple_cm3"]) + 2.25 for r in R]
c2 = [1.30 * (r["v_front_cm3"] + r["v_temple_cm3"]) for r in R]
share = sorted(({"spec": r["spec"], "seller_g": r["seller_g"], "pred_g": r["pred_g"],
                 "error_share": round((r["pred_g"] - r["seller_g"]) / r["seller_g"], 3)} for r in R), key=lambda x: abs(x["error_share"]), reverse=True)
res = {"date": "2026-12-17", "T1_mae": d["mae_prediction_g"], "baseline_mae": d["mae_baseline_median_g"],
       "C1_constant_front_mae": mae(c1), "C2_no_metal_mae": mae(c2), "C2_no_metal_mean_signed": round(statistics.mean(p - s for p, s in zip(c2, sel)), 2),
       "C3_error_share_sorted": share, "frames_over_20pct": [x["spec"] for x in share if abs(x["error_share"]) > 0.20]}
(ROOT / "results/22-final-check/exp/exp_weight_counter.json").write_text(json.dumps(res, indent=1), encoding="utf-8")
print(json.dumps({k: v for k, v in res.items() if k != "C3_error_share_sorted"}, indent=1))
for x in share[:5]:
    print(x)
