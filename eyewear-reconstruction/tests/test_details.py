"""Small details tests (part 9). Input: results/21-small-details/details-29.json (path changeable with run_all.py --details FILE).
Rules: research/21-small-details.md sections 7-9; scripts/21-small-details/build_details.py."""
import json, re
from framework import test, load, ROOT

DETAILS = {"path": "results/21-small-details/details-29.json"}
CODE = ["scripts/21-small-details/build_details.py", "scripts/21-small-details/zoom_inside_front.py",
        "scripts/21-small-details/zoom_side_print.py", "scripts/21-small-details/compare_print.py"]
TOP = {"spec", "product_id", "shop", "use", "schema_note", "inspection", "temple_print", "temple_print_vs_seller", "brand_logo",
       "compliance_marking", "origin_marking", "temple_tip_print", "hinge_hardware_seen", "front_face_marks",
       "front_marks_vs_part3", "edge_pieces", "arm_outer_decoration", "seller_statement", "screws", "render", "note"}
VALUED = TOP - {"spec", "product_id", "shop", "use", "schema_note", "inspection", "render", "note"}
NOT_SEEN = {"not inspected", "no such view", "inspected, none seen", "not inspected for this field"}


def recs():
    return load(DETAILS["path"])["records"]


def sizes():
    S = {}
    for sz in (ROOT / "data").glob("shop-frames*/*/*/sizes.json"):
        j = json.loads(sz.read_text(encoding="utf-8")); S[str(j["product_id"])] = j
    return S


@test("G01", "details", "FORMAT", "2026-12-17", "29 specs, schema details-v1, only the agreed fields, value/unit/source on every observed field, inspection state per view",
      "21-small-details.md 8; review 1 points 4-5")
def _():
    d = load(DETAILS["path"]); f = [] if d.get("schema") == "details-v1" and len(d["records"]) == 29 else ["schema/count"]
    for x in d["records"]:
        if set(x) != TOP:
            f.append(f"{x['spec']}: fields {sorted(set(x) ^ TOP)}"); continue
        if any(not ({"value", "unit", "source"} <= set(x[k])) for k in VALUED):
            f.append(f"{x['spec']}: a field without value/unit/source")
        if set(x["inspection"]) != {"side_strip", "folded_top_view", "front_photo"}:
            f.append(f"{x['spec']}: inspection views")
    return f


@test("G02", "details", "CROSS", "2026-12-17", "temple print equals the dated by-eye reading; print-vs-seller recomputed by numbers equals the stored result (MISMATCH written, never hidden)",
      "temple-print-observed.json; print_vs_seller.json; review 1 point 1")
def _():
    O = load("results/21-small-details/temple-print-observed.json")["by_product_id"]; S = sizes(); f = []
    for x in recs():
        o = O.get(x["product_id"])
        want = (o["print"] or "not readable") if o else "not inspected"
        if x["temple_print"]["value"] != want:
            f.append(f"{x['spec']}: temple print differs from the reading")
        m = re.search(r"(\d+)\s*□\s*(\d+)[\s-]+(\d+)", (o or {}).get("print") or "")
        seller = [int(v) for v in re.findall(r"\d+", S[x["product_id"]].get("size_string") or "")]
        res = "not inspected" if not o else "no readable print" if not m else ("match" if [int(g) for g in m.groups()] == seller else "MISMATCH")
        if x["temple_print_vs_seller"]["value"] != res:
            f.append(f"{x['spec']}: print vs seller {x['temple_print_vs_seller']['value']} vs recomputed {res}")
    return f


@test("G03", "details", "KNOWN", "2026-12-17", "no observed value from a view that was not inspected or does not exist; the bare words 'not seen' are never used",
      "review 1 point 4 ('not seen' must not mean 'not inspected'); mistake 45 (j)")
def _():
    f = []
    for x in recs():
        if x["inspection"]["folded_top_view"] in ("no such view", "not inspected") and x["compliance_marking"]["value"] not in NOT_SEEN:
            f.append(f"{x['spec']}: compliance value without a folded-arm front-top view")
        if x["inspection"]["front_photo"] == "not inspected" and x["front_face_marks"]["value"] != "not inspected":
            f.append(f"{x['spec']}: front marks without a front inspection")
        for k in VALUED:
            if x[k]["value"] is None:
                f.append(f"{x['spec']}: {k} is null (say 'inspected, none legible' or 'not inspected')")
            if str(x[k]["value"]).strip().lower() == "not seen":
                f.append(f"{x['spec']}: {k} uses the bare words 'not seen'")
    return f


@test("G04", "details", "CROSS", "2026-12-17", "brand, compliance and origin markings equal the dated observations and stay separate: no CE in the brand field, no shop name in the compliance field",
      "review 1 point 5 (CE is a compliance marking; European Commission); details-observed.json")
