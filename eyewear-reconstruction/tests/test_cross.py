"""Tests between parts (lens <-> front) and snapshot tests against the last accepted results."""
import json
from framework import test, load, num, TESTS
import test_front

LENS = "results/12-lens/lens-29.json"


@test("X01", "cross", "CROSS", "2026-12-15", "front has the same 29 specs and the same photos as the lens", "13-front.md 5")
def _():
    L = {x["spec"]: x for x in load(LENS)["records"]}; F = {x["spec"]: x for x in test_front.recs()}
    f = [] if set(L) == set(F) else [f"spec sets differ: {sorted(set(L) ^ set(F))}"]
    return f + [f"{s}: photo differs" for s in set(L) & set(F) if L[s]["front_photo"] != F[s]["front_photo"]]


@test("X02", "cross", "CROSS", "2026-12-15", "front lens-centre distance equals seller A + DBL (front v2 anchor)",
      "13-front.md 10; v1 broke this by +1.18 to +4.19 mm")
def _():
    L = {x["spec"]: x for x in load(LENS)["records"]}; f = []
    for x in test_front.recs():
        l = L[x["spec"]]; c = l["lens_width"]["value"] + l["lens_position"]["gap_between_lenses_bridge"]["value"]
        d = x["lens_centres_mm"]["left"][0] - x["lens_centres_mm"]["right"][0]
        if abs(d - c) > 0.1:
            f.append(f"{x['spec']}: centre distance {d:.2f} vs A+DBL {c}")
    return f


@test("X03", "cross", "CROSS", "2026-12-15", "a lens override in lens-29 is used by the front", "lens-29 Romy lens_override")
def _():
    F = {x["spec"]: x for x in test_front.recs()}
    return [f"{x['spec']}: front did not use the lens override" for x in load(LENS)["records"]
            if x.get("lens_override") and not any("override" in e for e in F[x["spec"]]["estimates"])]


def _snap(name):
    p = TESTS / "snapshots" / name
    return json.loads(p.read_text(encoding="utf-8")) if p.exists() else None


