"""Rejection test input: copy hinge-29.json with 2 deliberate errors -> work/hinge-bad-candidate.json
1) Aura right pivot moved onto its lens centre (must fail H08); 2) a Zenni x label without 'ASSUMED' (must fail H10)."""
import json, pathlib

ROOT = pathlib.Path(__file__).resolve().parents[2]
d = json.loads((ROOT / "results/14-hinge/hinge-29.json").read_text(encoding="utf-8"))
F = {f["spec"]: f for f in json.loads((ROOT / "results/13-front/front-29.json").read_text(encoding="utf-8"))["records"]}
for r in d["records"]:
    if r["spec"] == "Aura":
        cx, cy = F["Aura"]["lens_centres_mm"]["right"]
        r["right"]["pivot_x"]["value"], r["right"]["pivot_y"]["value"] = cx, cy
    if r["spec"] == "Black Round Glasses #4444921":
        r["left"]["pivot_x"]["source"] = "SELLER"
out = ROOT.parents[0] / "work" / "hinge-bad-candidate.json"
out.write_text(json.dumps(d), encoding="utf-8")
print(out)
