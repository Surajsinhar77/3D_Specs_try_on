"""Checker v5: recompute report 14.13's figures from each hand-test run's summary.json.

Usage: C:\\Python313\\python.exe scripts/checker/v5_hand_summaries.py
Reads results/rig/hand/<product>/<run>/summary.json (not the fitfrom28 copy, not controls).
Prints, per run: validity, CPU median, click-to-glasses, judged events, and per judged event the
on-hand share, back frames, wrong-place screens / window screens, the a/b/c verdicts; then per
product: share range, back range, how many judged events fail a, b, c.
"""
import json
import os
import sys

ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "results", "rig", "hand")
ROOT = os.path.normpath(ROOT)

per_product = {}
total_judged = 0
for product in sorted(os.listdir(ROOT)):
    pdir = os.path.join(ROOT, product)
    if product == "control" or not os.path.isdir(pdir):
        continue
    for run in sorted(os.listdir(pdir)):
        f = os.path.join(pdir, run, "summary.json")
        if not os.path.isfile(f):
            continue
        s = json.load(open(f, encoding="utf-8"))
        judged = [e for e in s.get("events", []) if e.get("judged")]
        total_judged += len(judged)
        print(f"{product}/{run}: valid={s.get('valid_run')} cpu={s.get('machine_cpu_percent_median')} "
              f"click_to_glasses_s={s.get('click_to_glasses_s')} judged={s.get('judged_events')} "
              f"(counted {len(judged)}) verdicts a={s.get('verdict_a')} b={s.get('verdict_b')} c={s.get('verdict_c')}")
        for e in judged:
            st = e.get("full_cover_states", {})
            print(f"   ev{e['event']}: share={e['on_hand_share']:.4f} back={e['back_frames']} "
                  f"back_cam_ms={e.get('back_from_camera_ms')} wrong={e['wrong_place_screens']}/{e['window_screens']} "
                  f"a={e['a']} b={e['b']} c={e['c']} fc_states={st} missing={e.get('glasses_missing_screens_in_window')}")
        d = per_product.setdefault(product, {"share": [], "back": [], "fa": 0, "fb": 0, "fc": 0, "n": 0,
                                             "runs": 0, "cpu": []})
        d["runs"] += 1
        d["cpu"].append(s.get("machine_cpu_percent_median"))
        for e in judged:
            d["share"].append(e["on_hand_share"])
            d["back"].append(e["back_frames"])
            d["n"] += 1
            d["fa"] += e["a"] == "FAIL"
            d["fb"] += e["b"] == "FAIL"
            d["fc"] += e["c"] == "FAIL"

print()
print("PER PRODUCT")
allcpu = []
for p, d in per_product.items():
    allcpu += [c for c in d["cpu"] if c is not None]
    print(f"{p}: runs={d['runs']} judged={d['n']} share {min(d['share'])*100:.1f} to {max(d['share'])*100:.1f}% "
          f"back {min(d['back'])} to {max(d['back'])} frames; fail a {d['fa']}, b {d['fb']}, c {d['fc']} of {d['n']}; "
          f"cpu {d['cpu']}")
print(f"total judged events: {total_judged}; machine cpu median range {min(allcpu)} to {max(allcpu)}")
sys.exit(0)
