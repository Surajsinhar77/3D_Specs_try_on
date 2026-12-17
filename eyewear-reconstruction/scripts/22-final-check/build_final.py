"""Part 10 final check, build v1 (2026-12-17; research/22-final-check.md section 8, after review 1): the R&D EVIDENCE
LEDGER. No names or hand lists in code.
Inputs: the 9 part files (copied unchanged), data/shop-frames*/.../sizes.json (identity: shop, product_id; seller weight
and material), results/22-final-check/part-status.json (status + quoted source per part; pending pointers),
results/22-final-check/label-map.json (explicit label classes), results/22-final-check/weight_definition.json (seller
states weight without lenses, per frame), results/22-final-check/exp/exp_weight.json (T1 rows and criterion),
results/22-final-check/review1_checks.json (C2 assumption sweep), the newest ACCEPTED report in results/tests/ (the
cross-part tests' results).
Output: results/22-final-check/final-29.json (schema final-v1).
Rules:
- identity = (shop, product_id) from sizes.json by the record's display name; every part file must hold each identity
  exactly once (checked here and by a test); a part record is never changed.
- part status copied from part-status.json with its quote; never stronger than the note.
- label_summary: one count per value/source field, class by the first matching rule of label-map.json; "unmapped"
  counted apart.
- weight_diagnostic: REVIEW ONLY, never used to change a size. Checkable only if the seller states the weight without
  lenses AND the seller material is exactly "Acetate" (density sourced); else "not checkable" with the reason(s).
  Residual = prediction - seller (g and %); partial interval = density and metal only (sizes fixed); flag "review" if
  |residual| > 20 %; cause "undetermined".
- consistency: identity one-to-one in all 9 files (computed here) + the cross-part tests (X01-X03, T02, P02, N02, D03,
  G05): AMENDMENT 2026-12-17 (before any save): first taken from the newest ACCEPTED test report, but every test run
  writes a new report, so the ledger changed after each run (not repeatable). Now the build CALLS the same test
  functions from the test registry (tests/framework.py) and records pass / fail; nothing is recomputed in the build.
- pending: copied from the part fields where they exist (lens known_problem, front known_limits, nose photo_look.backlog,
  header "pending" of depth / look / details); hinge, temple, tip: the pointer in part-status.json."""
import collections, json, pathlib, re

ROOT = pathlib.Path(__file__).resolve().parents[2]
D = ROOT / "results/22-final-check"
rd = lambda p: json.loads(p.read_text(encoding="utf-8"))
PARTS = {"lens": "results/12-lens/lens-29.json", "front": "results/13-front/front-29.json", "hinge": "results/14-hinge/hinge-29.json",
         "temple": "results/15-temple/temple-29.json", "tip": "results/16-temple-tip/tip-29.json", "nose": "results/18-nose-pads/nose-29.json",
         "depth": "results/19-depth-curve/depth-29.json", "look": "results/20-look/look-29.json", "details": "results/21-small-details/details-29.json"}
CROSS = ["X01", "X02", "X03", "T02", "P02", "N02", "D03", "G05"]
FILES = {k: rd(ROOT / v) for k, v in PARTS.items()}
STATUS = rd(D / "part-status.json"); LMAP = rd(D / "label-map.json")["rules"]
WDEF = {r["spec"]: r["says_without_lenses"] for r in rd(D / "weight_definition.json")["rows"]}
T1 = rd(D / "exp/exp_weight.json"); T1ROWS = {r["spec"]: r for r in T1["rows"]}
SWEEP = rd(D / "review1_checks.json")["C2"]
SIZES = {}
for sz in (ROOT / "data").glob("shop-frames*/*/*/sizes.json"):
    j = rd(sz); SIZES[j["product_name"]] = j
name_of = lambda r: r.get("spec") or r.get("product")
ident = lambda r: (SIZES[name_of(r)]["shop"], str(SIZES[name_of(r)]["product_id"]))
import sys
sys.path.insert(0, str(ROOT / "tests"))
import framework  # noqa: E402
import test_lens, test_front, test_hinge, test_temple, test_tip, test_nose, test_depth, test_look, test_details, test_cross  # noqa: E402,F401
cross_res = {t["id"]: (not t["fn"]()) for t in framework.REGISTRY if t["id"] in CROSS}


def head(src):
    return re.split(r" \(|;", str(src).strip())[0].strip()


def classes(o, out):
    if isinstance(o, dict):
        if "value" in o and "source" in o:
            h = head(o["source"]); out[next((c for p, c in LMAP if re.search(p, h)), "unmapped")] += 1
        for v in o.values():
            classes(v, out)
    elif isinstance(o, list):
        for v in o:
            classes(v, out)


index = {k: collections.defaultdict(list) for k in PARTS}
for k, f in FILES.items():
    for r in f["records"]:
        index[k][ident(r)].append(r)
