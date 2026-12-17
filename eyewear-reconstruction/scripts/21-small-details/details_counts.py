"""Part 9: every number written in 21-small-details.md section 9, counted from details-29.json (not typed from memory,
mistake 45). Writes results/21-small-details/details_counts.json."""
import collections, json, pathlib

ROOT = pathlib.Path(__file__).resolve().parents[2]
D = ROOT / "results/21-small-details"
R = json.loads((D / "details-29.json").read_text(encoding="utf-8"))["records"]
C = lambda it: dict(collections.Counter(it))
kind = lambda v: v if isinstance(v, str) else "dict/list"
out = {
    "records": len(R),
    "inspection_folded_top": C(x["inspection"]["folded_top_view"] for x in R),
    "temple_print_vs_seller": C(x["shop"] + " | " + x["temple_print_vs_seller"]["value"] for x in R),
    "brand_logo_kind": C(("logo seen" if not str(x["brand_logo"]["value"]).startswith(("partly", "inspected", "no such", "not"))
                          else str(x["brand_logo"]["value"]).split(":")[0].split(",")[0]) for x in R),
    "brand_logo_values": C(str(x["brand_logo"]["value"]) for x in R),
    "compliance": C(json.dumps(x["compliance_marking"]["value"]) for x in R),
    "origin": C(("seen" if not str(x["origin_marking"]["value"]).startswith(("partly", "inspected", "not")) else
                 str(x["origin_marking"]["value"]).split(":")[0]) for x in R),
    "front_marks": C((json.dumps(x["front_face_marks"]["value"]["count"]) + " " + x["front_face_marks"]["value"]["shape"] + " "
                      + x["front_face_marks"]["value"]["colour"]) if isinstance(x["front_face_marks"]["value"], dict)
                     else x["front_face_marks"]["value"] for x in R),
    "front_marks_frames": [x["spec"] for x in R if isinstance(x["front_face_marks"]["value"], dict)],
    "front_marks_unclear": [x["spec"] for x in R if x["front_face_marks"]["value"] == "unclear"],
    "function": C(x["front_face_marks"]["function"] for x in R),
    "vs_part3": C(x["front_marks_vs_part3"]["value"] for x in R),
    "hinge_cross": C(x["hinge_hardware_seen"]["cross_check_part3"] for x in R),
    "hinge_note_frames": [x["spec"] for x in R if x["hinge_hardware_seen"]["cross_check_part3"].startswith("note")],
    "edge_pieces": {x["spec"]: x["edge_pieces"]["value"] for x in R if not str(x["edge_pieces"]["value"]).startswith(("inspected", "not"))},
    "decoration": {x["spec"]: [x["arm_outer_decoration"]["value"], x["arm_outer_decoration"].get("correction")] for x in R
                   if not str(x["arm_outer_decoration"]["value"]).startswith(("inspected", "not"))},
    "seller_statements": {x["spec"]: x["seller_statement"]["value"] for x in R if x["seller_statement"]["value"] != "none"},
    "temple_tip_print": {x["spec"]: x["temple_tip_print"]["value"] for x in R if x["temple_tip_print"]["value"] != "not inspected for this field"},
}
(D / "details_counts.json").write_text(json.dumps(out, indent=1, ensure_ascii=False), encoding="utf-8")
print(json.dumps(out, indent=1, ensure_ascii=False))
