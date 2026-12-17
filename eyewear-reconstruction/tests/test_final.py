"""Final check tests (part 10). Input: results/22-final-check/final-29.json (path changeable with run_all.py --final FILE).
Rules: research/22-final-check.md sections 7-9; scripts/22-final-check/build_final.py."""
import collections, json, re
from framework import test, load, ROOT

FINAL = {"path": "results/22-final-check/final-29.json"}
PARTS = {"lens": "results/12-lens/lens-29.json", "front": "results/13-front/front-29.json", "hinge": "results/14-hinge/hinge-29.json",
         "temple": "results/15-temple/temple-29.json", "tip": "results/16-temple-tip/tip-29.json", "nose": "results/18-nose-pads/nose-29.json",
         "depth": "results/19-depth-curve/depth-29.json", "look": "results/20-look/look-29.json", "details": "results/21-small-details/details-29.json"}
CROSS = ["X01", "X02", "X03", "T02", "P02", "N02", "D03", "G05"]
TOP = {"identity", "use", "schema_note", "part_status", "consistency", "label_summary", "weight_diagnostic", "pending", "parts"}
CODE = ["scripts/22-final-check/build_final.py", "scripts/22-final-check/exp_weight.py", "scripts/22-final-check/data_check.py",
        "scripts/22-final-check/weight_definition.py", "scripts/22-final-check/label_inventory.py"]


def recs():
    return load(FINAL["path"])["records"]


def part_paths():
    """The part files as the part tests see them, so run_all.py --front / --hinge / ... copies reach Q02 and Q03 (the
    D03 / G05 lesson). The lens has no override option: its fixed path is used."""
    import test_front, test_hinge, test_temple, test_tip, test_nose, test_depth, test_look, test_details
    return {"lens": PARTS["lens"], "front": test_front.FRONT["path"], "hinge": test_hinge.HINGE["path"],
            "temple": test_temple.TEMPLE["path"], "tip": test_tip.TIP["path"], "nose": test_nose.NOSE["path"],
            "depth": test_depth.DEPTH["path"], "look": test_look.LOOK["path"], "details": test_details.DETAILS["path"]}


def sizes():
    S = {}
    for sz in (ROOT / "data").glob("shop-frames*/*/*/sizes.json"):
        j = json.loads(sz.read_text(encoding="utf-8")); S[j["product_name"]] = j
    return S


def key_of(r, S):
    n = r.get("spec") or r.get("product")
    return (S[n]["shop"], str(S[n]["product_id"]))


@test("Q01", "final", "FORMAT", "2026-12-17", "29 records, schema final-v1, only the agreed fields, identity = shop + product_id + name",
      "22-final-check.md 8; review 1 point 5")
def _():
    d = load(FINAL["path"]); f = [] if d.get("schema") == "final-v1" and len(d["records"]) == 29 else ["schema/count"]
    for x in d["records"]:
        if set(x) != TOP or set(x["identity"]) != {"shop", "product_id", "name"} or set(x["parts"]) != set(PARTS):
            f.append(f"{x['identity'].get('name')}: fields")
    return f


@test("Q02", "final", "CROSS", "2026-12-17", "every part record is copied UNCHANGED from its part file (exact equality, joined on shop + product_id)",
      "22-final-check.md 8 (an evidence ledger: copy, never recompute)")
def _():
    S = sizes(); f = []
    src = {k: {key_of(r, S): r for r in load(v)["records"]} for k, v in part_paths().items()}
    for x in recs():
        key = (x["identity"]["shop"], x["identity"]["product_id"])
        for k in PARTS:
            if x["parts"][k] != src[k].get(key):
                f.append(f"{x['identity']['name']}: {k} differs from its part file")
    return f


@test("Q03", "final", "CROSS", "2026-12-17", "identity one-to-one: every (shop, product_id) appears exactly once in each of the 9 part files; recomputed",
      "review 1 point 5; review1_checks.json C3 (6 files carry only the display name)")
def _():
    S = sizes(); f = []
    counts = {k: collections.Counter(key_of(r, S) for r in load(v)["records"]) for k, v in part_paths().items()}
    keys = set().union(*[set(c) for c in counts.values()])
    if len(keys) != 29:
        f.append(f"{len(keys)} identities in the part files, expected 29")
    for x in recs():
        key = (x["identity"]["shop"], x["identity"]["product_id"])
        got = {k: counts[k][key] for k in PARTS}
        if any(v != 1 for v in got.values()) or x["consistency"]["identity_one_to_one"]["records_per_file"] != got:
            f.append(f"{x['identity']['name']}: not one-to-one {got}")
    return f


@test("Q04", "final", "CROSS", "2026-12-17", "part status equals part-status.json and every quoted status line is found at its file:line in the research notes",
      "review 1 point 5 ('a file existing is not accepted'); part-status.json")
def _():
    P = load("results/22-final-check/part-status.json")["parts"]; f = []
    for k, v in P.items():
        path, line = v["where"].rsplit(":", 1)
        lines = (ROOT / path).read_text(encoding="utf-8").splitlines()
        if v["quote"].lstrip("﻿") not in lines[int(line) - 1].lstrip("﻿"):
            f.append(f"{k}: quote not found at {v['where']}")
    for x in recs():
        if x["part_status"] != P:
            f.append(f"{x['identity']['name']}: part status differs"); break
    return f


