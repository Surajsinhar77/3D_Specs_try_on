"""Look tests (part 8). Input: results/20-look/look-29.json (path changeable with run_all.py --look FILE).
Rules: research/20-look.md sections 8-9; scripts/20-look/build_look.py."""
import json, re
from framework import test, load, ROOT

LOOK = {"path": "results/20-look/look-29.json"}
CODE = ["scripts/20-look/build_look.py", "scripts/20-look/zoom_look.py", "scripts/20-look/exp_colour_counter.py"]
TOP = {"spec", "product_id", "shop", "use", "schema_note", "seller", "observed", "finish", "colour_conflict",
       "photo_colour_estimate", "render"}


def recs():
    return load(LOOK["path"])["records"]


def triple(v):
    return isinstance(v, dict) and {"value", "unit", "source"} <= set(v)


@test("K01", "look", "FORMAT", "2026-12-16", "29 specs, schema look-v1, only the agreed top fields (one field = one property), value/unit/source on seller, observed, finish, conflict and photo colour",
      "20-look.md 8; review 1 point 5; mistake 45")
def _():
    d = load(LOOK["path"]); f = [] if d.get("schema") == "look-v1" and len(d["records"]) == 29 else ["schema/count"]
    for x in d["records"]:
        if set(x) != TOP:
            f.append(f"{x['spec']}: fields {sorted(set(x) ^ TOP)}")
            continue
        vals = list(x["seller"].values()) + [v for k, v in x["observed"].items() if k != "note"] + [x["finish"], x["colour_conflict"], x["photo_colour_estimate"]]
        if not all(triple(v) for v in vals):
            f.append(f"{x['spec']}: a field without value/unit/source")
    return f


@test("K02", "look", "CROSS", "2026-12-16", "seller composition and colour name equal sizes.json verbatim; finish_word = 'Matte' only where the colour name has it, labelled a seller description",
      "20-look.md 8; review 1 point 3")
def _():
    S = {}
    for sz in (ROOT / "data").glob("shop-frames*/*/*/sizes.json"):
        j = json.loads(sz.read_text(encoding="utf-8")); S[str(j["product_id"])] = j
    f = []
    for x in recs():
        s = S[x["product_id"]]
        mat = (s.get("page_text_lines") or {}).get("Material") or (s.get("frame_design_as_written") or {}).get("Material")
        if x["seller"]["composition"]["value"] != mat or x["seller"]["colour_name"]["value"] != s.get("colour"):
            f.append(f"{x['spec']}: seller fields differ from sizes.json")
        want = "Matte" if re.search(r"(?i)\bmatte\b", s.get("colour") or "") else "none"
        if x["seller"]["finish_word"]["value"] != want or "SELLER DESCRIPTION" not in x["seller"]["finish_word"]["source"]:
            f.append(f"{x['spec']}: finish_word")
    return f


@test("K03", "look", "KNOWN", "2026-12-16", "photo colour NOT MEASURED while the held-out colour test fails",
      "exp_colour_counter.json CT2 (51 % on non-black); review 1 points 1-2")
def _():
    if load("results/20-look/exp/exp_colour_counter.json")["CT2"]["pass"]:
        return ["the colour counter test passes: section 8 and this test must be revised (dated amendment)"]
    return [f"{x['spec']}: photo colour given" for x in recs() if x["photo_colour_estimate"]["value"] != "not measured"]


@test("K04", "look", "CROSS", "2026-12-16", "observed fields equal look-observed-29.json (dated full-size by-eye data), labelled BY EYE; nothing observed without a record",
      "20-look.md 8-9; mistake 41")
def _():
    O = load("results/20-look/look-observed-29.json")["by_product_id"]; f = []
    for x in recs():
        o = O.get(x["product_id"]); ob = x["observed"]
        if not o:
            if any(v["value"] != "unverified" for k, v in ob.items() if k != "note"):
                f.append(f"{x['spec']}: observed without a record")
            continue
        for k in ("front_colour", "finish", "opacity"):
            if ob[k]["value"] != o[k] or not ob[k]["source"].startswith("BY EYE"):
                f.append(f"{x['spec']}: observed {k}")
        if ob["pattern"]["value"] != (o["pattern"] or "none observed") or ob["visible_metal"]["value"] != (o["visible_metal"] or "none observed"):
            f.append(f"{x['spec']}: observed pattern / metal")
    return f


@test("K05", "look", "KNOWN", "2026-12-16", "finish rule recomputed: seller word + observation agree / one only / conflict / unknown; colour conflict when the seller family and the observed family differ",
      "20-look.md 8; review 1 point 3")
def _():
    f = []
    fam = lambda t: next((n for n, p in (("charcoal grey", r"charcoal|gr[ae]y"), ("black", r"black"), ("navy", r"navy|blue"),
                                         ("burgundy", r"burgundy|red")) if re.search(p, (t or "").lower())), "unknown")
    for x in recs():
        w, seen = x["seller"]["finish_word"]["value"], x["observed"]["finish"]["value"]
        want = ("matte" if w == "Matte" and seen in ("matte", "unclear", "unverified") else "conflict" if w == "Matte"
                else seen if seen in ("matte", "glossy") else "unknown")
        if x["finish"]["value"] != want:
            f.append(f"{x['spec']}: finish {x['finish']['value']} vs rule {want}")
        c = fam(x["seller"]["colour_name"]["value"]) != fam(x["observed"]["front_colour"]["value"]) and x["observed"]["front_colour"]["value"] != "unverified"
        if (x["colour_conflict"]["value"] == "conflict") != c:
            f.append(f"{x['spec']}: colour conflict flag")
    return f


@test("K06", "look", "FORMAT", "2026-12-16", "render is a labelled RENDER CHOICE from render-presets.json: front metallic 0, metal parts metallic 1 only for observed metal, roughness from the finish preset, lens labelled ASSUMED RENDER CONFIGURATION",
      "review 1 points 5-8; glTF metallic-roughness inputs are render settings")
def _():
    P = load("results/20-look/render-presets.json"); f = []
    for x in recs():
        r = x["render"]; metal = x["observed"]["visible_metal"]["value"]
        n_metal = len(metal) if isinstance(metal, list) else 0
        if not r["label"].startswith("RENDER CHOICE") or "ASSUMED RENDER CONFIGURATION" not in r["lens"]["label"]:
            f.append(f"{x['spec']}: render labels")
        if r["front"]["metallic"] != 0 or len(r["metal_parts"]) != n_metal or any(m["metallic"] != 1 for m in r["metal_parts"]):
            f.append(f"{x['spec']}: metallic does not follow the observed metal parts")
        if r["front"]["roughness"] != P["roughness_by_finish"].get(x["finish"]["value"], P["roughness_by_finish"]["unclear"]):
            f.append(f"{x['spec']}: roughness not from the finish preset")
        if r["front"]["base_colour"] not in P["base_colour_by_family"].values():
            f.append(f"{x['spec']}: base colour not a preset")
    return f


@test("K07", "look", "FORMAT", "2026-12-16", "no product-name or hand-list rules in the look code (observations live in the dated data file)",
      "same scan as T08/P06/N06/D06")
def _():
    f = []
    for rel in CODE:
        body = "\n".join(l for l in (ROOT / rel).read_text(encoding="utf-8").splitlines() if not l.strip().startswith("#") and '"""' not in l)
        for pat in (r'"\d{5,7}"', r'"(Surrey|Romy|Aura|Hubris|Mandi|Jasmine|Spencer|Botanist|Emory)"', r'startswith\("Black"\)'):
            if re.search(pat, body):
                f.append(f"{rel}: {pat}")
    return f
