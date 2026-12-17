"""Audit (2026-12-15): recompute every number quoted in research/14-hinge.md sections 9-10 from hinge-29.json."""
import json, pathlib

ROOT = pathlib.Path(__file__).resolve().parents[2]
d = json.loads((ROOT / "results/14-hinge/hinge-29.json").read_text(encoding="utf-8"))
R = d["records"]
print("schema", d["schema"], "count", d["count"], "inset", d["inset_mm"], "y_off", d["y_guess_offset_mm"])
print("spring", sorted(r["spec"] for r in R if r["hinge_type"]["value"] == "spring"))
print("marks", sorted(r["spec"] for r in R if r["mounting_style"]["value"].startswith("rivet")))
c1 = [(abs(r["checks"]["C1_left_right_x_mm"]["value"]), r["spec"]) for r in R if "C1_left_right_x_mm" in r["checks"]]
print("C1 max", max(c1), "warnings", sum(r["checks"]["C1_left_right_x_mm"]["warning"] for r in R if "C1_left_right_x_mm" in r["checks"]))
print("C2", [(r["spec"][-8:], r["checks"]["C2_pivot_inside_outline"]["inset_per_side_mm"]) for r in R if "C2_pivot_inside_outline" in r["checks"]])
c7 = sorted((min(r["checks"]["C7_distance_outside_lens_outline_mm"]["value"]), r["spec"]) for r in R)
print("C7 min 3", c7[:3], "max", c7[-1], "fails", sum(r["checks"]["C7_distance_outside_lens_outline_mm"]["fail"] for r in R))
c6 = [(r["spec"][-8:], r["checks"]["C6_x_beyond_lens_box_edge_mm"]["value"]) for r in R if r["checks"]["C6_x_beyond_lens_box_edge_mm"]["warning"]]
print("C6 box warnings", c6)
c4 = [(r["spec"][-8:], r["checks"]["C4_mark_height_vs_y_guess_mm"].get("difference")) for r in R if "C4_mark_height_vs_y_guess_mm" in r["checks"]]
print("C4", c4)
y_src = {r[s]["pivot_y"]["source"].split(" ")[0] for r in R for s in ("right", "left")}
print("y source first words", y_src)
ys = [(r["spec"][-8:], r["right"]["pivot_y"]["value"], r["left"]["pivot_y"]["value"]) for r in R]
print("y min/max", min(min(a, b) for _, a, b in ys), max(max(a, b) for _, a, b in ys))
print("temple lengths", sorted({r["temple_length"]["value"] for r in R}))
