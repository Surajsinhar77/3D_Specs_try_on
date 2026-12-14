"""r15: per product, the ranges over all judged events of all its valid runs (for "Answer in short").

    C:\\Python313\\python.exe -I scripts\\rig\\hand\\short_answer.py
"""
import json
import os

PROJECT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))))
BASE = os.path.join(PROJECT, "results", "rig", "hand")
RUNS = {"fittingbox": ["H-front-1r", "H-front-2", "H-front-3", "H-turn-1"], "auglio": ["H-front-1"], "shopar": ["H-front-1"],
        "jeeliz": ["H-front-1"], "warbyparker": ["H-front-1"], "trylive": ["H-front-1"]}

for product, runs in RUNS.items():
    ev = []
    valid = []
    for run in runs:
        with open(os.path.join(BASE, product, run, "summary.json"), encoding="utf-8") as f:
            s = json.load(f)
        valid.append(s.get("valid_run"))
        ev += [e for e in s["events"] if e["judged"]]
    backs = [e["back_frames"] for e in ev]
    shares = [e["on_hand_share"] for e in ev if e["on_hand_share"] is not None]
    a_fail = sum(1 for e in ev if not e["a"].startswith("PASS"))
    b_fail = sum(1 for e in ev if not e["b"].startswith("PASS"))
    c_fail = sum(1 for e in ev if not e["c"].startswith("PASS"))
    wrong = [e["wrong_place_screens"] for e in ev]
    print(f"{product}: runs {len(runs)} valid {valid}; judged events {len(ev)}; "
          f"(a) fail in {a_fail}, back {min(b for b in backs if b is not None) if any(b is not None for b in backs) else None} to "
          f"{max(b for b in backs if b is not None) if any(b is not None for b in backs) else None} frames ({backs}); "
          f"(b) fail in {b_fail}, on-hand {min(shares):.3f} to {max(shares):.3f}; (c) fail in {c_fail}, wrong-place screens {wrong}")
