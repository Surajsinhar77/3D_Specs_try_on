"""Temple tests. Input: results/15-temple/temple-29.json (path can be changed with run_all.py --temple FILE).
Rules: research/15-temple.md section 9. Dependencies: hinge-29.json (root), sizes.json (L), bend_iso.json (r, a, h)."""
import json, math, re, statistics
from pathlib import Path
from framework import test, load, ROOT

TEMPLE = {"path": "results/15-temple/temple-29.json"}
ISO = {"path": "results/15-temple/checks/bend_iso/bend_iso.json"}   # changeable for degenerate-data scenarios
CODE = {"paths": ["scripts/15-temple/build_temple.py", "scripts/15-temple/bend_iso.py"]}   # T08 scans these (changeable for its rejection test)
M7 = {"125221", "2010621", "2018921", "2025621", "2030321", "4417721", "4444921"}   # v2 2026-12-15: from photo evidence only
KEYS = ("root", "bend_ratio_r", "length_to_bend_l1", "length_of_drop_l2", "tip_angle", "temple_height",
        "cross_section_width", "spread_outward", "side_tilt", "pose", "bend_point", "end_point", "centre_line")


def recs():
    return load(TEMPLE["path"])["records"]


def abstained(x):   # v3 (audit 2026-12-15): a record may abstain (no population in its category, or no hinge)
    return x["checks"].get("status") == "abstain"


NMV = "not measurable"


def iso():
    return {r["product_id"]: r for r in load(ISO["path"])}


def lens():
    return {r["spec"]: r for r in load("results/12-lens/lens-29.json")["records"]}


def seller_L(lr):
    s = json.loads((Path(lr["folder"]) / "sizes.json").read_text(encoding="utf-8"))
    if lr["shop"].startswith("Zenni"):
        return float(re.match(r"\s*(\d+(?:\.\d+)?)", s["listed_sizes_as_written"]["Temple Length"]).group(1))
    return float(s["listed_sizes_mm"]["Arm Width (temple length; EyeBuyDirect's own label)"])


@test("T01", "temple", "FORMAT", "2026-12-15", "29 specs, schema temple-v1, value/unit/source on every field, both sides",
      "15-temple.md 9 rule 10")
def _():
    d = load(TEMPLE["path"]); f = [] if d.get("schema") == "temple-v1" and len(d["records"]) == 29 else ["schema/count"]
    for x in d["records"]:
        for s in ("right", "left"):
            for k in KEYS:
                v = x[s].get(k)
                if not (isinstance(v, dict) and {"value", "unit", "source"} <= set(v)):
                    f.append(f"{x['spec']} {s} {k}")
    return f


@test("T02", "temple", "CROSS", "2026-12-15", "temple root = hinge pivot exactly (x, y, z), both sides (dependency on the hinge)",
      "15-temple.md 9 rule 6; a changed hinge must move the temple")
def _():
    H = {r["spec"]: r for r in load("results/14-hinge/hinge-29.json")["records"]}; f = []
    for x in recs():
        for s in ("right", "left"):
            h = H[x["spec"]][s]; want = [h["pivot_x"]["value"], h["pivot_y"]["value"], h["pivot_z"]["value"]]
            if x[s]["root"]["value"] != want:
                f.append(f"{x['spec']} {s}: root {x[s]['root']['value']} vs hinge {want}")
    return f


@test("T03", "temple", "PHYSICS", "2026-12-15", "L = seller temple length; l1 + l2 = L",
      "ISO 8624 overall length = length to bend + length of drop; seller guides")
def _():
    Ls = lens(); f = []
    for x in recs():
        L = seller_L(Ls[x["spec"]])
        if x["temple_length_L"]["value"] != L:
            f.append(f"{x['spec']}: L {x['temple_length_L']['value']} vs seller {L}")
        for s in ("right", "left"):
            if abstained(x):
                if x[s]["length_to_bend_l1"]["value"] != NMV or not x[s]["length_to_bend_l1"]["source"].startswith("NOT MEASURABLE"):
                    f.append(f"{x['spec']} {s}: abstained but l1 not labelled NOT MEASURABLE")
                continue
            if abs(x[s]["length_to_bend_l1"]["value"] + x[s]["length_of_drop_l2"]["value"] - L) > 0.01:
                f.append(f"{x['spec']} {s}: l1 + l2 != L")
    return f


@test("T04", "temple", "KNOWN", "2026-12-15", "measured set = photo-evidence set (true side, tip not cut, fit sane; 7 now); their r, angle from bend_iso.json; others = median of that set",
      "15-temple.md 7 and 9 rules 1, 2, 4; no hard-coded values")
