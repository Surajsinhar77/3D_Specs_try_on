"""Print the main numbers of one or more runs' summary.json, one block per run.
Usage: C:\\Python313\\python.exe show_summary.py PRODUCT RUN [RUN ...]"""
import json
import os
import sys

import mtools as mt


def main():
    product, runs = sys.argv[1], sys.argv[2:]
    for run in runs:
        path = os.path.join(mt.PROJECT, "results", "rig", "measure", product, run, "summary.json")
        if not os.path.exists(path):
            print(f"== {product}/{run}: no summary.json")
            continue
        with open(path, encoding="utf-8") as f:
            s = json.load(f)
        print(f"== {product}/{run}  video={s.get('video')} cpu={s.get('cpu')} network={(s.get('network') or {}).get('name')} "
              f"other-agent-chrome={s.get('other_agent_chrome_running')} machine-cpu%={s.get('machine_cpu_percent')}")
        print("  mapping:", s.get("mapping"), {k: s.get("mapping_info", {}).get(k) for k in ("inliers", "ecc", "mirrored")})
        st = s.get("startup") or {}
        print("  startup:", {k: st.get(k) for k in ("click_to_camera_shown_s", "click_to_glasses_s", "uncertainty_s", "load_event_ms", "page_open_to_click_s")})
        for g in st.get("camera_requests", []):
            print("    camera request:", g)
        b = s.get("bytes") or {}
        print("  bytes:", {k: b.get(k) for k in ("until_click", "until_glasses", "whole_run", "failed_requests")})
        for q in (b.get("largest") or [])[:5]:
            print("    largest:", q)
        print("  rates:", s.get("rates"))
        print("  rate from intervals:", s.get("rates_interval"))
        print("  picture delay (frames):", s.get("picture_delay_frames"))
        print("  reference capture->display ms:", s.get("reference_capture_to_expected_display_ms"), " camera wrapped:", s.get("fake_camera_wrapped"))
        print("  glasses lag:", s.get("glasses_lag_frames"), "frames =", s.get("glasses_lag_ms"), "ms; fit rms px", s.get("fit_rms_px"),
              "; off share", s.get("off_share_of_frames_with_two_lenses"))
        print("  lens points vs eyes (eye distances):", s.get("lens_points_vs_eyes_in_eye_distances"))
        for seg, v in (s.get("per_segment") or {}).items():
            print(f"   {seg:8s} n={v['frames']:4d} track rms {v['tracking_error_px']['rms']:6.2f}px p95 {v['tracking_error_px']['p95']:6.2f}px "
                  f"({v['tracking_error_pct_of_S']['rms']:5.2f}% / p95 {v['tracking_error_pct_of_S']['p95']:5.2f}% of S); "
                  f"lens-eye {v['lens_to_eye_centre_px']['mean']:6.2f}px ({v['lens_to_eye_centre_pct_of_S']:5.2f}%); "
                  f"mid offset {v['lens_mid_minus_eye_mid_px']}; lag {v['lag_frames_this_segment']}")
        for seg, v in (s.get("missing_per_segment") or {}).items():
            if v:
                print(f"   missing {seg:8s} n={v['frames']:4d} missing {v['glasses_missing']:.3f} two-lenses {v['two_lenses_found']:.3f}")
        for key, d in (s.get("missing_per_angle") or {}).items():
            print(f"   angle {key}:", {b: (v and (v['frames'], v['glasses_missing'], v['two_lenses_found'])) for b, v in d.items()})
        if s.get("note"):
            print("  NOTE:", s["note"])


if __name__ == "__main__":
    main()
