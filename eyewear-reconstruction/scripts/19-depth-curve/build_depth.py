"""Part 7 depth and curve, build v1 (research/19-depth-curve.md sections 6-8). No names or hand lists in code.
Inputs: results/13-front/front-29.json (the depth and curve GUESSES the model uses, copied exactly), bend_iso.json (side
view class per frame), results/19-depth-curve/exp/exp_angle.json and exp_methods.json (the experiments that decide).
Output: results/19-depth-curve/depth-29.json (schema depth-v1).
Rules (section 7, after review 1 and the experiments):
- projected front-to-temple angle, pantoscopic tilt, overall front depth, rim cross-section thickness, face form:
  NOT MEASURABLE, each with its own reason; an angle is written as a number only if exp_angle.json says usable (it does
  not today), so the build follows the experiment, never a hand choice.
- base curve: not in the output (removed after review 1).
- the model's working values are the front part's GUESSES, copied exactly with their labels (never recomputed);
  hinge z, pad setback / angles and temple pose stay only in their own parts' files (nothing derived here)."""
import json, pathlib

ROOT = pathlib.Path(__file__).resolve().parents[2]
V = lambda v, u, s: {"value": v, "unit": u, "source": s}
NM = "not measurable"
FRONT = json.loads((ROOT / "results/13-front/front-29.json").read_text(encoding="utf-8"))["records"]
BEND = {r["spec"]: r for r in json.loads((ROOT / "results/15-temple/checks/bend_iso/bend_iso.json").read_text(encoding="utf-8"))}
EXA = json.loads((ROOT / "results/19-depth-curve/exp/exp_angle.json").read_text(encoding="utf-8"))
E2 = {x["spec"]: x for x in EXA["E2"]}
usable = EXA["verdict"]["angle_usable"]

recs = []
for f in FRONT:
    view = BEND.get(f["spec"], {}).get("view", "no side record")
    if view == "true side":
        e = E2.get(f["spec"], {})
        why = ("true side view, but the front line is not defined in the side silhouette: back-edge fit "
               f"{EXA['verdict']['back_edge_fit_ok']} frames with RMS <= 2 px (rule >= 6); this frame: "
               + (f"RMS {e['back_edge_rms_px']} px" if e.get("status") == "measured" else e.get("status", "not run"))
               + " (exp_angle.json E2)")
    else:
        why = (f"{view} side view: the camera turn is not known (not measured); if it is 20-45 deg the angle changes by "
               "0.3-2.9 deg (exp_methods.json E3, maths); and the front line is not defined even on true side views (E2)")
    if usable:
        raise SystemExit("STOP: exp_angle.json says the angle is usable; section 7 must be revised before writing numbers")
    rec = {"spec": f["spec"], "shop": f["shop"], "use": "INTERNAL R&D ONLY", "schema_note": "depth-v1",
           "side_view": view,
           "projected_front_to_temple_angle": V(NM, "deg", "NOT MEASURABLE (" + why + ")"),
           "pantoscopic_tilt": V(NM, "deg", "NOT MEASURABLE (an as-worn angle; these are unworn product photos)"),
           "overall_front_depth": V(NM, "mm", "NOT MEASURABLE (the arm's photo scale does not hold at the front's "
                                    "foremost point, possibly about 70 mm farther from the camera; the side silhouette also holds "
                                    "the far rim, lens edges and pad arms: exp_angle.jpg)"),
           "rim_cross_section_thickness": V(NM, "mm", "NOT MEASURABLE (no view shows it; no material prior applied as a frame value)"),
           "face_form_angle": V(NM, "deg", "NOT MEASURABLE (no top view; inside view: wrap 3-12 deg gives the same picture "
                                "for unknown camera heights 35-8 deg, exp_methods.json E5; front view: wrap under about 9 deg "
                                "is below the seller's 1 % rounding, E7)"),
           "model_uses": {"front_depth": f["depth"], "front_curve_and_tilt": f["front_curve_and_tilt"],
                          "note": "copied exactly from results/13-front/front-29.json (GUESS labels kept); part 7 adds no number"},
           "not_derived_here": "hinge z, pad_setback_z, pad_angles, temple pose: only in their own parts' files"}
    recs.append(rec)

out = ROOT / "results/19-depth-curve/depth-29.json"
out.write_text(json.dumps({"schema": "depth-v1", "count": len(recs), "rules": "research/19-depth-curve.md 6-8; build_depth.py docstring",
                           "experiments": {"angle": "results/19-depth-curve/exp/exp_angle.json (angle_usable "
                                           f"{usable}, back-edge fit {EXA['verdict']['back_edge_fit_ok']})",
                                           "methods": "results/19-depth-curve/exp/exp_methods.json (E3, E5, E7)"},
                           "pending": "a top view or calibrated views with a known scale in the front's plane, then validation on held-out physical measurements",
                           "records": recs}, indent=1), encoding="utf-8")
print(len(recs), "records;", sum(r["side_view"] == "true side" for r in recs), "true side;",
      "model_uses front depth", sorted({str(r["model_uses"]["front_depth"]["value"]) for r in recs}))
