"""Part 11 (GLB) dependency check before the build (2026-12-17). Reads only. For the first frame (given as argument,
default Bristol) prints: the front's checks (groove inset values), lens centres, outline ranges; the lens part's uv
outline ranges and note (uv convention); the lens part's lens_glass thickness; the hinge pivots; the temple centre line
(first / last points, length of the polyline vs seller L); the tip single-arm height; the look render; the depth model.
Writes results/23-glb/dep_check.json."""
import json, math, pathlib, sys

ROOT = pathlib.Path(__file__).resolve().parents[2]
name = sys.argv[1] if len(sys.argv) > 1 else "Bristol"
R = {r["identity"]["name"]: r for r in json.loads((ROOT / "results/22-final-check/final-29.json").read_text(encoding="utf-8"))["records"]}
p = R[name]["parts"]; f, l, h, t, tip = p["front"], p["lens"], p["hinge"], p["temple"], p["tip"]
out = {"date": "2026-12-17", "frame": name, "identity": R[name]["identity"]}
out["front_checks"] = f["checks"]
out["front_size"] = {"width": f["front_width"], "height": f["front_height"], "depth": f["depth"], "anchor": f["anchor"]}
ol = f["outer_outline_mm"]["value"]
out["outline_range"] = {"x": [min(q[0] for q in ol), max(q[0] for q in ol)], "y": [min(q[1] for q in ol), max(q[1] for q in ol)], "points": len(ol)}
out["lens_centres_mm"] = f["lens_centres_mm"]
out["lens_A_B"] = [l["lens_width"]["value"], l["lens_height"]["value"]]
for k in ("right_lens_outline_uv", "left_lens_outline_uv"):
    uv = l["lens_shape"][k]["value"]
    out[k] = {"points": len(uv), "u": [min(q[0] for q in uv), max(q[0] for q in uv)], "v": [min(q[1] for q in uv), max(q[1] for q in uv)],
              "first": uv[0], "source": l["lens_shape"][k]["source"]}
out["lens_shape_note"] = l["lens_shape"].get("note")
out["lens_glass"] = l["lens_glass"]
out["hinge"] = {s: {k: h[s][k] for k in ("pivot_x", "pivot_y", "pivot_z")} for s in ("right", "left")}
for s in ("right", "left"):
    cl = t[s]["centre_line"]["value"]
    L = sum(math.dist(a, b) for a, b in zip(cl, cl[1:]))
    out[f"temple_{s}"] = {"points": len(cl), "first": cl[0], "last": cl[-1], "polyline_length_mm": round(L, 2),
                          "seller_L": t["temple_length_L"]["value"], "root": t[s]["root"], "source": t[s]["centre_line"]["source"]}
out["single_arm_height"] = tip["single_arm_height"]
out["tip_thickness"] = tip["right"]["side_to_side_thickness"]
out["look_render"] = p["look"]["render"]
out["depth_model"] = p["depth"]["model_uses"]
(ROOT / "results/23-glb/dep_check.json").write_text(json.dumps(out, indent=1, ensure_ascii=False), encoding="utf-8")
print(json.dumps(out, indent=1, ensure_ascii=True)[:9000])
