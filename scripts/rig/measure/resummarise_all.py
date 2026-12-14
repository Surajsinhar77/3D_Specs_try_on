"""Summaries of ALL runs again from their saved per-frame results (frames.csv), with the final
analysis code (analyze_run.main_from_csv), and a list of what changed. Run without -I, in a
visible window (it takes several minutes):
    C:\\Python313\\python.exe resummarise_all.py
Keeps each old summary as summary-before-resummary.json beside it. Log, one line per run:
logs/r6-resummarise-<time>.log; changes: results/rig/measure/resummarise-changes-<time>.txt."""
import datetime
import json
import os
import shutil
import sys
import time

import mtools as mt
import analyze_run as ar

BASE = os.path.join(mt.PROJECT, "results", "rig", "measure")
KEYS = [("startup", "click_to_glasses_s"), ("startup", "click_to_camera_shown_s"), ("startup", "uncertainty_s"),
        ("rates_interval", "rate_from_median"), ("rates", "product_picture_changes_per_s"),
        ("picture_delay_frames", "mean"), ("glasses_lag_frames",), ("fit_rms_px",),
        ("off_share_of_frames_with_two_lenses",), ("bytes", "until_glasses", "bytes")]


def get(d, path):
    for k in path:
        if not isinstance(d, dict):
            return None
        d = d.get(k)
    return d


def flat_segments(s):
    out = {}
    for seg, v in (s.get("per_segment") or {}).items():
        out[f"track_rms_{seg}"] = v["tracking_error_px"]["rms"]
        out[f"lens_eye_{seg}"] = v["lens_to_eye_centre_px"]["mean"]
    for seg, v in (s.get("missing_per_segment") or {}).items():
        if v:
            out[f"missing_{seg}"] = v["glasses_missing"]
    return out


def main():
    stamp = datetime.datetime.now().strftime("%Y%m%d-%H%M%S")
    log_path = os.path.join(mt.PROJECT, "logs", f"r6-resummarise-{stamp}.log")
    ch_path = os.path.join(BASE, f"resummarise-changes-{stamp}.txt")
    runs = []
    for product in sorted(os.listdir(BASE)):
        pdir = os.path.join(BASE, product)
        if not os.path.isdir(pdir) or product == "look":
            continue
        for run in sorted(os.listdir(pdir)):
            if os.path.exists(os.path.join(pdir, run, "frames.csv")) and os.path.exists(os.path.join(pdir, run, "summary.json")):
                runs.append((product, run))
    with open(log_path, "a", encoding="utf-8") as lg, open(ch_path, "w", encoding="utf-8") as ch:
        def log(line):
            text = f"{datetime.datetime.now():%Y-%m-%d %H:%M:%S} {line}"
            print(text, flush=True)
            lg.write(text + "\n")
            lg.flush()
        log(f"re-summarising {len(runs)} runs")
        for i, (product, run) in enumerate(runs, 1):
            d = os.path.join(BASE, product, run)
            keep = os.path.join(d, "summary-before-resummary.json")
            if not os.path.exists(keep):
                shutil.copyfile(os.path.join(d, "summary.json"), keep)
            with open(keep, encoding="utf-8") as f:
                old = json.load(f)
            t0 = time.time()
            try:
                ar.main_from_csv(product, run)
                status = "ok"
            except Exception as error:     # keep going; the failure is logged
                status = f"FAILED {error!r}"[:200]
            with open(os.path.join(d, "summary.json"), encoding="utf-8") as f:
                new = json.load(f)
            changes = []
            for path in KEYS:
                a, b = get(old, path), get(new, path)
                if a != b and not (isinstance(a, (int, float)) and isinstance(b, (int, float)) and abs(a - b) < 1e-9):
                    changes.append(f"{'.'.join(path)}: {a} -> {b}")
            fo, fn = flat_segments(old), flat_segments(new)
            for k in sorted(set(fo) | set(fn)):
                if fo.get(k) != fn.get(k):
                    changes.append(f"{k}: {fo.get(k)} -> {fn.get(k)}")
            ch.write(f"== {product}/{run}: {len(changes)} changed\n" + "".join(f"   {c}\n" for c in changes))
            ch.flush()
            log(f"[{i}/{len(runs)}] {product}/{run}: {status}, {time.time() - t0:.0f} s, {len(changes)} figures changed")
        log("re-summarise: done")
    return 0


if __name__ == "__main__":
    sys.exit(main())
