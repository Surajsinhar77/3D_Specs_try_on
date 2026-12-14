"""Checker v2: recompute r6's key control numbers from the raw files, with my own simple code
(not r6's analyze_run.py). Reads frames.csv and run.json of each control run and the ground
truth of head-v1-front. Writes nothing; prints.

Columns of frames.csv (r6): i, ts (s, Chrome's screencast time), t (s after click), n_ref,
n_prod, present, area, lenses, r_x, r_y, l_x, l_y (lens centres).

usage: python recompute_controls.py [RESULTS_DIR] [PRODUCT]   (default results/rig/measure, control)
"""
import csv
import json
import os
import statistics
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
PROJECT = os.path.dirname(os.path.dirname(HERE))
N = 1050


def fnum(v):
    return float(v) if v not in ("", None) else None


def load_truth(name="head-v1-front"):
    path = os.path.join(PROJECT, "results", "rig", "videos", name, f"{name}-truth.csv")
    with open(path, newline="", encoding="utf-8") as f:
        rows = list(csv.DictReader(f))
    mid = [((float(r["eye_r_px"]) + float(r["eye_l_px"])) / 2, (float(r["eye_r_py"]) + float(r["eye_l_py"])) / 2)
           for r in rows]
    seg = [r["segment"] for r in rows]
    eye_d = [float(r["eye_dist_px"]) for r in rows]
    return mid, seg, eye_d


