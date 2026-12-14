"""One row per product run, the main numbers side by side (from summary.json and frames.csv).
Usage (no -I): C:\\Python313\\python.exe product_table.py PRODUCT:RUN [PRODUCT:RUN ...]"""
import csv
import json
import os
import sys

import mtools as mt


def f(x, nd=2):
    return "-" if x is None else (f"{x:.{nd}f}" if isinstance(x, float) else str(x))


def lost_seconds(d):
    p = os.path.join(d, "frames.csv")
    if not os.path.exists(p):
        return None
    with open(p, encoding="utf-8") as fh:
        rows = [r for r in csv.DictReader(fh) if r["n_prod"] != "" and float(r["t"]) >= 0]
    rows.sort(key=lambda r: float(r["ts"]))
    first = next((i for i, r in enumerate(rows) if r["present"] == "1" and r["lenses"] == "2"), None)
    if first is None:
        return None
    lost = 0.0
    for a, b in zip(rows[first:], rows[first + 1:]):
        if a["present"] != "1":
            lost += float(b["t"]) - float(a["t"])
    return lost


def main():
    print("| Product (run) | Label | Click to camera s | Click to glasses s (head moving) | MB to glasses (before click) | Shown frames/s | Picture delay frames (ms) | Plain video capture-to-display ms | Glasses lag frames, smooth motions | Tracking error RMS turn / nod px (% of S) | Lens-eye still px (% of S) | Shake: glasses missing | Glasses missing s after first glasses |")
    print("|---|---|---|---|---|---|---|---|---|---|---|---|---|")
    for arg in sys.argv[1:]:
        product, run = arg.split(":")
        d = os.path.join(mt.PROJECT, "results", "rig", "measure", product, run)
        p = os.path.join(d, os.environ.get("R6_SUMMARY", "summary.json"))
        if not os.path.exists(p):
            print(f"| {product} ({run}) | no summary |")
            continue
        with open(p, encoding="utf-8") as fh:
            s = json.load(fh)
        lab = "PROVISIONAL" if any(s.get("other_agent_chrome_running") or []) else "MEASURED"
        st = s.get("startup") or {}
        b = s.get("bytes") or {}
        ug = (b.get("until_glasses") or {}).get("bytes")
        uc = (b.get("until_click") or {}).get("bytes")
        ri = s.get("rates_interval") or {}
        pdl = s.get("picture_delay_frames") or {}
        ref = (s.get("reference_capture_to_expected_display_ms") or {}).get("median")
        ps = s.get("per_segment") or {}
        def te(seg):
            v = ps.get(seg)
            return "-" if not v else f"{v['tracking_error_px']['rms']:.1f} ({v['tracking_error_pct_of_S']['rms']:.1f}%)"
        still = ps.get("still") or ps.get("still2")
        le = "-" if not still else f"{still['lens_to_eye_centre_px']['mean']:.1f} ({still['lens_to_eye_centre_pct_of_S']:.0f}%)"
        sh = (s.get("missing_per_segment") or {}).get("shake")
        shs = "-" if not sh else f"{sh['glasses_missing'] * 100:.0f}% of {sh['frames']}"
        lost = lost_seconds(d)
        if s.get("finder_saw_no_glasses"):
            shs, lost, le = "not seen by my finder", None, "-"
        print(f"| {product} ({run}) | {lab} | {f(st.get('click_to_camera_shown_s'))} | {f(st.get('click_to_glasses_s'))} | "
              f"{f(ug / 1e6 if ug else None)} ({f(uc / 1e6 if uc else None)}) | {f(ri.get('rate_from_median'), 1)} | "
              f"{f(pdl.get('mean'))} ({f(pdl.get('mean_ms'), 0)}) | {f(ref, 1)} | {f(s.get('glasses_lag_frames'))} | "
              f"{te('turn')} / {te('nod')} | {le} | {shs} | {f(lost, 1)} |")


if __name__ == "__main__":
    main()
