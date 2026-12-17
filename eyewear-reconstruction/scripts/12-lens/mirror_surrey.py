"""Owner's decision 2026-12-14: replace Surrey's bad lens with its clean lens mirrored.
Bad lens = the one on the IMAGE RIGHT (wearer's left) = left_lens_contour_uv in remove_arm.json.
Clean lens = right_lens_contour_uv. Mirror: u -> 1 - u, point order reversed. Old contour kept."""
import json
from pathlib import Path
p = Path(__file__).resolve().parents[2] / "results/12-lens/remove_arm.json"
rows = json.loads(p.read_text(encoding="utf-8"))
r = next(x for x in rows if x["product"] == "Surrey")
if "raw_left_lens_contour_uv" not in r:
    r["raw_left_lens_contour_uv"] = r["left_lens_contour_uv"]
r["left_lens_contour_uv"] = [[round(1 - u, 4), v] for u, v in reversed(r["right_lens_contour_uv"])]
r["known_problem"] = ("left lens (image right): arm reached the bottom rim, outer edge was cut straight (SEEN). "
                      "Replaced by the clean right lens mirrored (owner's decision 2026-12-14); the old outline "
                      "is kept in raw_left_lens_contour_uv. Symmetry-based estimate.")
p.write_text(json.dumps(rows, indent=1), encoding="utf-8")
print(len(r["left_lens_contour_uv"]), len(r["right_lens_contour_uv"]))
