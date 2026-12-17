"""Part 9 small details, build v1 (2026-12-17; research/21-small-details.md section 8, after review 1). No names or hand
lists in code: every observation comes from the dated data files.
Inputs: results/13-front/front-29.json (the 29, order, shop), data/shop-frames*/.../sizes.json (seller size string),
results/21-small-details/side-full-observed.json + evidence/side-full/index.json (arm outer side, whole frame; added
2026-12-17 after the owner's Bristol 3D comparison),
results/21-small-details/temple-print-observed.json (side strips, BY EYE), results/21-small-details/details-observed.json
(folded-arm front-top views, labelled "inside" at collection, + front photos, BY EYE), results/21-small-details/page_context.json (seller page text: rivet sentences),
results/14-hinge/hinge-29.json (part 3: hinge_type, mounting_style; read only, cross-check).
Output: results/21-small-details/details-29.json (schema details-v1).
Rules:
- every observed field carries the inspection state of its view; a frame or view without a record = "not inspected".
- temple_print copied as printed; temple_print_vs_seller by numbers only; MISMATCH written, never decided.
- markings in separate fields: brand_logo, compliance_marking, origin_marking (+ temple_tip_print where recorded).
- front_face_marks: count / shape / colour as observed; function "not known" (passing through the front, seen from
  behind, is written; what they hold is not decided); compared with part 3 mounting_style, a disagreement written.
- hinge hardware: words from the side strip; compared with part 3 hinge_type only through the words "long metal
  housing" (spring housing) as a written cross-check; part 3 values never changed.
- side-strip dots on a frame that also has front-face marks: written "may be the same marks seen at an angle", not
  counted twice.
- screws: the photos show hinge barrels, but a screw head was not identified on any frame: "not identified"; size
  NOT MEASURABLE. No mm for any detail. OCR not used. Render NOT built (owner's paste 2026-12-17)."""
import json, pathlib, re

ROOT = pathlib.Path(__file__).resolve().parents[2]
D = ROOT / "results/21-small-details"
rd = lambda p: json.loads(p.read_text(encoding="utf-8"))
V = lambda v, s, **k: dict({"value": v, "unit": None, "source": s}, **k)
FRONT = rd(ROOT / "results/13-front/front-29.json")["records"]
TP = rd(D / "temple-print-observed.json"); DO = rd(D / "details-observed.json")
PAGE = rd(D / "page_context.json")["by_frame"]
HINGE = {r["spec"]: r for r in rd(ROOT / "results/14-hinge/hinge-29.json")["records"]}
SIZES = {}
for sz in (ROOT / "data").glob("shop-frames*/*/*/sizes.json"):
    j = rd(sz); SIZES[j["product_name"]] = j
TP_SRC = f"BY EYE READING, side photo strip at full size ({TP['date']}; temple-print-observed.json)"
DO_SRC = f"BY EYE, full size ({DO['date']}; details-observed.json)"
SF = rd(D / "side-full-observed.json")
SFI = {i["product_id"]: i["rows_inspected"] for i in rd(D / "evidence/side-full/index.json")}
SF_SRC = f"BY EYE, whole frame in the side photo at full size ({SF['date']}; side-full-observed.json)"
nums = lambda t: [int(x) for x in re.findall(r"\d+", t or "")]


def state(v):
    return "not inspected" if v is None else v


