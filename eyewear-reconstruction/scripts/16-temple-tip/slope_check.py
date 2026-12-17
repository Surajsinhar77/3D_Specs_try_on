"""Review check (2026-12-15): the temple height uses the band's UP-DOWN size (vertical run) on the straight part
(columns 35-60%). If that part is tilted by angle t in the photo, the vertical run overstates the thickness across
the band by 1/cos(t). Measure t per measured spec from the side-axis line of bend_iso (slope of the straight part)."""
import json, math, pathlib

ROOT = pathlib.Path(__file__).resolve().parents[2]
I = json.loads((ROOT / "results/15-temple/checks/bend_iso/bend_iso.json").read_text(encoding="utf-8"))
T = json.loads((ROOT / "results/15-temple/temple-29.json").read_text(encoding="utf-8"))
for b in I:
    if b["product_id"] not in T["measured_set"]:
        continue
    t = b["temples"]["single"]
    print(b["product_id"], "straight-part tilt (deg):", t.get("side_axis_tilt_deg", "not stored"))
