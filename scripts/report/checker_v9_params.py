"""Checker v9: do the judging runs use the frozen settings, and were outputs written after each freeze?

For every method: SHA-256 of the method script and of its FROZEN copy; the default settings dict P
read from the FROZEN copy's source (by exec of only the lines that build P is NOT done: the dict is
compared as text in the output json instead); every judging output json's "params" (or "P") field,
creation and last-write times of every judging GLB; the freeze copy's time.
Usage: python params_v9.py PROJECT_DIR
"""
import glob
import hashlib
import json
import os
import sys
import time

M = {"m1": ("m1_parametric.py", "m1/m1_parametric_FROZEN_1801.py"),
     "m2": ("m2_visual_hull.py", "m2/m2_visual_hull_FROZEN_1843.py"),
     "m2b": ("m2b_backlit.py", "m2b/m2b_backlit_FROZEN_1859.py"),
     "m4": ("m4_triposr.py", "m4/m4_triposr_FROZEN_1910.py"),
     "m5": ("m5_hull_lenses.py", "m5/m5_hull_lenses_FROZEN_1859.py")}


def sha(p):
    return hashlib.sha256(open(p, "rb").read()).hexdigest()[:16]


def ts(t):
    return time.strftime("%H:%M:%S", time.localtime(t))


def main():
    root = sys.argv[1]
    R = os.path.join(root, "results", "frame3d")
    for m, (script, frozen) in M.items():
        sp = os.path.join(root, "scripts", "frame3d", script)
        fp = os.path.join(R, frozen)
        print(f"\n== {m}: script {sha(sp)} (write {ts(os.path.getmtime(sp))}), frozen copy {sha(fp)} "
              f"(created {ts(os.path.getctime(fp))}, write {ts(os.path.getmtime(fp))}); same: {sha(sp) == sha(fp)}")
        params_seen = set()
        for js in sorted(glob.glob(os.path.join(R, m, "judging", "*", f"*_{m}.json"))):
            d = json.load(open(js, encoding="utf-8"))
            p = d.get("params", d.get("P"))
            params_seen.add(json.dumps(p, sort_keys=True))
            extra = {k: d[k] for k in ("scale_from", "PRINTED_SCALE", "lens_type", "frame_type") if k in d}
            print(f"  {os.path.relpath(js, R)}: keys {sorted(d)[:12]} {extra}")
        print(f"  distinct params in judging jsons: {len(params_seen)}")
        for p in params_seen:
            print("   ", p[:600])
        for g in sorted(glob.glob(os.path.join(R, m, "judging", "*", "*.glb"))):
            print(f"  {os.path.relpath(g, R)} created {ts(os.path.getctime(g))} written {ts(os.path.getmtime(g))}")


if __name__ == "__main__":
    main()
