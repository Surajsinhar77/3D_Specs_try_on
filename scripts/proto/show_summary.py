"""Print the main numbers of analysed runs (r17).
Usage: C:\\Python313\\python.exe -I scripts\\proto\\show_summary.py RUN [RUN ...]
Reads results/proto/gesture-tryon/RUN/summary.json (made by analyze_gesture_run.py)."""
import json
import os
import sys

here = os.path.dirname(os.path.abspath(__file__))
for run in sys.argv[1:]:
    with open(os.path.join(here, "..", "..", "results", "proto", "gesture-tryon", run, "summary.json"), encoding="utf-8") as f:
        s = json.load(f)
    sp = s["speed"]
    print(f"== {run} ({s['video']}, cpu {s['cpu']}x, {s['delegate']}, {s['validity']}, screenshots {s['screenshots']})")
    print(f"  pictures/s {sp['pictures_per_s']} (lowest full second {sp['pictures_per_s_min_full_second']}); whole ms median {sp['total_ms_median']} p90 {sp['total_ms_p90']} max {sp['total_ms_max']};"
          f" face {sp['face_ms_median']} hand {sp['hand_ms_median']} draw {sp['draw_ms_median']}; camera frames worked {sp['camera_frames_worked_share']};"
          f" capture to drawn median {sp['capture_to_drawn_ms_median']} p90 {sp['capture_to_drawn_ms_p90']}")
    if "machine" in s:   # r18 (version 3) runs
        ld = s.get("load") or {}
        print(f"  hand tracker ran on {sp.get('hand_tracker_ran_share')} of pictures; hand in its thread median {sp.get('hand_worker_ms_median')} ms;"
              f" machine busy before {s['machine']['busy_before_pct']}%, during median {s['machine']['busy_median_pct']}% max {s['machine']['busy_max_pct']}%;"
              f" first glasses at {ld.get('firstGlassesAt')} ms, bytes before them {ld.get('bytesToFirstGlasses')}, all {ld.get('bytesAll')}, hand ready at {ld.get('handReadyAt')} ms;"
              f" loop errors {s.get('loop_errors')}")
    print(f"  grabs ok {s['grabs_ok']}, put back ok {s['put_back_ok']}, false grabs {s['false_grabs']}; picture delay {s['picture_delay_frames']}")
    if s.get("sync"):
        y = s["sync"]
        lf = y["lag_fit"]
        print(f"  held pictures {y['held_pictures']}; grab point to true pinch px {y['grab_point_to_true_pinch_px']} (share of eye distance {y['as_share_of_eye_distance']});"
              f" detected pinch to true {y['detected_pinch_to_true_pinch_px']}; lag k {lf['k'] if lf else None} rms {lf['rms_px'] if lf else None} offset {lf['offset_px'] if lf else None}")
    for e in s["events"]:
        keys = ("event", "grab_ok", "grab_delay_frames", "held_share", "put_back_ok", "release_delay_frames", "on_face_frame", "went_free", "grabs", "grips", "armed", "hand_found_share", "states_seen")
        print("  ", {k: e[k] for k in keys if k in e})
    print("  verdicts:", s["verdicts"])
