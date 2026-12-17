"""Study 17, S4: equivalence of s4_side_values.py (mirror eq29) with the real temple and tip results.

Compares, per frame: measured set membership, temple height (results/15-temple/temple-29.json, right
temple_height of 'measured' records) and strip share / single-arm height
(results/16-temple-tip/corrected_height.json). Writes results/17-study/s4-side-equivalence.json.
"""
import json
import pathlib

ER = pathlib.Path(__file__).resolve().parents[2]
mine = json.loads((ER / "work/17-study/mirror/eq29/results/17-study/side_values.json").read_text(encoding="utf-8"))
T = json.loads((ER / "results/15-temple/temple-29.json").read_text(encoding="utf-8"))["records"]
C = json.loads((ER / "results/16-temple-tip/corrected_height.json").read_text(encoding="utf-8"))["measured"]
by_spec = {v["spec"]: v for v in mine.values()}
rows, bad = [], 0
for t in T:
    m = by_spec[t["spec"]]
    real_meas = t["checks"]["status"] == "measured"
    row = {"spec": t["spec"], "measured_real": real_meas, "measured_study": m["status"] == "measured"}
    if real_meas:
        row["height_real"] = t["right"]["temple_height"]["value"]; row["height_study"] = m.get("band_height_mm")
        c = C.get(t["spec"], {})
        row["share_real"] = c.get("strip_share"); row["share_study"] = m.get("strip_share")
        row["single_real"] = c.get("value"); row["single_study"] = m.get("single_arm_mm")
    ok = row["measured_real"] == row["measured_study"] and all(
        row.get(a + "_real") == row.get(a + "_study") for a in ("height", "share", "single"))
    row["equal"] = ok; bad += not ok; rows.append(row)
res = {"n": len(rows), "different": bad, "rows": rows}
(ER / "results/17-study/s4-side-equivalence.json").write_text(json.dumps(res, indent=1), encoding="utf-8")
print("frames", len(rows), "measured", sum(r["measured_real"] for r in rows), "different", bad)
for r in rows:
    if not r["equal"]:
        print("  DIFF", r)