order = [ident(r) for r in FILES["front"]["records"]]
recs = []
for key in order:
    shop, pid = key
    parts = {k: (index[k][key][0] if len(index[k][key]) == 1 else None) for k in PARTS}
    one_to_one = {k: len(index[k][key]) for k in PARTS}
    name = name_of(parts["front"]); s = SIZES[name]
    labels = collections.Counter()
    for k in PARTS:
        classes(parts[k], labels)
    mat = (s.get("page_text_lines") or {}).get("Material") or (s.get("frame_design_as_written") or {}).get("Material")
    reasons = ([] if WDEF.get(name) else ["the seller does not state whether its weight includes lenses"]) + \
              ([] if mat == "Acetate" else
               [f"seller material '{mat}': metal part, its mass is unknown"] if "metal" in str(mat).lower() else
               [f"seller material '{mat}': the kind of plastic is not stated, so no sourced density"])
    if not reasons and name in T1ROWS:
        t = T1ROWS[name]; res_g = round(t["pred_g"] - t["seller_g"], 1); pct = round(res_g / t["seller_g"] * 100, 1)
        weight = {"status": "checked (review only; never used to change a size)", "seller_g": t["seller_g"],
                  "prediction_g": t["pred_g"], "residual_g": res_g, "residual_pct": pct,
                  "partial_interval_g": [t["pred_lo_g"], t["pred_hi_g"]],
                  "partial_interval_note": "density 1.27-1.34 and metal 1.5-3.0 g only; sizes fixed (not an uncertainty range)",
                  "seller_inside_partial_interval": t["pred_lo_g"] <= t["seller_g"] <= t["pred_hi_g"],
                  "flag": "review" if abs(pct) > 20 else "none", "cause": "undetermined" if abs(pct) > 20 else "not applicable",
                  "assumptions": f"front depth {t['depth_mm']} mm GUESS; temple {t['t_mm']} mm ACETATE SHEET PRIOR; single-arm height {t['temple_h_mm']} mm {t['temple_h_label']}; density 1.30 g/cm3; metal 2.25 g ASSUMED"}
    else:
        weight = {"status": "not checkable", "reasons": reasons or ["not in the T1 set"], "seller_weight_as_listed": (s.get("listed_sizes_mm") or {}).get("Weight (g)") or (s.get("frame_design_as_written") or {}).get("Weight")}
    pend = {"lens": (parts["lens"].get("known_problem") or "none recorded"),
            "front": parts["front"].get("known_limits") or "none recorded",
            "nose": (parts["nose"].get("photo_look") or {}).get("backlog") or "none recorded",
            "depth": FILES["depth"].get("pending"), "look": FILES["look"].get("pending"), "details": FILES["details"].get("pending")}
    pend.update({k: "see " + v for k, v in STATUS["pending_pointers"].items()})
    recs.append({
        "identity": {"shop": shop, "product_id": pid, "name": name},
        "use": "INTERNAL R&D ONLY", "schema_note": "final-v1",
        "part_status": {k: STATUS["parts"][k] for k in PARTS},
        "consistency": {"identity_one_to_one": {"result": "pass" if all(v == 1 for v in one_to_one.values()) else "FAIL", "records_per_file": one_to_one},
                        "cross_part_tests": {"result": "pass" if cross_res and all(cross_res.get(t) for t in CROSS) else "FAIL or missing",
                                             "tests": {t: cross_res.get(t) for t in CROSS},
                                             "how": "test functions called from tests/framework.py REGISTRY at build time"}},
        "label_summary": {"unit": "one value/unit/source field", "counts": dict(labels.most_common()), "total": sum(labels.values())},
        "weight_diagnostic": weight,
        "pending": pend,
        "parts": parts})
out = D / "final-29.json"
out.write_text(json.dumps({"schema": "final-v1", "count": len(recs),
                           "rules": "research/22-final-check.md 8-9; build_final.py docstring",
                           "weight_criterion": {"text": "the pre-set exploratory criterion was met on 15 frames; it validates NO dimension",
                                                "mae_g": T1["mae_prediction_g"], "baseline_mae_g": T1["mae_baseline_median_g"], "spearman": T1["spearman"],
                                                "sweep": f"{SWEEP['criterion_met']} of {SWEEP['combinations']} combinations of the guessed inputs also meet it (review1_checks.json C2)"},
                           "records": recs}, indent=1, ensure_ascii=False), encoding="utf-8")
for r in recs:
    w = r["weight_diagnostic"]
    print(f'{r["identity"]["name"][-14:]:14s} id {r["consistency"]["identity_one_to_one"]["result"]} cross {r["consistency"]["cross_part_tests"]["result"]:4s} '
          f'labels {r["label_summary"]["total"]:4d} GUESS {r["label_summary"]["counts"].get("GUESS OR PRIOR", 0):3d} '
          f'weight {w["status"][:13]:13s} {str(w.get("residual_pct", "")):>6s} {w.get("flag", "")}')
