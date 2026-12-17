"""Hinge tests. Input: results/14-hinge/hinge-29.json (+ front-29.json, lens-29.json for cross checks).
Rules: research/14-hinge.md section 8.2."""
import json, statistics
from framework import test, load, num, allowed

NM = "not measurable (photo cut)"
HINGE = {"path": "results/14-hinge/hinge-29.json"}
SPRING_9 = {"Bristol", "Effect", "Jasmine", "Morla", "Tower", "Emory", "Finn", "Mandi", "Black Rectangle Glasses #2010621"}
MOUNT_9 = {"Aura", "Hubris", "Morla", "Romy", "Mandi", "Pacific", "Black Square Eyeglasses #125221",
           "Black Rectangle Glasses #220421", "Black Round Glasses #4444921"}
VALUE_KEYS = ("pivot_x", "pivot_y", "pivot_z", "pin_direction", "opening_angle", "hardware_size")


def recs():
    return load(HINGE["path"])["records"]


def front():
    return {f["spec"]: f for f in load("results/13-front/front-29.json")["records"]}


def lens():
    return {r["spec"]: r for r in load("results/12-lens/lens-29.json")["records"]}


@test("H01", "hinge", "FORMAT", "2026-12-15", "29 specs, schema hinge-v1, every value has value, unit, source on both sides",
      "14-hinge.md 8.2 rule 10 and C5")
def _():
    d = load(HINGE["path"]); f = [] if d.get("schema") == "hinge-v1" and len(d["records"]) == 29 else ["schema/count"]
    for x in d["records"]:
        for s in ("right", "left"):
            for k in VALUE_KEYS:
                v = x[s].get(k)
                if not (isinstance(v, dict) and {"value", "unit", "source"} <= set(v)):
                    f.append(f"{x['spec']} {s} {k} malformed")
        for k in ("hinge_type", "mounting_style", "temple_length"):
            if not {"value", "unit", "source"} <= set(x.get(k, {})):
                f.append(f"{x['spec']} {k} malformed")
    return f


@test("H02", "hinge", "KNOWN", "2026-12-15", "Zenni pivot x = -W/2 and +W/2 exactly, source SELLER",
      "Zenni frame width = hinge screw to hinge screw (web search, 14-hinge.md 4 T1)")
def _():
    L = lens(); f = []
    for x in recs():
        if not x["shop"].startswith("Zenni"):
            continue
        W = L[x["spec"]]["lens_position"]["total_front_width"]["value"]
        for s, sign in (("right", -1), ("left", 1)):
            p = x[s]["pivot_x"]
            if abs(p["value"] - sign * W / 2) > 0.005 or not p["source"].startswith("SELLER"):
                f.append(f"{x['spec']} {s}: {p['value']} vs {sign * W / 2}")
    return f


@test("H03", "hinge", "CROSS", "2026-12-15", "EyeBuyDirect inset comes from the Zenni data (median), never hard-coded; x = edge -+ inset",
      "v1 hard-coded T3 values with a different edge definition (~0.2 mm mismatch), 14-hinge build log")
def _():
    F = front(); L = lens(); ins = []
    for sp, r in L.items():
        if r["shop"].startswith("Zenni"):
            e = F[sp]["front_outer_edge_point_mm"]
            if NM not in (e["right"]["value"], e["left"]["value"]):
                W = r["lens_position"]["total_front_width"]["value"]
                ins.append(round((abs(e["right"]["value"][0]) + abs(e["left"]["value"][0])) / 2 - W / 2, 2))
    exp = round(statistics.median(ins), 2); d = load(HINGE["path"]); f = []
    if abs(d["inset_mm"] - exp) > 0.005:
        f.append(f"inset {d['inset_mm']} vs median {exp}")
    for x in d["records"]:
        if x["shop"].startswith("Zenni"):
            continue
        for s, sign in (("right", -1), ("left", 1)):
            e = F[x["spec"]]["front_outer_edge_point_mm"][s]["value"]
            if abs(x[s]["pivot_x"]["value"] - (e[0] - sign * exp)) > 0.01:
                f.append(f"{x['spec']} {s} x {x[s]['pivot_x']['value']}")
    return f


@test("H04", "hinge", "KNOWN", "2026-12-15", "pivot y is labelled GUESS on every side (no y was measured)",
      "three y methods failed, 14-hinge.md 8.1; a guess must never read as a measurement (owner's review)")
def _():
    return [f"{x['spec']} {s}: {x[s]['pivot_y']['source'][:40]}" for x in recs() for s in ("right", "left")
            if not x[s]["pivot_y"]["source"].startswith("GUESS")]