def snapshot_values(parts=("lens", "front", "hinge", "temple", "tip", "nose", "depth", "look", "details", "final")):
    """Key numbers per spec that later runs are compared against."""
    out = {"lens": {}, "front": {}, "hinge": {}, "temple": {}, "tip": {}, "nose": {}, "depth": {}, "look": {}, "details": {}, "final": {}}
    if "final" in parts:   # added 2026-12-17 at the owner's word to save part 10 (22-final-check.md 10); the copied parts are
        import test_final  # guarded by S01-S09 and Q02, so only the ledger's own fields are kept here (exact equality)
        for x in test_final.recs():
            out["final"][x["identity"]["name"]] = {"identity": x["identity"], "part_status": x["part_status"],
                                                   "consistency": x["consistency"], "label_summary": x["label_summary"],
                                                   "weight_diagnostic": x["weight_diagnostic"], "pending": x["pending"]}
    if "details" in parts:   # added 2026-12-17 at the owner's word to save part 9 (21-small-details.md 10); no mm values: exact equality
        import test_details
        keys = ("temple_print", "temple_print_vs_seller", "brand_logo", "compliance_marking", "origin_marking", "temple_tip_print",
                "hinge_hardware_seen", "front_face_marks", "front_marks_vs_part3", "edge_pieces", "side_strip_decoration",
                "seller_statement", "screws")
        for x in test_details.recs():
            out["details"][x["spec"]] = {"inspection": x["inspection"], "values": [x[k]["value"] for k in keys],
                                         "function": x["front_face_marks"].get("function"),
                                         "hinge_cross": x["hinge_hardware_seen"].get("cross_check_part3"),
                                         "screw_size": x["screws"].get("size"), "render": x["render"]["label"]}
    if "look" in parts:   # added 2026-12-17 at the owner's word to save part 8 (20-look.md 10); no mm values in the look: exact equality
        import test_look
        for x in test_look.recs():
            out["look"][x["spec"]] = {"seller": [x["seller"][k]["value"] for k in ("composition", "colour_name", "finish_word")],
                                      "observed": [x["observed"][k]["value"] for k in ("front_colour", "finish", "opacity", "pattern", "visible_metal")],
                                      "finish": [x["finish"]["value"], x["finish"]["source"]],
                                      "conflict": x["colour_conflict"]["value"], "photo_colour": x["photo_colour_estimate"]["value"],
                                      "render_front": [x["render"]["front"][k] for k in ("base_colour", "base_colour_source", "metallic", "roughness", "alpha_mode")],
                                      "render_temples": [x["render"]["temples"]["base_colour"], x["render"]["temples"]["base_colour_source"]],
                                      "render_metal": [[m["part"], m["base_colour"]] for m in x["render"]["metal_parts"]],
                                      "render_lens_label": x["render"]["lens"]["label"]}
    if "depth" in parts:   # added 2026-12-16 at the owner's word to save part 7 (19-depth-curve.md 9)
        import test_depth
        for x in test_depth.recs():
            out["depth"][x["spec"]] = {"view": x["side_view"], "values": [x[k]["value"] for k in test_depth.FIELDS],
                                       "model_depth": x["model_uses"]["front_depth"]["value"],
                                       "model_depth_label": x["model_uses"]["front_depth"]["source"],
                                       "model_curve": x["model_uses"]["front_curve_and_tilt"]["value"]}
    if "nose" in parts:   # added 2026-12-16 at the owner's acceptance of nose pads v2 (provisional, pending in 18-nose-pads.md 7-8)
        import test_nose
        for x in test_nose.recs():
            out["nose"][x["spec"]] = {"type": x["pad_type"]["value"], "type_label": x["pad_type"]["source"],
                                      "method": x["photo_look"].get("method"), "rear_seen": x["photo_look"].get("rear_of_bridge_seen"),
                                      "posR": (x.get("pad_position_right") or {}).get("value"),
                                      "posL": (x.get("pad_position_left") or {}).get("value"),
                                      "nm": [x[k]["value"] for k in ("contact_surface", "pad_setback_z", "pad_angles")]}
    if "tip" in parts:   # added 2026-12-16 at the owner's word (tip v5 provisional, pending items listed in 16-temple-tip.md 19)
        import test_tip
        for x in test_tip.recs():
            out["tip"][x["spec"]] = {"material": x["material"]["value"], "arm": x["single_arm_height"]["value"],
                                     "tip_h": x["right"]["tip_height"]["value"],
                                     "tip_label": x["right"]["tip_height"]["source"].split(" (")[0],
                                     "thick": x["right"]["side_to_side_thickness"]["value"],
                                     "outline": isinstance(x["projected_outline"]["value"], list),
                                     "candidate": x["tip_height_candidates"]["zenni_true_side_photo_cohort_median"]["value"]}
    if "temple" in parts:   # added 2026-12-15 at the owner's acceptance (provisional prototype)
        import test_temple
        for x in test_temple.recs():
            out["temple"][x["spec"]] = {"status": x["checks"]["status"], "r": x["right"]["bend_ratio_r"]["value"],
                                        "l1": x["right"]["length_to_bend_l1"]["value"], "a": x["right"]["tip_angle"]["value"],
                                        "h": x["right"]["temple_height"]["value"], "r_label": x["right"]["bend_ratio_r"]["source"].split(" (")[0]}
    if "hinge" in parts:   # added 2026-12-15 (audit: the snapshot did not protect the hinge)
        import test_hinge
        for x in test_hinge.recs():
            out["hinge"][x["spec"]] = {"xR": x["right"]["pivot_x"]["value"], "xL": x["left"]["pivot_x"]["value"],
                                       "yR": x["right"]["pivot_y"]["value"], "yL": x["left"]["pivot_y"]["value"],
                                       "x_label": x["right"]["pivot_x"]["source"].split(" (")[0],
                                       "y_label": x["right"]["pivot_y"]["source"].split(" (")[0],
                                       "type": x["hinge_type"]["value"], "mount": x["mounting_style"]["value"]}
    for x in load(LENS)["records"]:
        out["lens"][x["spec"]] = {"A": x["lens_width"]["value"], "B": x["lens_height"]["value"],
                                  "DBL": x["lens_position"]["gap_between_lenses_bridge"]["value"],
                                  "points_R": len(x["lens_shape"]["right_lens_outline_uv"]["value"]),
                                  "points_L": len(x["lens_shape"]["left_lens_outline_uv"]["value"])}
    for x in (test_front.recs() if "front" in parts else []):
        rr = test_front.rims(x, "rim")
        out["front"][x["spec"]] = {"width": x["front_width"]["value"], "height": x["front_height"]["value"],
                                   "rimR": x["rim_plus_endpiece_mid_height"]["right"]["value"],
                                   "rimL": x["rim_plus_endpiece_mid_height"]["left"]["value"],
                                   "inset_h": x["checks"]["12_groove_inset_horizontal"]["value_mm_per_side"],
                                   "min_pure_rim": min(rr) if rr else None,
                                   "warn19": x["checks"]["19_xy_mismatch_pct"]["warning"]}
    return out


