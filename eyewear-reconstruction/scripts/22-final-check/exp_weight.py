"""Part 10 small test T1 (2026-12-17; rules fixed BEFORE the run, no tuning after): is the seller weight consistent with
the combined part records? A CHECK of the assembled guesses, not a measurement.
Set: EyeBuyDirect frames whose seller material is exactly "Acetate" (EyeBuyDirect states "All EBD frame weights displayed
are without the lenses": 21 of 21 saved pages, weight_definition.json; acetate density 1.27-1.34 g/cm3: Dutch plastics
identification database, CAMEO / MFA Boston; search 2026-12-17). Zenni (weight definition not stated, material "Plastic"
of unknown kind) and "Acetate, Metal" (metal mass unknown) are NOT in the set.
Prediction (no fitted parameter):
  front plastic area = area(front outer_outline_mm) - area(right lens) - area(left lens); lens outline = the lens part's
    uv outline x (seller A, seller B) (the same placement the front part used);
  front volume = area x front depth 5.0 mm (GUESS, front-29 / depth-29 model_uses);
  temple volume = 2 x seller temple length L x SINGLE-ARM height x 4.0 mm (tip-29 side_to_side_acetate_prior_mm,
    ACETATE SHEET PRIOR);
  mass = 1.30 g/cm3 x volume + metal 2.25 g (range: density 1.27-1.34 with metal 1.5-3.0 g reported).
AMENDMENT (2026-12-17, after the 3-frame example check, BEFORE the full run): the temple height was first the temple
part's temple_height (8.8 mm GUESS), which INCLUDES the far-temple strip; the physically right size is the tip part's
corrected single_arm_height (tip-29: GUESS 6.24 on 22, PHOTO-DERIVED ESTIMATE on 7; 16-temple-tip.md 14 rule 1, 15).
Metal: hinges, cores, screws and rivets are not modelled; the tip part's own weight test assumed 1.5 / 2.25 / 3.0 g
(16-temple-tip.md 14 rule 6, an ASSUMPTION); the same range is used here, 2.25 g in the main prediction.
Baseline: the median seller weight of the set, answered for every frame.
PASS: mean absolute error of the prediction < that of the baseline AND Spearman rank correlation >= 0.5.
Mode "examples": print the intermediate numbers for the first 3 frames only (check by hand BEFORE the run, mistake 45 i).
Writes results/22-final-check/exp/exp_weight.json (full run only)."""
import json, pathlib, re, statistics, sys

ROOT = pathlib.Path(__file__).resolve().parents[2]
rd = lambda rel: json.loads((ROOT / rel).read_text(encoding="utf-8"))
LENS = {r["spec"]: r for r in rd("results/12-lens/lens-29.json")["records"]}
FRONT = rd("results/13-front/front-29.json")["records"]
TEMPLE = {r["spec"]: r for r in rd("results/15-temple/temple-29.json")["records"]}
TIP = rd("results/16-temple-tip/tip-29.json"); T_PRIOR = float(TIP["side_to_side_acetate_prior_mm"])
TIPREC = {r["spec"]: r for r in TIP["records"]}
METAL, METAL_LO, METAL_HI = 2.25, 1.5, 3.0
SIZES = {}
for sz in (ROOT / "data").glob("shop-frames*/*/*/sizes.json"):
    j = json.loads(sz.read_text(encoding="utf-8")); SIZES[j["product_name"]] = j
RHO, RHO_LO, RHO_HI = 1.30, 1.27, 1.34


def area(pts):
    return abs(sum(x0 * y1 - x1 * y0 for (x0, y0), (x1, y1) in zip(pts, pts[1:] + pts[:1]))) / 2.0


def uv_range(pts):
    us, vs = [p[0] for p in pts], [p[1] for p in pts]
    return (min(us), max(us), min(vs), max(vs))