recs = []
for f in FRONT:
    s = SIZES[f["spec"]]; pid = str(s["product_id"]); h = HINGE[f["spec"]]
    tp = TP["by_product_id"].get(pid); do = DO["by_product_id"].get(pid)
    side = next((p["file"] for p in s["photos"] if p["view"] == "side"), None)
    inside = next((p["file"] for p in s["photos"] if p["view"].startswith("inside")), None)
    insp = {"side_strip": TP["date"] if tp else "not inspected",
            "folded_top_view": (do or {}).get("folded_top_view", "not inspected"),   # renamed 2026-12-17 (view-label-corrections.json)
            "front_photo": (do or {}).get("front_photo", "not inspected")}
    # temple print
    if tp:
        txt = tp["print"]; readable = {"yes": "readable", "no": "unreadable", "partly": "partly readable"}[tp["print_readable"]]
        temple_print = V(txt if txt else "not readable", TP_SRC, readability=readable, photo=side)
        m = re.search(r"(\d+)\s*□\s*(\d+)[\s-]+(\d+)", txt or "")
        cmp_ = ("no readable print" if not m else
                "match" if [int(g) for g in m.groups()] == nums(s.get("size_string")) else "MISMATCH")
    else:
        temple_print = V("not inspected", "no side-strip record", readability="not inspected", photo=side); cmp_ = "not inspected"
    vs = V(cmp_, f"script: printed numbers vs seller size string {s.get('size_string')} (same shop: a consistency check, not an independent measurement)")
    # markings
    def mark(key):
        if do is None:
            return V("not inspected", "no record")
        return V(do.get(key), DO_SRC, view="folded-arm front-top view" if key in ("brand_logo", "compliance_marking") else "folded-arm front-top view / front photo")
    brand, compliance = mark("brand_logo"), mark("compliance_marking")
    if brand["value"] == "no such view" and tp:   # no folded-arm front-top view: the side strip is the inspected view for a logo
        brand = V(f"{tp['logo']}, far temple inner side" if tp.get("logo") else "inspected (side strip only), none legible",
                  TP_SRC, view="side strip (no folded-arm front-top view from this shop)")
    origin = V((do or {}).get("origin_marking") or ("inspected, none seen" if do else "not inspected"), DO_SRC if do else "no record")
    tip = V((do["temple_tip_print"] or "inspected, none legible") if do and "temple_tip_print" in do else "not inspected for this field",
            DO_SRC + " (front photo, temple tips)" if do and "temple_tip_print" in do else "not looked for separately on this shop's front photos")
    # front-face marks
    fm = (do or {}).get("front_face_marks", "not inspected") if do else "not inspected"
    has_marks = isinstance(fm, dict)
    part3_marks = h["mounting_style"]["value"] == "rivet-like marks visible"
    if has_marks:
        through = fm["seen_from_behind"]
        func = ("passes through the front (same marks seen from behind); what it holds: not known" if through == "yes"
                else "not known (no view from behind)" if through == "no such view" else "not known")
        front_marks = V({k: fm[k] for k in ("count", "shape", "colour")}, DO_SRC, function=func)
    else:
        front_marks = V("inspected, none seen" if fm is None else fm, DO_SRC if do else "no record", function="not applicable")
    agree = (has_marks == part3_marks) if fm in (None,) or has_marks else None
    cross3 = V("agree" if agree else "DISAGREE" if agree is False else "not decidable (observation unclear or not inspected)",
               f"part 3 mounting_style = '{h['mounting_style']['value']}' vs marks present now = {has_marks}; neither value is changed")
    # hinge hardware (side strip) vs part 3 hinge type
    hw = (tp or {}).get("hardware")
    long_housing = bool(hw and re.search(r"long metal (hinge )?housing", hw)); p3_spring = h["hinge_type"]["value"] == "spring"
    hw_cross = ("agree (long housing seen, part 3 spring)" if long_housing and p3_spring else
                "DISCREPANCY: long housing seen, part 3 not spring" if long_housing else
                "note: part 3 spring, no long housing seen in the side strip" if p3_spring else "agree (no long housing, part 3 not spring)")
    hardware = V(hw or "not inspected", TP_SRC if tp else "no record", cross_check_part3=hw_cross,
                 cross_check_note="not blind: the seller's spring list was printed before the strips were looked at")
    # arm outer side: AMENDMENT 2026-12-17 (owner's Bristol 3D comparison; mistake 45): the side strips covered only the
    # top 22 % of the side photo, so the near arm's outer side was never looked at. The value now comes from the
    # whole-frame re-inspection (side-full-observed.json) with the rows inspected; the strip's 'decoration' is history.
    # The old note "may be the front-face marks seen at an angle" is withdrawn: the whole view shows them on the arm.
    sf = SF["by_product_id"].get(pid)
    rows = SFI.get(pid)
    decoration = V(sf["arm_outer"] if sf else "not inspected", SF_SRC if sf else "no record",
                   inspected_rows=rows, correction=(sf or {}).get("correction"))
    edge = V((do or {}).get("edge_pieces") or ("inspected, none seen" if do else "not inspected"), DO_SRC if do else "no record")
    # seller statement (page text): sentences with the word rivet
    sent = [x["context"].strip() for x in PAGE.get(f["spec"], []) if x["word"] == "rivet"]
    seller_stmt = V(sent[0] if sent else "none", "SELLER page text (visible text; page_context.json)" if sent else "no rivet sentence on the page")
    screws = V("not identified", "hinge barrels are seen in the side strips, a screw head was not identified on any frame",
               size="NOT MEASURABLE (no seller data, no photo scale at the screw)")
    recs.append({"spec": f["spec"], "product_id": pid, "shop": f["shop"], "use": "INTERNAL R&D ONLY", "schema_note": "details-v1",
                 "inspection": insp, "temple_print": temple_print, "temple_print_vs_seller": vs,
                 "brand_logo": brand, "compliance_marking": compliance, "origin_marking": origin, "temple_tip_print": tip,
                 "hinge_hardware_seen": hardware, "front_face_marks": front_marks, "front_marks_vs_part3": cross3,
                 "edge_pieces": edge, "arm_outer_decoration": decoration, "seller_statement": seller_stmt, "screws": screws,
                 "render": {"label": "NOT BUILT (owner's paste 2026-12-17: don't build the render yet; 21-small-details.md 8)"},
                 "note": (do or {}).get("note")})
out = D / "details-29.json"
out.write_text(json.dumps({"schema": "details-v1", "count": len(recs), "rules": "research/21-small-details.md 8-9; build_details.py docstring",
                           "pending": "automatic print reading (review aid, fresh held-out needed), Zenni size prints (photos too small), detail sizes (NOT MEASURABLE), screws, decals, render of marks / dots / decoration",
                           "records": recs}, indent=1, ensure_ascii=False), encoding="utf-8")
for r in recs:
    fm = r["front_face_marks"]["value"]
    print(f'{r["spec"][-14:]:14s} print {r["temple_print_vs_seller"]["value"]:17s} logo {str(r["brand_logo"]["value"])[:22]:22s} '
          f'marks {str(fm)[:40]:40s} vs3 {r["front_marks_vs_part3"]["value"][:8]}')