def truth_mid_at(mid, f):
    """eye mid-point at a fractional frame number (linear between frames, wrap at N)."""
    a = int(f // 1)
    w = f - a
    p0, p1 = mid[a % N], mid[(a + 1) % N]
    return p0[0] * (1 - w) + p1[0] * w, p0[1] * (1 - w) + p1[1] * w


def analyse(run_dir, mid, seg):
    rows = []
    with open(os.path.join(run_dir, "frames.csv"), newline="", encoding="utf-8") as f:
        for r in csv.DictReader(f):
            rows.append({k: (fnum(v) if k != "i" else int(v)) for k, v in r.items()})
    out = {"screens": len(rows)}
    gl = [r for r in rows if r["present"] == 1 and r["t"] is not None and r["t"] >= 0]
    if not gl:
        out["first_glasses_t"] = None
        return out, rows
    t0 = gl[0]["t"]
    out["first_glasses_t"] = round(t0, 3)
    steady = [r for r in rows if r["t"] is not None and r["t"] >= t0 + 2]
    out["steady_screens"] = len(steady)
    out["prod_read_share"] = round(sum(r["n_prod"] is not None for r in steady) / max(1, len(steady)), 4)
    out["ref_read_share"] = round(sum(r["n_ref"] is not None for r in steady) / max(1, len(steady)), 4)
    d = []
    for r in steady:
        if r["n_ref"] is not None and r["n_prod"] is not None:
            x = (r["n_ref"] - r["n_prod"]) % N
            if x > N / 2:
                x -= N
            d.append(x)
    out["picture_delay_mean"] = round(statistics.mean(d), 3) if d else None
    out["picture_delay_median"] = statistics.median(d) if d else None
    # shown-frame changes over the steady part
    ch = []
    prev = None
    for r in steady:
        if r["n_prod"] is None:
            continue
        if prev is not None and r["n_prod"] != prev[1]:
            ch.append(r["ts"])
        prev = (r["ts"], r["n_prod"])
    if len(ch) > 2:
        dur = steady[-1]["ts"] - steady[0]["ts"]
        out["changes_per_s_plain"] = round(len(ch) / dur, 2)
        iv = [b - a for a, b in zip(ch, ch[1:])]
        out["rate_from_median_interval"] = round(1 / statistics.median(iv), 2)
    # lens mid vs eye mid, and a simple lag fit (lens mid follows truth at frame n_prod - k)
    pts = []
    for r in steady + [r for r in rows if r["t"] is not None and t0 <= r["t"] < t0 + 2]:
        if r["lenses"] == 2 and None not in (r["r_x"], r["r_y"], r["l_x"], r["l_y"], r["n_prod"]):
            pts.append((r["n_prod"], (r["r_x"] + r["l_x"]) / 2, (r["r_y"] + r["l_y"]) / 2))
    out["frames_with_two_lenses"] = len(pts)
    still = [(n, x, y) for n, x, y in pts if seg[int(n) % N] == "still"]
    if still:
        dx = [x - mid[int(n) % N][0] for n, x, y in still]
        dy = [y - mid[int(n) % N][1] for n, x, y in still]
        out["still_mid_offset"] = (round(statistics.mean(dx), 2), round(statistics.mean(dy), 2), len(still))
        sp = [((r["r_x"] - r["l_x"]) ** 2 + (r["r_y"] - r["l_y"]) ** 2) ** 0.5 for r in rows
              if r["lenses"] == 2 and None not in (r["r_x"], r["l_x"], r["n_prod"]) and r["t"] is not None
              and r["t"] >= t0 and seg[int(r["n_prod"]) % N] == "still"]
        if sp:
            out["still_lens_spacing_px"] = round(statistics.mean(sp), 2)
    def fit(points):
        best = None
        k = -4.0
        while k <= 16.0001:
            e = []
            for n, x, y in points:
                tx, ty = truth_mid_at(mid, n - k)
                e.append((x - tx) ** 2 + (y - ty) ** 2)
            rms = (sum(e) / len(e)) ** 0.5 if e else None
            if rms is not None and (best is None or rms < best[1]):
                best = (k, rms)
            k += 0.25
        return (best[0], round(best[1], 3)) if best else (None, None)

    out["lag_fit_k"], out["lag_fit_rms_px"] = fit(pts)
    smooth = [p for p in pts if seg[int(p[0]) % N] != "shake"]
    out["lag_fit_k_no_shake"], out["lag_fit_rms_no_shake"] = fit(smooth)
    return out, rows


def sim(run_dir):
    with open(os.path.join(run_dir, "run.json"), encoding="utf-8") as f:
        r = json.load(f)
    s = {}
    for p in r.get("pageLogs", []):
        if p.get("simLog"):
            s = p["simLog"]
    return r, s


def main():
    base = sys.argv[1] if len(sys.argv) > 1 else os.path.join(PROJECT, "results", "rig", "measure")
    product = sys.argv[2] if len(sys.argv) > 2 else "control"
    mid, seg, _ = load_truth()
    d0 = os.path.join(base, product)
    results = {}
    for run in sorted(os.listdir(d0)):
        rd = os.path.join(d0, run)
        if not os.path.exists(os.path.join(rd, "frames.csv")):
            print(f"{run}: no frames.csv")
            continue
        o, _ = analyse(rd, mid, seg)
        r, s = sim(rd)
        if s:
            bench = s.get("bench") or []
            wb = s.get("workerBench") or []
            o["bench_median_ms"] = statistics.median(bench[2:]) if len(bench) > 2 else None
            o["worker_bench_median_ms"] = statistics.median(wb[2:]) if len(wb) > 2 else None
            if s.get("firstGlassesAt") and s.get("clickAt"):
                o["page_own_click_to_glasses_s"] = round((s["firstGlassesAt"] - s["clickAt"]) / 1000, 3)
            if s.get("fetch") and s["fetch"].get("endAt"):
                o["page_fetch_s"] = round((s["fetch"]["endAt"] - s["fetch"]["startAt"]) / 1000, 3)
        o["cfg"] = r.get("config", {}).get("url", "") if isinstance(r.get("config"), dict) else ""
        results[run] = o
        print(run, json.dumps(o))
    if "v2-lag0" in results:
        b2 = results["v2-lag0"]
        for run in ("v10-cpu4", "v10-cpu6"):
            if run in results and b2.get("bench_median_ms") and results[run].get("bench_median_ms"):
                print(f"{run}: main thread {results[run]['bench_median_ms'] / b2['bench_median_ms']:.2f}x of v2")
        if "v6-delay200" in results and b2.get("picture_delay_mean") is not None:
            print(f"v6 rise over v2: {results['v6-delay200']['picture_delay_mean'] - b2['picture_delay_mean']:.2f} frames")


if __name__ == "__main__":
    main()
