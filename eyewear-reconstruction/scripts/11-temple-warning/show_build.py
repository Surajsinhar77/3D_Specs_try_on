"""Item 11: print the perspective-temple summary of build JSON files (reads only).
Usage: python show_build.py OUT_DIR [VARIANT]
Prints per frame: listed temple (from shopio, DEVELOPMENT frames only, for looking), near/far temple,
yaw, pitch, D, fit cost, U95, item 10's orthographic value.
"""
import glob
import json
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import build11  # noqa: E402

out, var = sys.argv[1], (sys.argv[2] if len(sys.argv) > 2 else "*")
for p in sorted(glob.glob(os.path.join(out, f"*_{var}_build.json"))):
    b = json.load(open(p, encoding="utf-8"))
    fid = b["id"]
    if os.path.isdir(os.path.join(build11.FRESH, "eyebuydirect", fid)):
        lt = "(fresh: not shown)"
    else:
        lt = build11.shopio.listed(fid).get("temple")
    q = b["side"].get("persp", {})
    f = lambda v: "-" if v is None else (f"{v:.2f}" if isinstance(v, float) else str(v))
    print(f"{fid:34s} {b['variant']} listed {lt} near {f(q.get('temple_near_iso_mm'))} far {f(q.get('temple_far_iso_mm'))} "
          f"yaw {f(q.get('yaw_deg'))} pitch {f(q.get('pitch_deg'))} D {f(q.get('D_mm'))} cost {f(q.get('fit_cost_px'))} "
          f"U95 {f(q.get('temple_U95_mm'))} ortho {f(q.get('ortho_temple_iso_mm_item10'))} model {f(b.get('temple_iso_model_mm'))} "
          f"status {b['side'].get('temple_status')} far: {q.get('far_trace')}")