TOL_MM = 0.5


@test("S01", "cross", "SNAPSHOT", "2026-12-15", "lens seller numbers unchanged; outline point counts within 3", "accepted 2026-12-15")
def _():
    s = _snap("accepted.json")
    if s is None:
        return ["no accepted snapshot (run with --accept after the owner accepts)"]
    now = snapshot_values(("lens",))["lens"]; f = []
    for k, v in s["lens"].items():
        n = now.get(k)
        if n is None:
            f.append(f"{k}: missing"); continue
        for q in ("A", "B", "DBL"):
            if n[q] != v[q]:
                f.append(f"{k}: {q} {v[q]} -> {n[q]}")
        for q in ("points_R", "points_L"):
            if abs(n[q] - v[q]) > 3:
                f.append(f"{k}: {q} {v[q]} -> {n[q]}")
    return f


@test("S02", "cross", "SNAPSHOT", "2026-12-15", f"front numbers within {TOL_MM} mm of accepted; x/y warnings same list", "accepted 2026-12-15")
def _():
    s = _snap("accepted.json")
    if s is None:
        return ["no accepted snapshot"]
    now = snapshot_values()["front"]; f = []
    for k, v in s["front"].items():
        n = now.get(k)
        if n is None:
            f.append(f"{k}: missing"); continue
        for q in ("width", "height", "rimR", "rimL", "inset_h", "min_pure_rim"):
            a, b = v[q], n[q]
            if num(a) and num(b):
                if abs(a - b) > TOL_MM:
                    f.append(f"{k}: {q} {a} -> {b}")
            elif a != b:
                f.append(f"{k}: {q} {a} -> {b}")
        if v["warn19"] != n["warn19"]:
            f.append(f"{k}: x/y warning changed {v['warn19']} -> {n['warn19']}")
    return f


@test("S03", "cross", "SNAPSHOT", "2026-12-15", f"hinge pivots within {TOL_MM} mm of accepted; labels, type and mounting unchanged",
      "accepted as PROVISIONAL by the owner 2026-12-15 (14-hinge.md 10, 11)")
def _():
    s = _snap("accepted.json")
    if s is None or "hinge" not in s:
        return ["no accepted hinge snapshot (run with --accept after the owner accepts)"]
    now = snapshot_values()["hinge"]; f = []
    for k, v in s["hinge"].items():
        n = now.get(k)
        if n is None:
            f.append(f"{k}: missing"); continue
        for q in ("xR", "xL", "yR", "yL"):
            if abs(v[q] - n[q]) > TOL_MM:
                f.append(f"{k}: {q} {v[q]} -> {n[q]}")
        for q in ("x_label", "y_label", "type", "mount"):
            if v[q] != n[q]:
                f.append(f"{k}: {q} '{v[q]}' -> '{n[q]}'")
    return f


@test("S04", "cross", "SNAPSHOT", "2026-12-15", f"temple values within {TOL_MM} mm / unchanged ratio, angle, status and labels vs accepted",
      "accepted as a PROVISIONAL PROTOTYPE by the owner 2026-12-15 (15-temple.md 12)")
def _():
    s = _snap("accepted.json")
    if s is None or "temple" not in s:
        return ["no accepted temple snapshot (run with --accept after the owner accepts)"]
    now = snapshot_values()["temple"]; f = []
    for k, v in s["temple"].items():
        n = now.get(k)
        if n is None:
            f.append(f"{k}: missing"); continue
        for q in ("status", "r", "a", "r_label"):
            if v[q] != n[q]:
                f.append(f"{k}: {q} {v[q]} -> {n[q]}")
        for q in ("l1", "h"):
            if num(v[q]) and num(n[q]):
                if abs(v[q] - n[q]) > TOL_MM:
                    f.append(f"{k}: {q} {v[q]} -> {n[q]}")
            elif v[q] != n[q]:
                f.append(f"{k}: {q} {v[q]} -> {n[q]}")
    return f


@test("S07", "cross", "SNAPSHOT", "2026-12-16", "depth view class, the five values, and the model's depth / curve values and label unchanged vs accepted",
      "saved at the owner's word 2026-12-16 (19-depth-curve.md 9)")
def _():
    s = _snap("accepted.json")
    if s is None or "depth" not in s:
        return ["no accepted depth snapshot (run with --accept after the owner accepts)"]
    now = snapshot_values()["depth"]; f = []
    for k, v in s["depth"].items():
        n = now.get(k)
        if n is None:
            f.append(f"{k}: missing"); continue
        for q in v:
            if v[q] != n.get(q):
                f.append(f"{k}: {q} {v[q]} -> {n.get(q)}")
    return f


