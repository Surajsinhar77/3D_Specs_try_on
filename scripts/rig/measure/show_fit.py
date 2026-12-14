"""Print a run's lag fit, near/far lens errors by turn angle, and per-segment tracking error.
Usage (no -I): C:\\Python313\\python.exe show_fit.py PRODUCT RUN [RUN ...]"""
import json
import os
import sys

import mtools as mt

for run in sys.argv[2:]:
    p = os.path.join(mt.PROJECT, "results", "rig", "measure", sys.argv[1], run, "summary.json")
    with open(p, encoding="utf-8") as f:
        s = json.load(f)
    print(f"== {sys.argv[1]}/{run}: lag {s.get('glasses_lag_frames')} frames, fit rms {s.get('fit_rms_px')} px, off {s.get('off_share_of_frames_with_two_lenses')}")
    print("   lens points (eye distances):", s.get("lens_points_vs_eyes_in_eye_distances"))
    for b, v in (s.get("near_far_by_yaw") or {}).items():
        print(f"   |yaw| {b:6s} near {v['near_rms_px']} px (n={v['near_n']})  far {v['far_rms_px']} px (n={v['far_n']})")
    for k, v in (s.get("per_segment") or {}).items():
        print(f"   {k:8s} n={v['frames']:4d} track {v['tracking_error_px']} {v['tracking_error_pct_of_S']}% lens-eye {v['lens_to_eye_centre_px']} lag {v['lag_frames_this_segment']}")
