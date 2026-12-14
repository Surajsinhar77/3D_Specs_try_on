"""Checker v2: shown-frame rate and picture delay of one r6 run over a chosen time window,
and the first time both lenses were found. Read only.

usage: python window_stats.py PRODUCT RUN [T_FROM]
"""
import csv
import os
import statistics
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
PROJECT = os.path.dirname(os.path.dirname(HERE))
N = 1050


def f(v):
    return float(v) if v not in ("", None) else None


def main():
    prod, run = sys.argv[1], sys.argv[2]
    path = os.path.join(PROJECT, "results", "rig", "measure", prod, run, "frames.csv")
    rows = [{k: f(v) for k, v in r.items()} for r in csv.DictReader(open(path, newline="", encoding="utf-8"))]
    two = [r["t"] for r in rows if r["lenses"] == 2 and r["t"] is not None and r["t"] >= 0]
    print("first screen with both lenses:", two[0] if two else None)
    cam = [r["t"] for r in rows if r["n_prod"] is not None and r["t"] is not None and r["t"] >= 0]
    print("first screen with the product's picture read:", cam[0] if cam else None)
    t0 = float(sys.argv[3]) if len(sys.argv) > 3 else (two[0] + 2 if two else (cam[0] + 2 if cam else 0))
    w = [r for r in rows if r["t"] is not None and r["t"] >= t0]
    ch, prev = [], None
    for r in w:
        if r["n_prod"] is None:
            continue
        if prev is not None and r["n_prod"] != prev:
            ch.append(r["ts"])
        prev = r["n_prod"]
    iv = [b - a for a, b in zip(ch, ch[1:])]
    d = []
    for r in w:
        if r["n_ref"] is not None and r["n_prod"] is not None:
            x = (r["n_ref"] - r["n_prod"]) % N
            d.append(x - N if x > N / 2 else x)
    print(f"window from {t0:.2f} s: {len(w)} screens; rate from median interval "
          f"{(1 / statistics.median(iv)) if iv else float('nan'):.2f}; picture delay mean "
          f"{statistics.mean(d) if d else float('nan'):.3f} frames (n={len(d)})")


if __name__ == "__main__":
    main()
