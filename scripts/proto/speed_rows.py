"""One line of speed numbers per run (r18). Usage:
    C:\\Python313\\python.exe -I scripts\\proto\\speed_rows.py RUN [RUN ...]
Reads results/proto/gesture-tryon/RUN/summary.json."""
import json
import os
import sys

here = os.path.dirname(os.path.abspath(__file__))
for run in sys.argv[1:]:
    p = os.path.join(here, "..", "..", "results", "proto", "gesture-tryon", run, "summary.json")
    if not os.path.exists(p):
        print(f"{run}: no summary")
        continue
    with open(p, encoding="utf-8") as f:
        s = json.load(f)
    sp, m = s["speed"], s.get("machine") or {}
    sync = (s.get("sync") or {}).get("grab_point_to_true_pinch_px") or {}
    print(f"{run}: {sp['pictures_per_s']}/s (lowest second {sp['pictures_per_s_min_full_second']}), whole {sp['total_ms_median']} ms"
          f" (p90 {sp['total_ms_p90']}), face {sp['face_ms_median']}, hand wait {sp['hand_ms_median']}, hand thread {sp.get('hand_worker_ms_median')},"
          f" hand ran {sp.get('hand_tracker_ran_share')}, camera frames worked {sp['camera_frames_worked_share']}, capture to drawn {sp['capture_to_drawn_ms_median']};"
          f" busy before {m.get('busy_before_pct')}% during {m.get('busy_median_pct')}%; grabs {s['grabs_ok']}/5 back {s['put_back_ok']}/5"
          f" false {s['false_grabs']}; sync {sync.get('median')}/{sync.get('p90')} px; {s['validity']}")
