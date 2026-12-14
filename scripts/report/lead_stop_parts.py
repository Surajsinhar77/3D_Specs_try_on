"""Which preparation step makes each shop-page stop before the click (lead, 2026-12-12).

For every r20 run of the processor-on-the-page ways (Bc, Ic), lists the long tasks
(over 50 ms) before the "Try on" click and places each in the preparation steps the
page logged: start -> face model set up -> face warm-up done -> hand model set up -> end.
Also prints the longest gap between animation frames before the click.
"""
import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
W = ROOT / "results" / "proto" / "warmup"


def phase(t, prep):
    names = [("startAt", "before set-up"), ("faceModelAt", "face model set-up"),
             ("faceWarmAt", "face warm-up"), ("handModelAt", "hand model set-up"),
             ("endAt", "hand warm-up")]
    last = "before set-up"
    for key, name in names:
        v = prep.get(key)
        if v is None:
            continue
        if t < v:
            return name
        last = "after " + key
    return last


def main():
    runs = sorted([p for p in W.iterdir() if p.is_dir() and
                   (p.name.startswith("WJ-Bc") or p.name.startswith("WK-Ic"))])
    for r in runs:
        log = json.loads((r / "shop-log.json").read_text(encoding="utf-8"))
        click = log["shop"]["click"]["at"]
        prep = log["proto"].get("prep") or {}
        lts = [lt for lt in log["rec"]["longtasks"] if lt[0] < click]
        raf = [t for t in log["raf"] if t < click]
        gaps = sorted(((b - a, a) for a, b in zip(raf, raf[1:])), reverse=True)[:3]
        print(f"{r.name}: click {click:.0f} ms; prep " +
              ", ".join(f"{k} {v:.0f}" for k, v in prep.items() if isinstance(v, (int, float))))
        for start, dur in lts:
            mid = start + dur / 2
            print(f"   long task at {start:.0f} ms, {dur} ms -> {phase(mid, prep)}")
        print("   longest frame gaps before click: " +
              ", ".join(f"{g:.0f} ms at {a:.0f}" for g, a in gaps))
    return 0


if __name__ == "__main__":
    sys.exit(main())
