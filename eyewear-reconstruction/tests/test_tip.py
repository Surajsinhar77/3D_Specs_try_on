"""Temple-tip tests. Input: results/16-temple-tip/tip-29.json (path changeable with run_all.py --tip FILE).
Rules: research/16-temple-tip.md sections 14-15; v5 (2026-12-16): sections 17-18 (history in cases.json)."""
import json, re, statistics
from framework import test, load, ROOT

TIP = {"path": "results/16-temple-tip/tip-29.json"}
CODE = {"paths": ["scripts/16-temple-tip/build_tip.py", "scripts/16-temple-tip/taper.py",
                  "scripts/16-temple-tip/corrected_height.py", "scripts/16-temple-tip/q3_medial.py",
                  "scripts/16-temple-tip/d_sensitivity.py"]}
NM = "not measurable"
SURF = {"no colour change detected", "possible surface change", "unclear (patterned temple)", "unclear (not isolated)"}


def recs():
    return load(TIP["path"])["records"]


@test("P01", "tip", "FORMAT", "2026-12-16", "29 specs, schema tip-v3, value/unit/source on every field, both sides",
      "16-temple-tip.md 14 rule 8; 17-18")
def _():
    d = load(TIP["path"]); f = [] if d.get("schema") == "tip-v3" and len(d["records"]) == 29 else ["schema/count"]
    for x in d["records"]:
        for k in ("single_arm_height", "projected_outline", "surface_change", "temple_status", "material", "outline_endpoint_check"):
            if not {"value", "unit", "source"} <= set(x.get(k, {})):
                f.append(f"{x['spec']} {k}")
        for k, v in (x.get("tip_height_candidates") or {"missing": {}}).items():
            if not {"value", "unit", "source"} <= set(v):
                f.append(f"{x['spec']} candidate {k}")
        for s in ("right", "left"):
            for k in ("tip_height", "side_to_side_thickness", "end_shape_3d", "inward_curve"):
                if not {"value", "unit", "source"} <= set(x[s].get(k, {})):
                    f.append(f"{x['spec']} {s} {k}")
    return f


@test("P02", "tip", "CROSS", "2026-12-15", "references equal the temple's values exactly (the tip step never recomputes them)",
      "owner's review 2026-12-15: reference, do not recalculate")
def _():
    T = {r["spec"]: r for r in load("results/15-temple/temple-29.json")["records"]}; f = []
    for x in recs():
        for s in ("right", "left"):
            for k, v in x[s]["references_from_temple"].items():
                if v != T[x["spec"]][s][k]:
                    f.append(f"{x['spec']} {s} {k}")
    return f


@test("P03", "tip", "KNOWN", "2026-12-16", "single-arm height = measured band x (1 - strip) on measured temples, else the median GUESS; tip height = that, labelled GUESS (borrowed body height); the candidate is NOT APPLIED",
      "16-temple-tip.md 11 item 3, 14 rules 1 and 5, 16, 17; 17-study.md 5e")
def _():
    CH = load("results/16-temple-tip/corrected_height.json"); f = []
    vals = [v["value"] for v in CH["measured"].values() if v["value"] is not None]
    if abs(CH["guess_median_mm"] - round(statistics.median(vals), 2)) > 0.005:
        f.append("guess median not the median of the measured values")
    for k, v in CH["measured"].items():
        if v["value"] is not None and abs(v["value"] - round(v["band_height_mm"] * (1 - v["strip_share"]), 2)) > 0.011:
            f.append(f"{k}: corrected height formula")
    for x in recs():
        sa = x["single_arm_height"]
        want = (CH["measured"].get(x["spec"]) or {}).get("value") or CH["guess_median_mm"]
        if x["temple_status"]["value"] != "abstain" and sa["value"] != want:
            f.append(f"{x['spec']}: single-arm {sa['value']} vs {want}")
        for s in ("right", "left"):
            th = x[s]["tip_height"]
            if th["value"] != sa["value"] or (th["value"] != NM and not th["source"].startswith("GUESS")):
                f.append(f"{x['spec']} {s}: tip height not the labelled GUESS")
            if th["value"] != NM and "BODY height" not in th["source"]:
                f.append(f"{x['spec']} {s}: tip height source does not say it is the borrowed body height")
        c = x["tip_height_candidates"]["zenni_true_side_photo_cohort_median"]
        if "NOT APPLIED" not in c["source"] or "ZENNI" not in c["source"]:
            f.append(f"{x['spec']}: candidate label")
    return f


@test("P04", "tip", "PHYSICS", "2026-12-16", "acetate: side-to-side 4.0 mm ACETATE SHEET PRIOR inside the range compatible with the chosen assumptions; other materials NOT MEASURABLE; material read from the seller's sizes.json",
      "Mazzucchelli MIDO 2024/2025 (temple sheets 3.0-4.6 mm, mostly 4.0); d_sensitivity.py on 15 acetate frames (a sensitivity filter)")
