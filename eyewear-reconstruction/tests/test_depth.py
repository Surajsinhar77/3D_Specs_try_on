"""Depth and curve tests (part 7). Input: results/19-depth-curve/depth-29.json (path changeable with run_all.py --depth FILE).
Rules: research/19-depth-curve.md sections 6-8; scripts/19-depth-curve/build_depth.py."""
import json, re
from framework import test, load, ROOT

DEPTH = {"path": "results/19-depth-curve/depth-29.json"}
CODE = ["scripts/19-depth-curve/build_depth.py", "scripts/19-depth-curve/exp_angle.py"]
NM = "not measurable"
FIELDS = {"projected_front_to_temple_angle": "deg", "pantoscopic_tilt": "deg", "overall_front_depth": "mm",
          "rim_cross_section_thickness": "mm", "face_form_angle": "deg"}
ALLOWED = set(FIELDS) | {"spec", "shop", "use", "schema_note", "side_view", "model_uses", "not_derived_here"}


def recs():
    return load(DEPTH["path"])["records"]


@test("D01", "depth", "FORMAT", "2026-12-16", "29 specs, schema depth-v1, the five fields with value/unit/source and the right unit",
      "19-depth-curve.md 7")
def _():
    d = load(DEPTH["path"]); f = [] if d.get("schema") == "depth-v1" and len(d["records"]) == 29 else ["schema/count"]
    for x in d["records"]:
        for k, u in FIELDS.items():
            v = x.get(k, {})
            if not {"value", "unit", "source"} <= set(v) or v.get("unit") != u:
                f.append(f"{x['spec']}: {k} format/unit")
    return f


@test("D02", "depth", "KNOWN", "2026-12-16", "no measured claim: the five fields NOT MEASURABLE with a reason, as long as the angle experiment says not usable",
      "review 1; exp_angle.json (3 of 8, rule 6); exp_methods.json E3/E5/E7")
def _():
    usable = load("results/19-depth-curve/exp/exp_angle.json")["verdict"]["angle_usable"]; f = []
    if usable:
        return ["exp_angle.json says usable: section 7 and this test must be revised (dated amendment)"]
    for x in recs():
        for k in FIELDS:
            v = x[k]
            if v["value"] != NM or not v["source"].startswith("NOT MEASURABLE (") or len(v["source"]) < 40:
                f.append(f"{x['spec']}: {k} must be NOT MEASURABLE with its reason")
    return f


@test("D03", "depth", "CROSS", "2026-12-16", "the model's working depth and curve values equal the front record exactly, labels kept (never recomputed)",
      "review 1 point 4; 19-depth-curve.md 7")
def _():
    import test_front   # the front path follows run_all.py --front, so a changed front is testable (check_deps.py R2)
    F = {r["spec"]: r for r in load(test_front.FRONT["path"])["records"]}; f = []
    for x in recs():
        mu = x["model_uses"]
        if mu["front_depth"] != F[x["spec"]]["depth"] or mu["front_curve_and_tilt"] != F[x["spec"]]["front_curve_and_tilt"]:
            f.append(f"{x['spec']}: model_uses differs from front-29")
    return f


@test("D04", "depth", "FORMAT", "2026-12-16", "nothing derived for other parts: no hinge, pad, temple-pose or base-curve field in the depth record",
      "review 1 points 4-5; mistake 39")
def _():
    f = []
    for x in recs():
        extra = set(x) - ALLOWED
        if extra:
            f.append(f"{x['spec']}: fields not allowed {sorted(extra)}")
    return f


@test("D05", "depth", "CROSS", "2026-12-16", "side_view equals bend_iso.json's view class for every frame (data, not a hand list)",
      "19-depth-curve.md 3")
def _():
    B = {r["spec"]: r.get("view") for r in json.loads((ROOT / "results/15-temple/checks/bend_iso/bend_iso.json").read_text(encoding="utf-8"))}
    return [f"{x['spec']}: side_view {x['side_view']} vs {B.get(x['spec'])}" for x in recs() if x["side_view"] != B.get(x["spec"], "no side record")]


@test("D06", "depth", "FORMAT", "2026-12-16", "no product-name or hand-list rules in the depth code", "same scan as T08/P06/N06")
def _():
    f = []
    for rel in CODE:
        body = "\n".join(l for l in (ROOT / rel).read_text(encoding="utf-8").splitlines() if not l.strip().startswith("#") and '"""' not in l)
        for pat in (r'"\d{5,7}"', r'"(Surrey|Romy|Aura|Hubris|Mandi|Jasmine)"', r'startswith\("Black"\)'):
            if re.search(pat, body):
                f.append(f"{rel}: {pat}")
    return f
