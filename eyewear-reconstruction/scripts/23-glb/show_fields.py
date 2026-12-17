"""Print the distinct values of the ledger fields the GLB builder reads as words (pad type, hinge hardware words, arm
outer decoration) and the look part's metal presets, so the builder's word rules match the data's own words. Reads only."""
import collections, json, pathlib

ROOT = pathlib.Path(__file__).resolve().parents[2]
R = json.loads((ROOT / "results/22-final-check/final-29.json").read_text(encoding="utf-8"))["records"]
for name, get in [("nose pad_type", lambda p: p["nose"]["pad_type"]["value"]),
                  ("details hinge_hardware_seen", lambda p: p["details"]["hinge_hardware_seen"]["value"]),
                  ("details arm_outer_decoration", lambda p: p["details"]["arm_outer_decoration"]["value"]),
                  # added 2026-12-17 (closed-arm comparison: the inner-arm brand print and its marks)
                  ("details brand_logo", lambda p: p["details"]["brand_logo"]["value"]),
                  ("details compliance_marking", lambda p: json.dumps(p["details"]["compliance_marking"]["value"]))]:
    print("==", name)
    for v, n in collections.Counter(get(r["parts"]) for r in R).most_common():
        print(f"  {n:2d}  {v}")
P = json.loads((ROOT / "results/20-look/render-presets.json").read_text(encoding="utf-8"))
print("== look metal presets:", json.dumps(P["metal_by_colour_word"]))
