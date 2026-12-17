"""Part 11 (GLB) data check, step 2 (2026-12-17): full label counts of the front outline (photo-cut sides), and the value
and label of the temple fields cross_section_width, spread_outward, side_tilt, pose, tip_angle, temple_height and of the
tip fields end_shape_3d, inward_curve, side_to_side_thickness, tip_height (right side; left is checked equal). Reads only.
Writes results/23-glb/data_check_fields.json."""
import collections, json, pathlib

ROOT = pathlib.Path(__file__).resolve().parents[2]
R = json.loads((ROOT / "results/22-final-check/final-29.json").read_text(encoding="utf-8"))["records"]
res = {"date": "2026-12-17"}
res["outline_labels"] = dict(collections.Counter(r["parts"]["front"]["outer_outline_mm"]["source"] for r in R))
res["outline_cut_frames"] = [r["identity"]["name"] for r in R if "cut sides" in r["parts"]["front"]["outer_outline_mm"]["source"]]
res["outline_points"] = dict(collections.Counter(len(r["parts"]["front"]["outer_outline_mm"]["value"]) for r in R))


def summ(part, side, keys):
    out = {}
    for k in keys:
        vals = collections.Counter()
        for r in R:
            v = r["parts"][part][side].get(k)
            if isinstance(v, dict) and "value" in v:
                val = v["value"] if not isinstance(v["value"], (list, dict)) else f"{type(v['value']).__name__}"
                vals[(str(val)[:30], str(v.get("unit")), str(v.get("source"))[:70])] += 1
            else:
                vals[("no value/source field", "", str(v)[:60])] += 1
        out[k] = [{"value": a, "unit": b, "label": c, "frames": n} for (a, b, c), n in vals.most_common(6)]
    return out


res["temple_right"] = summ("temple", "right", ["temple_height", "cross_section_width", "spread_outward", "side_tilt", "pose", "tip_angle"])
res["tip_right"] = summ("tip", "right", ["tip_height", "side_to_side_thickness", "end_shape_3d", "inward_curve"])
res["left_equals_right_labels"] = all(
    str(r["parts"]["temple"]["left"].get(k, {}).get("source")) == str(r["parts"]["temple"]["right"].get(k, {}).get("source"))
    for r in R for k in ("temple_height", "cross_section_width", "spread_outward", "side_tilt", "pose"))
(ROOT / "results/23-glb/data_check_fields.json").write_text(json.dumps(res, indent=1, ensure_ascii=False), encoding="utf-8")
print(json.dumps(res, indent=1, ensure_ascii=True))
