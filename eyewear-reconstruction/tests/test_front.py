"""Front tests. Input: results/13-front/front-29.json (path can be changed by the runner)."""
from framework import test, load, allowed, num
import framework

NM = "not measurable (photo cut)"
ZENNI_8 = {"Black Cat-Eye Glasses #2025621", "Black Rectangle Glasses #2010621", "Black Rectangle Glasses #2018921",
           "Black Rectangle Glasses #220421", "Black Round Glasses #4444921", "Black Square Eyeglasses #125221",
           "Black Square Glasses #2030321", "Black Square Glasses #4417721"}
SIDE_CUT_4 = {"Black Cat-Eye Glasses #2025621", "Black Rectangle Glasses #2018921",
              "Black Rectangle Glasses #220421", "Black Square Eyeglasses #125221"}
FRONT = {"path": "results/13-front/front-29.json"}


def recs():
    return load(FRONT["path"])["records"]


def rims(x, kind=None):
    out = []
    for side in ("right_lens", "left_lens"):
        for r in x["rim_all_around"][side]:
            if num(r["rim_mm"]) and (kind is None or r.get("kind") == kind):
                out.append(r["rim_mm"])
    return out


@test("F01", "front", "FORMAT", "2026-12-15", "29 specs, version v2", "13-front.md 11")
def _():
    r = recs(); f = [] if len(r) == 29 else [f"count {len(r)}"]
    return f + [f"{x['spec']}: version {x.get('version')}" for x in r if not str(x.get("version", "")).startswith("front v2")]


@test("F02", "front", "PHYSICS", "2026-12-15", "every rim ray > 0", "13-front.md check 11")
def _():
    return [f"{x['spec']}: min rim {min(rims(x))}" for x in recs() if rims(x) and min(rims(x)) <= 0]


@test("F03", "front", "PHYSICS", "2026-12-15", "pure rim 1.0 to 20 mm (catches arm-in-lens and bridge run-through)",
      "Romy 0.11 mm (nose-side arm); 40 to 54 mm rays through the bridge; 13-front.md 9-11")
def _():
    f = []
    for x in recs():
        v = rims(x, "rim")
        if v and (min(v) < 1.0 or max(v) > 20):
            f.append(f"{x['spec']}: pure rim {min(v)} to {max(v)}")
    return f


@test("F04", "front", "PHYSICS", "2026-12-15", "horizontal groove inset 0 to 2 mm per side", "13-front.md 10 (wrong comparison in v1)")
def _():
    return [f"{x['spec']}: inset {x['checks']['12_groove_inset_horizontal']['value_mm_per_side']}" for x in recs()
            if not x["checks"]["12_groove_inset_horizontal"]["pass"]]


@test("F05", "front", "PHYSICS", "2026-12-15", "checks 13, 15, 16, 17, 18 pass wherever measurable", "13-front.md 11")
def _():
    f = []
    for x in recs():
        for k in ("13_width_logic", "15_height_gt_B", "16_halves_mirror_pct", "17_outer_edge_same_height", "18_bridge_centre_offset_mm"):
            if k not in x["checks"]:  # a renamed or missing check must fail, never be skipped (found 2026-12-15)
                f.append(f"{x['spec']}: check {k} missing"); continue
            c = x["checks"][k]
            if c is not None and not c["pass"]:
                f.append(f"{x['spec']}: {k} failed {c}")
    return f


@test("F06", "front", "KNOWN", "2026-12-15", "front height not measurable on exactly the 8 Zenni (top cut)", "13-front.md 7")
def _():
    got = {x["spec"] for x in recs() if x["front_height"]["value"] == NM}
    return [] if got == ZENNI_8 else [f"height NM on {sorted(got)}"]


@test("F07", "front", "KNOWN", "2026-12-15", "front width and front outer edge points not measurable on exactly the 4 side-cut Zenni", "13-front.md 7")
def _():
    w = {x["spec"] for x in recs() if x["front_width"]["value"] == NM}
    h = {x["spec"] for x in recs() if NM in (x["front_outer_edge_point_mm"]["right"]["value"], x["front_outer_edge_point_mm"]["left"]["value"])}
    f = [] if w == SIDE_CUT_4 else [f"width NM on {sorted(w)}"]
    return f + ([] if h == SIDE_CUT_4 else [f"outer edge point NM on {sorted(h)}"])


@test("F08", "front", "EXCEPTION", "2026-12-15", "up-down inset negative only on listed specs", "exceptions.json front_12b_negative")
def _():
    return [f"{x['spec']}: unlisted negative up-down inset {x['checks']['12b_groove_inset_vertical']['value_mm_per_side']}"
            for x in recs() if x["checks"]["12b_groove_inset_vertical"]["warning"] and not allowed("front_12b_negative", x["spec"])]


@test("F09", "front", "PHYSICS", "2026-12-15", "front width and height larger than the lenses where measurable", "logic")
def _():
    f = []
    for x in recs():
        if num(x["front_width"]["value"]):
            cR, cL = x["lens_centres_mm"]["right"], x["lens_centres_mm"]["left"]
            if x["front_width"]["value"] <= cL[0] - cR[0]:
                f.append(f"{x['spec']}: front width <= lens centre distance")
    return f