@test("Q05", "final", "KNOWN", "2026-12-17", "label summary recomputed with the explicit label map (one count per value/source field); totals equal; unmapped counted, never guessed",
      "review 1 point 4; label-map.json")
def _():
    M = load("results/22-final-check/label-map.json")["rules"]; f = []

    def walk(o, c):
        if isinstance(o, dict):
            if "value" in o and "source" in o:
                h = re.split(r" \(|;", str(o["source"]).strip())[0].strip()
                c[next((cl for p, cl in M if re.search(p, h)), "unmapped")] += 1
            for v in o.values():
                walk(v, c)
        elif isinstance(o, list):
            for v in o:
                walk(v, c)
    for x in recs():
        c = collections.Counter(); walk(x["parts"], c)
        if dict(c) != x["label_summary"]["counts"] or sum(c.values()) != x["label_summary"]["total"]:
            f.append(f"{x['identity']['name']}: label summary differs from the recount")
    return f


@test("Q06", "final", "KNOWN", "2026-12-17", "weight diagnostic: checkable only if the seller states 'without lenses' AND material is 'Acetate'; numbers equal T1; flag only above 20 %; cause undetermined; header says it validates no dimension",
      "review 1 points 1-3; exp_weight.json; review1_checks.json C2 (107 of 180 combinations)")
def _():
    S = sizes(); W = {r["spec"]: r["says_without_lenses"] for r in load("results/22-final-check/weight_definition.json")["rows"]}
    T = {r["spec"]: r for r in load("results/22-final-check/exp/exp_weight.json")["rows"]}
    d = load(FINAL["path"]); f = []
    if "validates NO dimension" not in d["weight_criterion"]["text"] or "combinations" not in d["weight_criterion"]["sweep"]:
        f.append("header does not state the limit of the weight criterion")
    for x in d["records"]:
        n = x["identity"]["name"]; s = S[n]; w = x["weight_diagnostic"]
        mat = (s.get("page_text_lines") or {}).get("Material") or (s.get("frame_design_as_written") or {}).get("Material")
        checkable = bool(W.get(n)) and mat == "Acetate"
        if checkable != w["status"].startswith("checked"):
            f.append(f"{n}: checkable {checkable} vs status {w['status'][:12]}"); continue
        if checkable:
            t = T[n]; pct = round((t["pred_g"] - t["seller_g"]) / t["seller_g"] * 100, 1)
            if (w["prediction_g"], w["seller_g"]) != (t["pred_g"], t["seller_g"]) or abs(w["residual_pct"] - pct) > 0.11:
                f.append(f"{n}: numbers differ from T1")
            if (w["flag"] == "review") != (abs(w["residual_pct"]) > 20) or (w["flag"] == "review" and w["cause"] != "undetermined"):
                f.append(f"{n}: flag / cause rule")
        elif not w.get("reasons"):
            f.append(f"{n}: not checkable without a reason")
    return f


@test("Q07", "final", "CROSS", "2026-12-17", "the stored cross-part results equal a fresh call of X01-X03, T02, P02, N02, D03, G05, and all pass",
      "22-final-check.md 8-9 (amended: test functions called, not a report file)")
def _():
    import framework
    fresh = {t["id"]: (not t["fn"]()) for t in framework.REGISTRY if t["id"] in CROSS}; f = []
    if set(fresh) != set(CROSS):
        return [f"cross tests not all registered: {sorted(set(CROSS) - set(fresh))}"]
    for x in recs():
        c = x["consistency"]["cross_part_tests"]
        if c["tests"] != fresh or c["result"] != ("pass" if all(fresh.values()) else "FAIL or missing") or c["result"] != "pass":
            f.append(f"{x['identity']['name']}: stored cross results differ from a fresh call or not all pass")
    return f


@test("Q08", "final", "KNOWN", "2026-12-17", "pending present for all 9 parts; hinge, temple, tip carry the pointer from part-status.json (their files have no pending field)",
      "22-final-check.md 7 point 6")
def _():
    P = load("results/22-final-check/part-status.json")["pending_pointers"]; f = []
    for x in recs():
        if set(x["pending"]) != set(PARTS):
            f.append(f"{x['identity']['name']}: pending parts"); continue
        for k, v in P.items():
            if x["pending"][k] != "see " + v:
                f.append(f"{x['identity']['name']}: {k} pointer")
    return f


@test("Q09", "final", "FORMAT", "2026-12-17", "no product-name or product-id rules in the final-check code",
      "same scan as T08/P06/N06/D06/K07/G07")
def _():
    S = sizes(); keys = {str(j["product_id"]) for j in S.values()} | set(S); f = []
    for rel in CODE:
        body = "\n".join(l for l in (ROOT / rel).read_text(encoding="utf-8").splitlines() if not l.strip().startswith("#") and '"""' not in l)
        for lit in re.findall(r'"([^"\n]{3,})"', body):
            if lit in keys:
                f.append(f"{rel}: literal {lit}")
    return f
