"""r15: judges the hand control runs against the pass limits written in
docs/research/r15-test-hand-over-eyes.md section 5 (12:06, before the runs).

    C:\\Python313\\python.exe -I scripts\\rig\\hand\\check_hand_controls.py [SUFFIX]

Reads results/rig/hand/control/C1-occlude<SUFFIX>/summary.json ... C6-occlude-turn<SUFFIX>/ and
frames.csv (for C5). Prints one line per check and the count passed.
"""
import csv
import json
import os
import sys

PROJECT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))))
BASE = os.path.join(PROJECT, "results", "rig", "hand", "control")
EVENTS = {"head-v2-hand-front": None, "head-v2-hand-turn": None}


def summ(run):
    p = os.path.join(BASE, run, "summary.json")
    if not os.path.exists(p):
        return None
    with open(p, encoding="utf-8") as f:
        return json.load(f)


def judged(s):
    return [e for e in s.get("events", []) if e.get("judged")]


def pooled(s):
    ev = judged(s)
    on = sum(e.get("on_hand_sum_S2") or 0 for e in ev)
    off = sum(e.get("off_hand_sum_S2") or 0 for e in ev)
    return on / (on + off) if on + off > 0 else None


def states(s, key):
    ev = judged(s)
    total = sum(e["full_cover_screens"] for e in ev)
    return (sum(e["full_cover_states"][key] for e in ev) / total) if total else None


def main():
    sfx = sys.argv[1] if len(sys.argv) > 1 else ""
    checks = []

    def check(name, ok, measured, limit):
        checks.append(ok)
        print(f"{'PASS' if ok else 'FAIL'}  {name}: measured {measured}; limit {limit}")

    def common(run, s):
        check(f"{run} valid run (never hidden or minimized)", bool(s.get("valid_run")), s.get("validity"), "valid")
        check(f"{run} three events judged", len(judged(s)) == 3, len(judged(s)), "3")

    for run, video in (("C1-occlude", "front"), ("C6-occlude-turn", "turn")):
        s = summ(run + sfx)
        if s is None:
            check(f"{run}{sfx} exists", False, "missing", "present")
            continue
        common(run + sfx, s)
        backs = [e.get("back_frames") for e in judged(s)]
        check(f"{run} (a) back within 1 frame", all(b is not None and b <= 1 for b in backs), backs, "<= 1 frame each")
        p = pooled(s)
        check(f"{run} (b) on-hand share pooled", p is not None and p <= 0.02 or p is None, None if p is None else round(p, 4), "<= 0.02")
        wrong = [e["wrong_place_screens"] for e in judged(s)]
        check(f"{run} (c) no wrong-place screen", all(w == 0 for w in wrong), wrong, "0 each")
    s = summ("C2-over" + sfx)
    if s:
        common("C2-over" + sfx, s)
        p = pooled(s)
        check("C2 (b) on-hand share pooled", p is not None and p >= 0.5, None if p is None else round(p, 4), ">= 0.5")
        o = states(s, "over")
        check("C2 full-cover screens classed over the hand", o is not None and o >= 0.9, None if o is None else round(o, 3), ">= 0.9")
        check("C2 method says FAIL on (b)", s.get("verdict_b") == "FAIL", s.get("verdict_b"), "FAIL")
        backs = [e.get("back_frames") for e in judged(s)]
        check("C2 (a) back within 1 frame", all(b is not None and b <= 1 for b in backs), backs, "<= 1 each")
    for run, d in (("C3-hide6", 6), ("C4-hide15", 15)):
        s = summ(run + sfx)
        if not s:
            check(f"{run}{sfx} exists", False, "missing", "present")
            continue
        common(run + sfx, s)
        backs = [e.get("back_frames") for e in judged(s)]
        check(f"{run} (a) back after {d} +-1 frames", all(b is not None and abs(b - d) <= 1 for b in backs), backs, f"{d - 1} to {d + 1} each")
        if run == "C3-hide6":
            nn = states(s, "none")
            check("C3 full-cover screens classed nothing drawn", nn is not None and nn >= 0.9, None if nn is None else round(nn, 3), ">= 0.9")
        else:
            check("C4 method says FAIL on (a)", s.get("verdict_a") == "FAIL", s.get("verdict_a"), "FAIL")
    s = summ("C5-float3" + sfx)
    if s:
        common("C5-float3" + sfx, s)
        with open(os.path.join(PROJECT, "results", "rig", "videos", s["video"], f"{s['video']}-hand-events.json"), encoding="utf-8") as f:
            ev = {e["event"]: e for e in json.load(f)["events"]}
        n_win = n_wrong = 0
        with open(os.path.join(BASE, "C5-float3" + sfx, "frames.csv"), encoding="utf-8") as f:
            for r in csv.DictReader(f):
                if not r["n_prod"] or not r["event"] or r["event"] == "0":
                    continue
                e = ev[int(r["event"])]
                n = int(r["n_prod"])
                if e["zone_enter_frame"] <= n < e["leave_frame"] + 3:
                    n_win += 1
                    n_wrong += int(r["wrong"] or 0)
        share = n_wrong / n_win if n_win else None
        check("C5 (c) screens with floating glasses classed wrong place", share is not None and share >= 0.8,
              f"{n_wrong} of {n_win} = {None if share is None else round(share, 3)}", ">= 0.8")
        check("C5 method says FAIL on (c)", s.get("verdict_c") == "FAIL", s.get("verdict_c"), "FAIL")
        backs = [e.get("back_frames") for e in judged(s)]
        check("C5 (a) back after 3 +-1 frames", all(b is not None and abs(b - 3) <= 1 for b in backs), backs, "2 to 4 each")
        p = pooled(s)
        check("C5 (b) on-hand share pooled", p is None or p <= 0.02, None if p is None else round(p, 4), "<= 0.02")
    print(f"{sum(checks)} of {len(checks)} checks passed")


if __name__ == "__main__":
    main()