def _():
    O = load("results/21-small-details/details-observed.json")["by_product_id"]; f = []
    for x in recs():
        o = O.get(x["product_id"]); shop = re.sub(r"[^a-z]", "", x["shop"].lower().split()[0])
        if o and o.get("folded_top_view") not in ("no such view",) and x["brand_logo"]["value"] != o.get("brand_logo"):
            f.append(f"{x['spec']}: brand differs from the observation")
        if o and x["compliance_marking"]["value"] != o.get("compliance_marking"):
            f.append(f"{x['spec']}: compliance differs from the observation")
        if re.search(r"\bCE\b", str(x["brand_logo"]["value"])):
            f.append(f"{x['spec']}: CE inside the brand field")
        if shop and shop in re.sub(r"[^a-z]", "", str(x["compliance_marking"]["value"]).lower()):
            f.append(f"{x['spec']}: shop name inside the compliance field")
    return f


@test("G05", "details", "CROSS", "2026-12-17", "front-face marks equal the observations; their function is never claimed beyond 'passes through the front'; the part 3 comparison is recomputed and part 3 is unchanged",
      "review 1 point 6; 14-hinge.md 6 (a mark is not proof of a rivet)")
def _():
    O = load("results/21-small-details/details-observed.json")["by_product_id"]
    import test_hinge   # follows run_all.py --hinge, so a changed hinge copy reaches this test (part 7 lesson, D03)
    H = {r["spec"]: r["mounting_style"]["value"] for r in load(test_hinge.HINGE["path"])["records"]}; f = []
    for x in recs():
        o = (O.get(x["product_id"]) or {}).get("front_face_marks", "not inspected")
        v = x["front_face_marks"]["value"]
        if isinstance(o, dict):
            if v != {k: o[k] for k in ("count", "shape", "colour")}:
                f.append(f"{x['spec']}: marks differ from the observation")
        elif v != ("inspected, none seen" if o is None else o):
            f.append(f"{x['spec']}: marks value {v} vs observation {o}")
        if re.search(r"\bhold(s)? the hinge\b", x["front_face_marks"].get("function", "")):
            f.append(f"{x['spec']}: function claims what the mark holds")
        has, p3 = isinstance(o, dict), H[x["spec"]] == "rivet-like marks visible"
        want = "agree" if (o is None or has) and has == p3 else "DISAGREE" if (o is None or has) else "not decidable"
        if not x["front_marks_vs_part3"]["value"].startswith(want):
            f.append(f"{x['spec']}: part 3 comparison {x['front_marks_vs_part3']['value'][:12]} vs recomputed {want}")
    return f


@test("G06", "details", "FORMAT", "2026-12-17", "no mm for any detail (no unit mm, screw size NOT MEASURABLE); OCR not used; render not built",
      "mistake 36/37 (no mm from photos); review 1 points 2 and 7")
def _():
    f = []
    for x in recs():
        if any(x[k].get("unit") not in (None,) for k in VALUED):
            f.append(f"{x['spec']}: a unit on a detail field")
        if "NOT MEASURABLE" not in x["screws"].get("size", ""):
            f.append(f"{x['spec']}: screw size not labelled NOT MEASURABLE")
        if not x["render"]["label"].startswith("NOT BUILT"):
            f.append(f"{x['spec']}: render built")
        if any("ocr" in str(x[k]["source"]).lower() for k in VALUED):
            f.append(f"{x['spec']}: a value from OCR")
    return f


@test("G08", "details", "KNOWN", "2026-12-17", "the arm-outer record states the rows inspected, and they cover the whole frame in the side photo (a 'none seen' never comes from a crop narrower than the object)",
      "owner's Bristol 3D comparison 2026-12-17: the 22 % strip missed Bristol's arm dots; docs/06-SCALE-LESSONS.md B 12; mistake 45")
def _():
    I = {i["product_id"]: i for i in load("results/21-small-details/evidence/side-full/index.json")}; f = []
    for x in recs():
        d = x["arm_outer_decoration"]; i = I.get(x["product_id"])
        if d["value"] == "not inspected":
            continue
        rows = d.get("inspected_rows")
        if not rows or not i or rows[0] > i["frame_rows"][0] or rows[1] < i["frame_rows"][1]:
            f.append(f"{x['spec']}: inspected rows {rows} do not cover the frame rows {i and i['frame_rows']}")
    return f


@test("G07", "details", "FORMAT", "2026-12-17", "no product-name or product-id rules in the details code (observations live in the dated data files)",
      "same scan as T08/P06/N06/D06/K07")
def _():
    S = sizes(); keys = {str(j["product_id"]) for j in S.values()} | {j["product_name"] for j in S.values()}; f = []
    for rel in CODE:
        body = "\n".join(l for l in (ROOT / rel).read_text(encoding="utf-8").splitlines() if not l.strip().startswith("#") and '"""' not in l)
        for lit in re.findall(r'"([^"\n]{3,})"', body):
            if lit in keys:
                f.append(f"{rel}: literal {lit}")
    return f