def predict(f):
    l, t, s = LENS[f["spec"]], TEMPLE[f["spec"]], SIZES[f["spec"]]
    A, B = l["lens_width"]["value"], l["lens_height"]["value"]
    lens_areas = []
    for k in ("right_lens_outline_uv", "left_lens_outline_uv"):
        uv = l["lens_shape"][k]["value"] if isinstance(l["lens_shape"][k], dict) else l["lens_shape"][k]
        lens_areas.append(area([(u * A, v * B) for u, v in uv]))
    outer = area([tuple(p) for p in f["outer_outline_mm"]["value"]])
    front_area = outer - sum(lens_areas)
    depth = f["depth"]["value"]
    L = t["temple_length_L"]["value"]
    h = TIPREC[f["spec"]]["single_arm_height"]["value"]
    v_front = front_area * depth / 1000.0; v_temple = 2 * L * h * T_PRIOR / 1000.0
    w = ((s.get("listed_sizes_mm") or {}).get("Weight (g)"))
    return {"spec": f["spec"], "A": A, "B": B, "uv_range": [round(x, 3) for x in uv_range(uv)],
            "outer_area_mm2": round(outer, 1), "lens_areas_mm2": [round(a, 1) for a in lens_areas],
            "front_area_mm2": round(front_area, 1), "depth_mm": depth, "L": L, "temple_h_mm": round(h, 2),
            "temple_h_label": TIPREC[f["spec"]]["single_arm_height"]["source"].split(" (")[0], "t_mm": T_PRIOR,
            "v_front_cm3": round(v_front, 2), "v_temple_cm3": round(v_temple, 2),
            "pred_g": round(RHO * (v_front + v_temple) + METAL, 1), "pred_lo_g": round(RHO_LO * (v_front + v_temple) + METAL_LO, 1),
            "pred_hi_g": round(RHO_HI * (v_front + v_temple) + METAL_HI, 1),
            "seller_g": float(re.search(r"\d+(\.\d+)?", str(w)).group(0)) if w else None}


def material(spec):
    s = SIZES[spec]
    return (s.get("page_text_lines") or {}).get("Material") or (s.get("frame_design_as_written") or {}).get("Material")


subset = [f for f in FRONT if f["shop"] == "EyeBuyDirect" and material(f["spec"]) == "Acetate"]
if len(sys.argv) > 1 and sys.argv[1] == "examples":
    for f in subset[:3]:
        print(json.dumps(predict(f)))
    sys.exit(0)


def ranks(xs):
    order = sorted(range(len(xs)), key=lambda i: xs[i]); r = [0.0] * len(xs); i = 0
    while i < len(order):
        j = i
        while j + 1 < len(order) and xs[order[j + 1]] == xs[order[i]]:
            j += 1
        for k in range(i, j + 1):
            r[order[k]] = (i + j) / 2.0 + 1
        i = j + 1
    return r


rows = [predict(f) for f in subset]
sel = [r["seller_g"] for r in rows]; pred = [r["pred_g"] for r in rows]
med = statistics.median(sel)
mae_p = statistics.mean(abs(p - s) for p, s in zip(pred, sel)); mae_b = statistics.mean(abs(med - s) for s in sel)
rp, rs = ranks(pred), ranks(sel)
mp, ms = statistics.mean(rp), statistics.mean(rs)
rho_s = sum((a - mp) * (b - ms) for a, b in zip(rp, rs)) / (sum((a - mp) ** 2 for a in rp) * sum((b - ms) ** 2 for b in rs)) ** 0.5
res = {"date": "2026-12-17", "rules": "scripts/22-final-check/exp_weight.py docstring (fixed before the run)", "n": len(rows),
       "mae_prediction_g": round(mae_p, 2), "mae_baseline_median_g": round(mae_b, 2), "baseline_median_g": med,
       "spearman": round(rho_s, 3), "mean_signed_error_g": round(statistics.mean(p - s for p, s in zip(pred, sel)), 2),
       "pass": mae_p < mae_b and rho_s >= 0.5, "rows": rows}
out = ROOT / "results/22-final-check/exp/exp_weight.json"; out.parent.mkdir(parents=True, exist_ok=True)
out.write_text(json.dumps(res, indent=1), encoding="utf-8")
print(json.dumps({k: v for k, v in res.items() if k != "rows"}, indent=1))
for r in rows:
    print(f'{r["spec"]:10s} seller {r["seller_g"]:5.1f}  pred {r["pred_g"]:5.1f} ({r["pred_lo_g"]}-{r["pred_hi_g"]})  front {r["v_front_cm3"]} cm3  temples {r["v_temple_cm3"]} cm3  h {r["temple_h_mm"]} {r["temple_h_label"]}')
