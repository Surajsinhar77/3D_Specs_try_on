"""Judges the control runs against the pass limits written in docs/research/r6-measurements.md
(section 2) before the runs. Prints one line per check. Run without -I:
    C:\\Python313\\python.exe check_controls.py [SUFFIX]
SUFFIX (optional) is added to each run name, for a repeat set (e.g. "-alone")."""
import json
import os
import statistics
import sys

import mtools as mt

BASE = os.path.join(mt.PROJECT, "results", "rig", "measure", "control")
FILE_BYTES = 5893813


def load(run):
    d = os.path.join(BASE, run)
    if not os.path.exists(os.path.join(d, "summary.json")):
        return None, None
    with open(os.path.join(d, "summary.json"), encoding="utf-8") as f:
        s = json.load(f)
    with open(os.path.join(d, "run.json"), encoding="utf-8") as f:
        r = json.load(f)
    return s, r


def sim_log(r):
    for p in r.get("pageLogs", []):
        if p.get("simLog"):
            return p["simLog"]
    return {}


def line(name, ok, text):
    print(f"{name:42s} {'PASS' if ok else 'FAIL'}  {text}")
    return ok


def main():
    sfx = sys.argv[1] if len(sys.argv) > 1 else ""
    results = []
    s2, r2 = load("v2-lag0" + sfx)
    if s2:
        rt = s2["rates"]
        results.append(line("V1 frame numbers read (v2)", rt["product_frame_read_share"] >= 0.95 and rt["reference_read_share"] >= 0.95,
                            f"product {rt['product_frame_read_share']}, reference {rt['reference_read_share']} (limit 0.95)"))
        results.append(line("V2 glasses lag 0", abs(s2["glasses_lag_frames"]) <= 0.5, f"k = {s2['glasses_lag_frames']} (limit 0 +-0.5)"))
        st = s2["per_segment"]["still"]["lens_to_eye_centre_px"]["mean"]
        allrms = (sum(v["tracking_error_px"]["rms"] ** 2 * v["frames"] for v in s2["per_segment"].values())
                  / sum(v["frames"] for v in s2["per_segment"].values())) ** 0.5
        results.append(line("V4 placement, no offset", st <= 1.0 and allrms <= 1.5, f"still lens-eye {st} px (limit 1.0); tracking RMS all {allrms:.3f} px (limit 1.5)"))
        sl = sim_log(r2)
        own = (sl["firstGlassesAt"] - sl["clickAt"]) / 1000
        got = s2["startup"]["click_to_glasses_s"]
        gap = s2["startup"]["uncertainty_s"]
        # the page's click time is its own; the driver's click time is a few ms earlier
        drv = (sl["clickAt"] - r2["clickAt"]) / 1000
        lo, hi = own + drv, own + drv + gap + 0.05
        results.append(line("V8 start-up", lo - 0.001 <= got <= hi, f"measured {got:.3f} s; page's own {own:.3f} s (+{drv:.3f} s from driver click to page click); window [{lo:.3f}, {hi:.3f}]"))
        b = s2["bytes"]["until_glasses"]["bytes"]
        results.append(line("V9 bytes", FILE_BYTES <= b <= FILE_BYTES + 300000, f"{b} counted (limit {FILE_BYTES} to {FILE_BYTES + 300000})"))
        d = s2["picture_delay_frames"]["mean"]
        results.append(line("V11 camera shared", 0 <= d <= 3, f"reference minus product {d} frames (limit 0 to 3)"))
    s3, _ = load("v3-lag4" + sfx)
    if s3:
        results.append(line("V3 glasses lag 4", abs(s3["glasses_lag_frames"] - 4) <= 0.5, f"k = {s3['glasses_lag_frames']} (limit 4 +-0.5)"))
    s5, _ = load("v5-offset" + sfx)
    if s5:
        mx, my = s5["per_segment"]["still"]["lens_mid_minus_eye_mid_px"]
        results.append(line("V5 offset (+5, -3)", abs(mx - 5) <= 1 and abs(my + 3) <= 1, f"still mean ({mx}, {my}) px (limit +-1.0 each)"))
    s6, _ = load("v6-delay200" + sfx)
    if s6 and s2:
        rise = s6["picture_delay_frames"]["mean"] - s2["picture_delay_frames"]["mean"]
        results.append(line("V6 display delay 200 ms", abs(rise - 6.0) <= 1.0, f"delay rose {rise:.2f} frames = {rise * 1000 / 30:.0f} ms (limit 6.0 +-1.0 frames)"))
    s7, _ = load("v7-fps15" + sfx)
    if s7:
        f = s7["rates"]["product_picture_changes_per_s"]
        results.append(line("V7 frame rate cap 15", abs(f - 15) <= 1.5, f"{f} changes a second (limit 15 +-1.5); screencast {s7['rates']['screencast_frames_per_s']}"))
        ri = s7.get("rates_interval") or {}
        print(f"{'   V7 rate from median interval':42s} info  {ri.get('rate_from_median')} a second (median interval {ri.get('median_ms')} ms)")
    s7b, _ = load("v7b-fps20" + sfx)
    if s7b:
        f = (s7b.get("rates_interval") or {}).get("rate_from_median")
        results.append(line("V7b frame rate cap 20 (median interval)", f is not None and abs(f - 20) <= 2, f"{f} a second (limit 20 +-2); "
                            f"plain change count {s7b['rates']['product_picture_changes_per_s']}"))
    if s2 and s2.get("rates_interval"):
        f = s2["rates_interval"]["rate_from_median"]
        results.append(line("V7c uncapped 30 (median interval, v2)", abs(f - 30) <= 3, f"{f} a second (limit 30 +-3); plain change count {s2['rates']['product_picture_changes_per_s']}"))
    base = statistics.median(sim_log(r2)["bench"][2:]) if s2 else None
    wbase = statistics.median(sim_log(r2)["workerBench"][2:]) if s2 else None
    for rate, lo, hi in ((4, 3.0, 5.0), (6, 4.5, 7.5)):
        s, r = load(f"v10-cpu{rate}" + sfx)
        if s and base:
            sl = sim_log(r)
            m = statistics.median(sl["bench"][2:])
            w = statistics.median(sl["workerBench"][2:]) if sl.get("workerBench") else None
            results.append(line(f"V10 CPU {rate}x reaches the frame", lo <= m / base <= hi,
                                f"main thread {m / base:.2f}x slower (limit {lo}-{hi}); worker {w / wbase if w else float('nan'):.2f}x (no limit); "
                                f"base {base} ms, now {m} ms"))
    s12, r12 = load("v12-net-fast4g" + sfx)
    if s12:
        fe = sim_log(r12).get("fetch")
        if fe:
            secs = (fe["endAt"] - fe["startAt"]) / 1000
            results.append(line("V12 network reaches the frame", abs(secs - 5.99) <= 0.2 * 5.99, f"download took {secs:.2f} s for {fe['bytes']} bytes (limit 5.99 +-20%)"))
        else:
            results.append(line("V12 network reaches the frame", False, "the page's download did not finish in the run"))
    s13, _ = load("v13-3d-lag0" + sfx)
    if s13:
        k = s13.get("glasses_lag_frames")
        results.append(line("V13 3D glasses lag 0", k is not None and abs(k) <= 0.5, f"k = {k} (limit 0 +-0.5)"))
        true = [0.0, -0.06 / 1.1613, 0.30 / 1.1613]
        pts = s13.get("lens_points_vs_eyes_in_eye_distances") or {}
        worst = max(abs(a - b) for side in ("right", "left") for a, b in zip(pts.get(side, [9, 9, 9]), true))
        results.append(line("V13 3D lens points", worst <= 0.03, f"right {pts.get('right')}, left {pts.get('left')}; true {[round(x, 3) for x in true]}; worst axis {worst:.3f} (limit 0.03)"))
        for seg, v in (s13.get("per_segment") or {}).items():
            print(f"{'   V13 floor ' + seg:42s} info  tracking error RMS {v['tracking_error_px']['rms']} px, p95 {v['tracking_error_px']['p95']} px ({v['tracking_error_pct_of_S']['rms']}% / {v['tracking_error_pct_of_S']['p95']}% of S), n={v['frames']}")
    s13b, _ = load("v13b-3d-lag3" + sfx)
    if s13b:
        k = s13b.get("glasses_lag_frames")
        results.append(line("V13b 3D glasses lag 3", k is not None and abs(k - 3) <= 0.5, f"k = {k} (limit 3 +-0.5)"))
    s14, r14 = load("v14-aff2" + sfx)
    if s14 and base:
        sl = sim_log(r14)
        m = statistics.median(sl["bench"][2:])
        w = statistics.median(sl["workerBench"][2:])
        print(f"{'   V14 two CPUs (information)':42s} info  main thread {m / base:.2f}x, worker {w / wbase:.2f}x of the V2 baseline; "
              f"shown {(s14.get('rates_interval') or {}).get('rate_from_median')} a second")
    print(f"{sum(results)} of {len(results)} checks passed")


if __name__ == "__main__":
    main()
