"""Markdown tables from runs' summary.json, for docs/research/r6-measurements.md.
Every number in the tables comes from here. Usage (no -I):
    C:\\Python313\\python.exe make_tables.py PRODUCT RUN [RUN ...] > out.md
Writes: a run table (conditions, load, start-up, bytes, rates, delay, lag), a placement
table per segment (tracking error, lens-to-eye), and a missing table per segment and angle."""
import json
import os
import sys

import mtools as mt

SEGS = ["still", "turn", "nod", "tilt", "nearfar", "shake", "still2"]


def load(product, run):
    p = os.path.join(mt.PROJECT, "results", "rig", "measure", product, run, os.environ.get("R6_SUMMARY", "summary.json"))
    if not os.path.exists(p):
        return None
    with open(p, encoding="utf-8") as f:
        return json.load(f)


def label(s):
    o = s.get("other_agent_chrome_running") or [None, None]
    return "PROVISIONAL" if any(o) else "MEASURED"


def f(x, nd=2):
    return "-" if x is None else (f"{x:.{nd}f}" if isinstance(x, float) else str(x))


def main():
    product, runs = sys.argv[1], sys.argv[2:]
    S = [(r, load(product, r)) for r in runs]
    S = [(r, s) for r, s in S if s]
    print("| Run | Label (machine CPU median %) | Video | CPU | Network | Page open to load event s | Page open to click s | Click to camera s | Click to glasses s (gap before) | Bytes to glasses (MB) | Bytes before click (MB) | Shown frames/s (median interval) | Plain count/s | Picture delay frames (ms) | Glasses lag frames (ms) |")
    print("|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|")
    for r, s in S:
        st = s.get("startup") or {}
        b = s.get("bytes") or {}
        ug = (b.get("until_glasses") or {}).get("bytes")
        uc = (b.get("until_click") or {}).get("bytes")
        ri = s.get("rates_interval") or {}
        rt = s.get("rates") or {}
        pdl = s.get("picture_delay_frames") or {}
        net = (s.get("network") or {}).get("name") or "-"
        if s.get("affinity"):
            net += f" / CPUs {s['affinity']}"
        still = "still" in s["video"]
        lag = "n/a (head still)" if still else f"{f(s.get('glasses_lag_frames'))} ({f(s.get('glasses_lag_ms'), 0)})"
        load_s = st.get("load_event_ms") / 1000 if st.get("load_event_ms") is not None else None
        print(f"| {r} | {label(s)} ({f((s.get('machine_cpu_percent') or {}).get('median'), 0)}) | {s['video'].replace('head-', '')} | {s.get('cpu')}x | {net} | "
              f"{f(load_s)} | {f(st.get('page_open_to_click_s'))} | {f(st.get('click_to_camera_shown_s'))} | "
              f"{f(st.get('click_to_glasses_s'))} ({f(st.get('uncertainty_s'), 3)}) | {f(ug / 1e6 if ug else None)} | {f(uc / 1e6 if uc else None)} | "
              f"{f(ri.get('rate_from_median'), 1)} | {f(rt.get('product_picture_changes_per_s'), 1)} | "
              f"{f(pdl.get('mean'))} ({f(pdl.get('mean_ms'), 0)}) | {lag} |")
    if all("still" in s["video"] for _, s in S):
        return
    print()
    print("Tracking error = what the head-fixed fit cannot explain, RMS / 95th percentile, in source px (640x480 camera picture) and % of S; lens-eye = mean distance lens centre to eye centre (px, % of S).")
    print()
    print("| Run | " + " | ".join(SEGS) + " |")
    print("|---|" + "---|" * len(SEGS))
    for r, s in S:
        ps = s.get("per_segment") or {}
        cells = []
        for g in SEGS:
            v = ps.get(g)
            if not v:
                cells.append("-")
                continue
            cells.append(f"{v['tracking_error_px']['rms']:.1f}/{v['tracking_error_px']['p95']:.1f} px "
                         f"({v['tracking_error_pct_of_S']['rms']:.1f}/{v['tracking_error_pct_of_S']['p95']:.1f}%); "
                         f"lens-eye {v['lens_to_eye_centre_px']['mean']:.1f} px ({v['lens_to_eye_centre_pct_of_S']:.0f}%); n={v['frames']}")
        print(f"| {r} | " + " | ".join(cells) + " |")
    print()
    print("Glasses not shown (no lens opening found) / both lenses found, share of screens where the product's picture was read, after the first glasses:")
    print()
    print("| Run | " + " | ".join(SEGS) + " | off (fit > 15% S) |")
    print("|---|" + "---|" * (len(SEGS) + 1))
    for r, s in S:
        ms = s.get("missing_per_segment") or {}
        cells = []
        for g in SEGS:
            v = ms.get(g)
            cells.append("-" if not v else f"{v['glasses_missing'] * 100:.0f}% / {v['two_lenses_found'] * 100:.0f}% (n={v['frames']})")
        print(f"| {r} | " + " | ".join(cells) + f" | {f((s.get('off_share_of_frames_with_two_lenses') or 0) * 100, 1)}% |")
    print()
    print("Not shown, by head angle (|yaw|, |pitch|, |roll| in degrees; frames from all segments):")
    print()
    print("| Run | yaw 0-10 | yaw 10-25 | yaw 25-35 | yaw 35-46 | pitch 10-20 | pitch 20-26 | roll 10-21 |")
    print("|---|---|---|---|---|---|---|---|")
    for r, s in S:
        a = s.get("missing_per_angle") or {}
        def c(k, b):
            v = (a.get(k) or {}).get(b)
            return "-" if not v else f"{v['glasses_missing'] * 100:.0f}% (n={v['frames']})"
        print(f"| {r} | {c('yaw', '0-10')} | {c('yaw', '10-25')} | {c('yaw', '25-35')} | {c('yaw', '35-46')} | {c('pitch', '10-20')} | {c('pitch', '20-26')} | {c('roll', '10-21')} |")


if __name__ == "__main__":
    main()