def _():
    I = iso(); Ls = lens(); f = []; d = load(TEMPLE["path"]); nmin = d.get("n_min", 3)
    cat = {x["spec"]: x["frame_category"]["value"] for x in d["records"]}
    pid_of = {sp: Ls[sp]["product_id"] for sp in cat}
    M = {p for p, b in I.items() if p in pid_of.values() and b["view"] == "true side" and not b["tip_cut"]
         and b["temples"].get("single", {}).get("fit_sane")}
    if TEMPLE["path"] == "results/15-temple/temple-29.json" and M != M7:
        f.append(f"measured set {sorted(M)}")
    cat_p = {pid_of[sp]: c for sp, c in cat.items()}
    pops = {}
    for c in set(cat.values()):
        mc = [p for p in M if cat_p[p] == c]
        if len(mc) >= nmin:
            pops[c] = (round(statistics.median(I[p]["temples"]["single"]["r_iso"] for p in mc), 3),
                       round(statistics.median(I[p]["temples"]["single"]["tip_axis_angle_deg"] for p in mc), 1))
    for x in d["records"]:
        pid = pid_of[x["spec"]]; c = cat[x["spec"]]
        if abstained(x) and x["right"]["root"]["value"] == NMV:   # abstained for a missing hinge record (T02 reports it)
            er = ea = NMV
        elif pid in M:
            er, ea = I[pid]["temples"]["single"]["r_iso"], I[pid]["temples"]["single"]["tip_axis_angle_deg"]
        elif c in pops:
            er, ea = pops[c]
        else:
            er = ea = NMV
        for s in ("right", "left"):
            if x[s]["bend_ratio_r"]["value"] != er or x[s]["tip_angle"]["value"] != ea:
                f.append(f"{x['spec']} {s}: r {x[s]['bend_ratio_r']['value']} vs {er}; a {x[s]['tip_angle']['value']} vs {ea}")
    return f


@test("T05", "temple", "FORMAT", "2026-12-15", "labels: measured = PHOTO SHAPE + INFERRED BY SYMMETRY; all others GUESS; EyeBuyDirect never measured",
      "owner's review 2026-12-15 (angled views are projections only); 15-temple.md 8")
def _():
    f = []
    for x in recs():
        meas = x["checks"]["measured"]
        for s in ("right", "left"):
            src = x[s]["bend_ratio_r"]["source"]
            if meas and not ("PHOTO-DERIVED ESTIMATE" in src and "JOINT PROXY" in src and "INFERRED BY SYMMETRY" in src):
                f.append(f"{x['spec']} {s}: {src[:40]}")
            if not meas and not (src.startswith("GUESS") or (abstained(x) and src.startswith("NOT MEASURABLE"))):
                f.append(f"{x['spec']} {s}: {src[:40]}")
        if meas and not x["shop"].startswith("Zenni"):
            f.append(f"{x['spec']}: EyeBuyDirect marked measured")
    return f


@test("T06", "temple", "PHYSICS", "2026-12-15", "centre line: path length = L, starts at the root, bend at root + l1 along +z, tip goes down and back",
      "15-temple.md 9 rule 7 (ISO two-axis model)")
def _():
    f = []
    for x in recs():
        if abstained(x):
            if any(x[s]["centre_line"]["value"] != NMV for s in ("right", "left")):
                f.append(f"{x['spec']}: abstained but has a centre line")
            continue
        for s in ("right", "left"):
            t = x[s]; P = t["centre_line"]["value"]; L = x["temple_length_L"]["value"]
            plen = sum(math.dist(a, b) for a, b in zip(P, P[1:]))
            if abs(plen - L) > 0.05:
                f.append(f"{x['spec']} {s}: path {plen:.2f} vs L {L}")
            if P[0] != t["root"]["value"]:
                f.append(f"{x['spec']} {s}: path does not start at the root")
            B, E = t["bend_point"]["value"], t["end_point"]["value"]
            if not (E[1] < B[1] and E[2] > B[2] and abs(B[2] - t["root"]["value"][2] - t["length_to_bend_l1"]["value"]) < 0.02):
                f.append(f"{x['spec']} {s}: bend/end geometry")
    return f


@test("T07", "temple", "FORMAT", "2026-12-15", "no top view: cross-section width NOT MEASURABLE; spread, tilt, pose labelled GUESS",
      "owner's review 2026-12-15 point 8; 15-temple.md 8")
def _():
    f = []
    for x in recs():
        for s in ("right", "left"):
            t = x[s]
            if t["cross_section_width"]["value"] != "not measurable":
                f.append(f"{x['spec']} {s}: width")
            for k in ("spread_outward", "side_tilt", "pose"):
                if not t[k]["source"].startswith("GUESS"):
                    f.append(f"{x['spec']} {s}: {k} not GUESS")
    return f


@test("T08", "temple", "FORMAT", "2026-12-15", "no product-name or hand-list rules in the temple code (scalable: decisions from photo evidence only)",
      "owner's review 2026-12-15: startswith('Black') and a by-eye tip list were hidden per-spec rules; both removed")
def _():
    import re as _re
    f = []
    for rel in CODE["paths"]:
        code = (ROOT / rel).read_text(encoding="utf-8")
        body = "\n".join(l for l in code.splitlines() if not l.strip().startswith("#") and '"""' not in l)
        for pat in (r'startswith\("Black"\)', r'"\d{5,7}"', r'"(Mandi|Aura|Pacific|Morla)"', r"CUT_TIP"):
            if _re.search(pat, body):
                f.append(f"{rel}: pattern {pat}")
    return f


@test("T09", "temple", "CROSS", "2026-12-15", "GUESS values only inside the frame category of the measured set; ambiguous or angled views are never measured",
      "owner's review 2026-12-15: do not apply a small sample's median to other categories; 15-temple.md 11")
def _():
    f = []; R = recs()
    cats = {x["frame_category"]["value"] for x in R if x["checks"]["measured"]}
    for x in R:
        if x["checks"].get("status", "guess") == "guess" and x["frame_category"]["value"] not in cats:
            f.append(f"{x['spec']}: GUESS outside category {x['frame_category']['value']}")
        if x["checks"]["measured"] and x["photo_evidence"]["view_status"]["value"] != "true side":
            f.append(f"{x['spec']}: measured from a {x['photo_evidence']['view_status']['value']} photo")
    return f