def _():
    d = load(TIP["path"]); DS = load("results/16-temple-tip/d_sensitivity.json")["results"]; f = []
    ok = [float(k) for k, v in DS.items() if min(v["plausible_counts_metal_1.5_2.25_3.0"]) >= 12]
    rng = [min(ok), max(ok)] if ok else None
    if d["side_to_side_range_compatible_with_assumptions_mm"] != rng:
        f.append(f"range {d['side_to_side_range_compatible_with_assumptions_mm']} vs {rng}")
    if not (rng and rng[0] <= 4.0 <= rng[1]):
        f.append("4.0 mm prior outside the range compatible with the assumptions")
    mat = {}
    for p in (ROOT / "data").glob("shop-frames*/*/*/sizes.json"):
        s = json.loads(p.read_text(encoding="utf-8"))
        m = ((s.get("page_text_lines") or {}).get("Material") or (s.get("frame_design_as_written") or {}).get("Material") or "")
        mat[s["product_name"]] = m.strip().lower()
    for x in recs():
        if x["material"]["value"] != ("acetate" if mat.get(x["spec"]) == "acetate" else x["material"]["value"]) or \
                (mat.get(x["spec"]) == "acetate") != (x["material"]["value"] == "acetate"):
            f.append(f"{x['spec']}: material {x['material']['value']} vs seller '{mat.get(x['spec'])}'")
        for s in ("right", "left"):
            v = x[s]["side_to_side_thickness"]
            if x["material"]["value"] == "acetate":
                if v["value"] != 4.0 or not v["source"].startswith("ACETATE SHEET PRIOR"):
                    f.append(f"{x['spec']} {s}: acetate thickness label/value")
            elif v["value"] != NM:
                f.append(f"{x['spec']} {s}: non-acetate thickness must be NOT MEASURABLE")
    return f


@test("P05", "tip", "FORMAT", "2026-12-16", "projected outline exported only with a valid endpoint check (none today: none exported, diagnostic recorded on every isolated record); if exported: passed isolation, 0..1, labelled 2D; surface labels never claim a sleeve",
      "owner's review 2026-12-15; review 4 point 7; 16-temple-tip.md 18 (two endpoint rules failed)")
def _():
    TP = load("results/16-temple-tip/taper.json")["specs"]; f = []
    for x in recs():
        o = x["projected_outline"]; ec = x["outline_endpoint_check"]
        passed = TP.get(x["spec"], {}).get("isolation") == "passed"
        if isinstance(o["value"], list):
            if ec["value"] != "passed":
                f.append(f"{x['spec']}: outline exported without a passed endpoint check")
            if not passed:
                f.append(f"{x['spec']}: outline without a passed isolation")
            if any(not (0 <= c <= 1) for p in o["value"] for c in p):
                f.append(f"{x['spec']}: outline outside 0..1")
            if "PROJECTED OUTLINE" not in o["source"]:
                f.append(f"{x['spec']}: outline label")
        if passed and ec["value"] == "not run":
            f.append(f"{x['spec']}: isolation passed but no endpoint diagnostic")
        if x["surface_change"]["value"] not in SURF or "sleeve present" in x["surface_change"]["value"]:
            f.append(f"{x['spec']}: surface label {x['surface_change']['value']}")
    return f


@test("P06", "tip", "FORMAT", "2026-12-15", "no product-name or hand-list rules in the tip code",
      "owner's review 2026-12-15 (scale: decisions from data only); same scan as T08")
def _():
    f = []
    for rel in CODE["paths"]:
        body = "\n".join(l for l in (ROOT / rel).read_text(encoding="utf-8").splitlines() if not l.strip().startswith("#") and '"""' not in l)
        for pat in (r'startswith\("Black"\)', r'"\d{5,7}"', r'"(Mandi|Aura|Pacific|Morla|Hubris|Botanist)"', r"CUT_TIP"):
            if re.search(pat, body):
                f.append(f"{rel}: {pat}")
    return f


@test("P07", "tip", "FORMAT", "2026-12-15", "no measured claim for what no view shows: 3D end shape and inward curve NOT MEASURABLE",
      "16-temple-tip.md 11-13")
def _():
    return [f"{x['spec']} {s}" for x in recs() for s in ("right", "left")
            if x[s]["end_shape_3d"]["value"] != NM or x[s]["inward_curve"]["value"] != NM]


@test("P08", "tip", "FORMAT", "2026-12-16", "no disproved explanation and no 'weight-consistent range' wording in any source text; candidates labelled NOT APPLIED",
      "16-temple-tip.md 16 (mistake 42), 17 points 4 and 8")
def _():
    text = json.dumps(load(TIP["path"])).lower(); f = []
    for bad in ("side face before the bend", "different faces", "edge at the tip", "weight-consistent range"):
        if bad in text:
            f.append(f"phrase found: {bad}")
    for x in recs():
        for k, v in (x.get("tip_height_candidates") or {}).items():
            if "NOT APPLIED" not in v["source"]:
                f.append(f"{x['spec']} candidate {k} not labelled NOT APPLIED")
    return f