@test("S10", "cross", "SNAPSHOT", "2026-12-17", "final check ledger: identity, part status, consistency results, label summary, weight diagnostic and pending unchanged vs accepted",
      "saved at the owner's word 2026-12-17 (22-final-check.md 10)")
def _():
    s = _snap("accepted.json")
    if s is None or "final" not in s:
        return ["no accepted final snapshot (run with --accept after the owner accepts)"]
    now = snapshot_values()["final"]; f = []
    for k, v in s["final"].items():
        n = now.get(k)
        if n is None:
            f.append(f"{k}: missing"); continue
        for q in v:
            if v[q] != n.get(q):
                f.append(f"{k}: {q} changed")
    return f


@test("S09", "cross", "SNAPSHOT", "2026-12-17", "small details: inspection states, every observed value, mark function, hinge cross-check, screw size label and render label unchanged vs accepted",
      "saved at the owner's word 2026-12-17 (21-small-details.md 10)")
def _():
    s = _snap("accepted.json")
    if s is None or "details" not in s:
        return ["no accepted details snapshot (run with --accept after the owner accepts)"]
    now = snapshot_values()["details"]; f = []
    for k, v in s["details"].items():
        n = now.get(k)
        if n is None:
            f.append(f"{k}: missing"); continue
        for q in v:
            if v[q] != n.get(q):
                f.append(f"{k}: {q} changed")
    return f


@test("S08", "cross", "SNAPSHOT", "2026-12-17", "look seller fields, by-eye fields, finish and its source, colour conflict, photo-colour status and render choices unchanged vs accepted",
      "saved at the owner's word 2026-12-17 (20-look.md 10)")
def _():
    s = _snap("accepted.json")
    if s is None or "look" not in s:
        return ["no accepted look snapshot (run with --accept after the owner accepts)"]
    now = snapshot_values()["look"]; f = []
    for k, v in s["look"].items():
        n = now.get(k)
        if n is None:
            f.append(f"{k}: missing"); continue
        for q in v:
            if v[q] != n.get(q):
                f.append(f"{k}: {q} {v[q]} -> {n.get(q)}")
    return f


@test("S06", "cross", "SNAPSHOT", "2026-12-16", f"nose pad type, labels, method, rear-seen flag and not-measurable fields unchanged; pad positions within {TOL_MM} mm vs accepted",
      "accepted as PROVISIONAL by the owner 2026-12-16 (nose pads v2; 18-nose-pads.md 9)")
def _():
    s = _snap("accepted.json")
    if s is None or "nose" not in s:
        return ["no accepted nose snapshot (run with --accept after the owner accepts)"]
    now = snapshot_values()["nose"]; f = []
    for k, v in s["nose"].items():
        n = now.get(k)
        if n is None:
            f.append(f"{k}: missing"); continue
        for q in ("type", "type_label", "method", "rear_seen", "nm"):
            if v[q] != n[q]:
                f.append(f"{k}: {q} {v[q]} -> {n[q]}")
        for q in ("posR", "posL"):
            if (v[q] is None) != (n[q] is None):
                f.append(f"{k}: {q} {v[q]} -> {n[q]}")
            elif v[q] is not None and max(abs(a - b) for a, b in zip(v[q], n[q])) > TOL_MM:
                f.append(f"{k}: {q} {v[q]} -> {n[q]}")
    return f


@test("S05", "cross", "SNAPSHOT", "2026-12-16", f"tip values within {TOL_MM} mm; material, labels, thickness, outline export and candidate unchanged vs accepted",
      "accepted as PROVISIONAL by the owner 2026-12-16 with pending items (16-temple-tip.md 19)")
def _():
    s = _snap("accepted.json")
    if s is None or "tip" not in s:
        return ["no accepted tip snapshot (run with --accept after the owner accepts)"]
    now = snapshot_values()["tip"]; f = []
    for k, v in s["tip"].items():
        n = now.get(k)
        if n is None:
            f.append(f"{k}: missing"); continue
        for q in ("material", "tip_label", "thick", "outline", "candidate"):
            if v[q] != n[q]:
                f.append(f"{k}: {q} {v[q]} -> {n[q]}")
        for q in ("arm", "tip_h"):
            if num(v[q]) and num(n[q]):
                if abs(v[q] - n[q]) > TOL_MM:
                    f.append(f"{k}: {q} {v[q]} -> {n[q]}")
            elif v[q] != n[q]:
                f.append(f"{k}: {q} {v[q]} -> {n[q]}")
    return f