@test("H05", "hinge", "KNOWN", "2026-12-15", "hinge_type 'spring' on exactly the 9 seller-tagged specs, else 'not listed'",
      "EyeBuyDirect tag on 8, Zenni featureList on #2010621 (14-hinge.md 2)")
def _():
    got = {x["spec"] for x in recs() if x["hinge_type"]["value"] == "spring"}
    bad = [x["spec"] for x in recs() if x["hinge_type"]["value"] not in ("spring", "not listed")]
    return ([] if got == SPRING_9 else [f"spring on {sorted(got)}"]) + [f"{b}: bad label" for b in bad]


@test("H06", "hinge", "KNOWN", "2026-12-15", "mounting 'rivet-like marks visible' on exactly the 9 seen by eye, else 'not determined'",
      "14-hinge.md 1 (by eye); review: a mark is not proof of a rivet")
def _():
    got = {x["spec"] for x in recs() if x["mounting_style"]["value"] == "rivet-like marks visible"}
    bad = [x["spec"] for x in recs() if x["mounting_style"]["value"] not in ("rivet-like marks visible", "mounting style not determined")]
    return ([] if got == MOUNT_9 else [f"marks on {sorted(got)}"]) + [f"{b}: bad label" for b in bad]


@test("H07", "hinge", "PHYSICS", "2026-12-15", "left and right pivots within 2 mm in height and (EyeBuyDirect) in |x|",
      "a symmetric front (front check 17: outer edge heights within 2 mm); C1, C3")
def _():
    f = []
    for x in recs():
        if abs(x["left"]["pivot_y"]["value"] - x["right"]["pivot_y"]["value"]) > 2:
            f.append(f"{x['spec']}: y diff")
        if abs(abs(x["left"]["pivot_x"]["value"]) - abs(x["right"]["pivot_x"]["value"])) > 2:
            f.append(f"{x['spec']}: |x| diff")
    return f


@test("H08", "hinge", "PHYSICS", "2026-12-15", "pivot (x, y) lies outside the real 2D lens outline (seller size) and inside the front's height",
      "a hinge sits on the endpiece, not on the lens (14-hinge.md 3); v1 used the lens BOX (x only) and wrongly called 2 Zenni impossible (owner's review, 14-hinge.md 10)")
def _():
    import numpy as np, cv2
    F = front(); L = lens(); f = []
    for x in recs():
        fr = F[x["spec"]]; A = L[x["spec"]]["lens_width"]["value"]; B = L[x["spec"]]["lens_height"]["value"]
        ys = [p[1] for p in fr["outer_outline_mm"]["value"]] if isinstance(fr["outer_outline_mm"]["value"], list) else []
        for s in ("right", "left"):
            px, py = x[s]["pivot_x"]["value"], x[s]["pivot_y"]["value"]
            cx, cy = fr["lens_centres_mm"][s]
            P = np.array([((cx - A / 2 + u * A) * 100, (cy + B / 2 - v * B) * 100)
                          for u, v in L[x["spec"]]["lens_shape"][f"{s}_lens_outline_uv"]["value"]], np.float32).reshape(-1, 1, 2)
            if cv2.pointPolygonTest(P, (px * 100, py * 100), False) >= 0:
                f.append(f"{x['spec']} {s}: ({px}, {py}) on or inside the lens outline")
            if fr["front_height"]["value"] != NM and ys and not (min(ys) < py < max(ys)):
                f.append(f"{x['spec']} {s}: y {py} outside the front height")
    return f


@test("H10", "hinge", "FORMAT", "2026-12-15", "x labels say what x is: Zenni = seller separation + centring ASSUMED; EyeBuyDirect = GUESS (cross-seller)",
      "owner's review 2026-12-15 points 2 and 3")
def _():
    f = []
    for x in recs():
        for s in ("right", "left"):
            src = x[s]["pivot_x"]["source"]
            ok = ("SELLER SEPARATION" in src and "ASSUMED" in src) if x["shop"].startswith("Zenni") else src.startswith("GUESS")
            if not ok:
                f.append(f"{x['spec']} {s}: {src[:50]}")
    return f


@test("H09", "hinge", "FORMAT", "2026-12-15", "no unsupported labels: never 'plain' or 'hidden' as a value",
      "owner's review 2026-12-15: use 'not listed' and 'not determined'")
def _():
    f = []
    for x in recs():
        if x["hinge_type"]["value"] == "plain" or "hidden" in x["mounting_style"]["value"]:
            f.append(x["spec"])
    return f
