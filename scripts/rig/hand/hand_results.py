"""r15: prints the main numbers of hand runs, one block per run, from their summary.json.

    C:\\Python313\\python.exe -I scripts\\rig\\hand\\hand_results.py PRODUCT/RUN [PRODUCT/RUN ...]
    C:\\Python313\\python.exe -I scripts\\rig\\hand\\hand_results.py --all
"""
import json
import os
import sys

PROJECT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))))
BASE = os.path.join(PROJECT, "results", "rig", "hand")


def show(pr):
    p = os.path.join(BASE, pr, "summary.json")
    if not os.path.exists(p):
        print(f"{pr}: no summary.json")
        return
    with open(p, encoding="utf-8") as f:
        s = json.load(f)
    print(f"== {pr} video {s.get('video')} valid {s.get('valid_run')} cpu median {s.get('machine_cpu_percent_median')} "
          f"click-to-glasses {s.get('click_to_glasses_s')} s; screens {s.get('screens')}")
    if s.get("verdict"):
        print("   ", s["verdict"])
        return
    print(f"   fit {s.get('fit')}")
    print(f"   verdicts a {s.get('verdict_a')} | b {s.get('verdict_b')} | c {s.get('verdict_c')}; judged {s.get('judged_events')} of {len(s.get('events', []))}")
    for e in s.get("events", []):
        print(f"   event {e['event']} t={e['pass_start_t_s']:.1f}s judged {e['judged']} (placed before {e['placed_before_share']}, "
              f"{e['screens_before']} screens, complete {e.get('complete')}) | a {e['a']} back {e.get('back_frames')} frames "
              f"(screen {e.get('back_screen_ms')} ms, from camera {e.get('back_from_camera_ms')} ms; first screen after leave +{e.get('first_screen_after_leave_frame')}) "
              f"| b {e['b']} on-hand share {e.get('on_hand_share')} drawn mean {e.get('full_cover_drawn_mean_S2')} off-hand mean {e.get('full_cover_drawn_off_hand_mean_S2')} "
              f"states {e.get('full_cover_states')} | c {e['c']} wrong {e['wrong_place_screens']} of {e['window_screens']} {e.get('wrong_place_frames')} "
              f"| missing in window {e.get('glasses_missing_screens_in_window')} | {e.get('what_happened')}")


def main():
    args = sys.argv[1:]
    if args == ["--all"]:
        args = [f"{p}/{r}" for p in sorted(os.listdir(BASE)) for r in sorted(os.listdir(os.path.join(BASE, p)))]
    for a in args:
        show(a)


if __name__ == "__main__":
    main()
