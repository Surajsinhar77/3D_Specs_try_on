"""Checker v5: tabulate every prototype run's summary.json (report statement 14.15).

Usage: C:\\Python313\\python.exe scripts/checker/v5_proto_summaries.py
Reads results/proto/gesture-tryon/<run>/summary.json. Prints one block per run: video, delegate,
CPU slowdown, speed, face/hand ms, capture-to-drawn ms, grabs / put-backs / false grabs, sync px,
fitted lag, picture delay, verdicts. Then the ranges over the V2 runs and over all runs.
"""
import json
import os

ROOT = os.path.normpath(os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..",
                                     "results", "proto", "gesture-tryon"))

rows = []
for run in sorted(os.listdir(ROOT)):
    f = os.path.join(ROOT, run, "summary.json")
    if not os.path.isfile(f):
        continue
    s = json.load(open(f, encoding="utf-8"))
    sp = s.get("speed") or {}
    sy = s.get("sync") or {}
    gp = sy.get("grab_point_to_true_pinch_px") or {}
    lag = sy.get("lag_fit") or {}
    pdl = s.get("picture_delay_frames") or {}
    r = {
        "run": run, "video": s.get("video"), "delegate": s.get("delegate"), "cpu": s.get("cpu"),
        "valid": s.get("validity"), "pps": sp.get("pictures_per_s"), "minsec": sp.get("pictures_per_s_min_full_second"),
        "total_med": sp.get("total_ms_median"), "face": sp.get("face_ms_median"), "hand": sp.get("hand_ms_median"),
        "c2d_med": sp.get("capture_to_drawn_ms_median"), "c2d_p90": sp.get("capture_to_drawn_ms_p90"),
        "grabs": s.get("grabs_ok"), "puts": s.get("put_back_ok"), "false": s.get("false_grabs"),
        "events": len(s.get("events", [])), "sync_med": gp.get("median"), "sync_p90": gp.get("p90"),
        "sync_max": gp.get("max"), "lag_k": lag.get("k"), "pic_delay_med": pdl.get("median"),
        "verdicts": s.get("verdicts"),
    }
    rows.append(r)
    print(f"{run}: video={r['video']} {r['delegate']} cpu_slowdown={r['cpu']} {r['valid']} | "
          f"{r['pps']} pics/s (min full s {r['minsec']}), whole {r['total_med']} ms, face {r['face']} ms, "
          f"hand {r['hand']} ms | capture->drawn {r['c2d_med']} / {r['c2d_p90']} ms | grabs {r['grabs']}/"
          f"{r['events']} put back {r['puts']} false {r['false']} | sync {r['sync_med']} / {r['sync_p90']} / "
          f"max {r['sync_max']} px | lag {r['lag_k']} | picture delay {r['pic_delay_med']}")
    if r["verdicts"]:
        print("     " + "; ".join(f"{k}: {v}" for k, v in r["verdicts"].items()))


def rng(sel, key):
    vals = [x[key] for x in sel if isinstance(x[key], (int, float))]
    return (min(vals), max(vals)) if vals else None


v2 = [x for x in rows if x["run"].startswith("V2")]
nos = [x for x in rows if x["cpu"] in (1, None) and x["delegate"] == "GPU"]
print()
print("V2 runs:", [x["run"] for x in v2])
print("V2 pics/s range (all):", rng(v2, "pps"), "; V2 no-slowdown GPU:", rng([x for x in v2 if x["cpu"] in (1, None)], "pps"))
print("no-slowdown GPU runs (v1+v2) pics/s:", rng(nos, "pps"), "face ms:", rng(nos, "face"), "hand ms:", rng(nos, "hand"))
print("slowdown-4 runs pics/s:", [(x["run"], x["pps"]) for x in rows if x["cpu"] == 4])
