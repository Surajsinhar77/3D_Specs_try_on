"""Lens tests. Input: results/12-lens/lens-29.json."""
from framework import test, load, allowed, num

LENS = "results/12-lens/lens-29.json"
CONFLICT_6 = {"Firefly", "Francisco", "Surrey", "Black Cat-Eye Glasses #2025621",
              "Black Rectangle Glasses #2018921", "Black Square Glasses #2030321"}


def recs():
    return load(LENS)["records"]


@test("L01", "lens", "FORMAT", "2026-12-15", "29 specs, seller A, B, DBL, W present as numbers", "12-lens.md 8")
def _():
    r = recs(); f = [] if len(r) == 29 else [f"count {len(r)} != 29"]
    for x in r:
        for k, v in (("A", x["lens_width"]["value"]), ("B", x["lens_height"]["value"]),
                     ("DBL", x["lens_position"]["gap_between_lenses_bridge"]["value"]),
                     ("W", x["lens_position"]["total_front_width"]["value"])):
            if not num(v) or v <= 0:
                f.append(f"{x['spec']}: {k}={v}")
    return f


@test("L02", "lens", "FORMAT", "2026-12-15", "every value carries value, unit, source", "12-lens.md 8 item 6")
def _():
    f = []
    for x in recs():
        for path in (("lens_width",), ("lens_height",), ("lens_glass", "type"), ("lens_glass", "thickness"),
                     ("lens_shape", "right_lens_outline_uv"), ("lens_shape", "left_lens_outline_uv")):
            d = x
            for p in path:
                d = d[p]
            if not all(k in d for k in ("value", "unit", "source")):
                f.append(f"{x['spec']}: {'.'.join(path)} missing value/unit/source")
    return f


@test("L03", "lens", "PHYSICS", "2026-12-15", "both outlines exist, >= 10 points, all in 0..1, span the box", "12-lens.md 6.2")
def _():
    f = []
    for x in recs():
        for side in ("right_lens_outline_uv", "left_lens_outline_uv"):
            pts = x["lens_shape"][side]["value"]
            if len(pts) < 10:
                f.append(f"{x['spec']} {side}: {len(pts)} points")
            us = [p[0] for p in pts]; vs = [p[1] for p in pts]
            if min(us + vs) < 0 or max(us + vs) > 1 or min(us) > 0.01 or max(us) < 0.99 or min(vs) > 0.01 or max(vs) < 0.99:
                f.append(f"{x['spec']} {side}: points outside 0..1 or not spanning the box")
    return f


@test("L04", "lens", "PHYSICS", "2026-12-15", "left/right lens difference <= 5% (after arm removal)", "12-lens.md 6.2 (max 4.48)")
def _():
    return [f"{x['spec']}: {x['quality']['left_right_difference_pct']}%" for x in recs()
            if x["quality"]["left_right_difference_pct"] > 5]


@test("L05", "lens", "KNOWN", "2026-12-15", "all 29 demo lenses are clear (no tinted lens in this set)", "12-lens.md 8 item 5")
def _():
    return [f"{x['spec']}: {x['lens_glass']['type']['value']}" for x in recs()
            if not x["lens_glass"]["type"]["value"].startswith("clear")]


@test("L06", "lens", "KNOWN", "2026-12-15", "seller W conflict flagged on exactly the known 6 specs", "12-lens.md 8 item 7")
def _():
    got = {x["spec"] for x in recs() if x["seller_conflict"]["conflict"]}
    return [] if got == CONFLICT_6 else [f"flagged {sorted(got)} expected {sorted(CONFLICT_6)}"]


@test("L07", "lens", "EXCEPTION", "2026-12-15", "estimated / overridden lenses only where listed in exceptions.json", "docs/06 section C")
def _():
    f = []
    for x in recs():
        if "ESTIMATE" in x["lens_shape"]["left_lens_outline_uv"]["source"] and not allowed("lens_estimate_mirror", x["spec"]):
            f.append(f"{x['spec']}: unlisted mirrored left lens")
        if x.get("lens_override") and not allowed("lens_override", x["spec"]):
            f.append(f"{x['spec']}: unlisted lens_override")
    return f


@test("L08", "lens", "FORMAT", "2026-12-15", "lens file is locked", "12-lens.md 10")
def _():
    return [] if load(LENS).get("locked", {}).get("status") == "LOCKED" else ["lens-29.json not marked LOCKED"]
