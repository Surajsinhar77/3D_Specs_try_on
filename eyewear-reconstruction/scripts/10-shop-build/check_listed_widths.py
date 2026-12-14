"""Lead's independent check of item 10's main finding: for every shop frame, compare the listed total
front width W with 2*A + DBL (two lens widths plus the bridge). A full-rim front must be wider than
2A + DBL by both temporal rim/end-piece widths. Reads only sizes.json files.
Usage: python check_listed_widths.py
"""
import glob, json, os, re

base = os.path.join(os.path.dirname(__file__), "..", "..", "data", "shop-frames")
def num(v):
    m = re.search(r"[\d.]+", str(v))
    return float(m.group()) if m else None

for path in sorted(glob.glob(os.path.join(base, "*", "*", "sizes.json"))):
    s = json.load(open(path, encoding="utf-8"))
    L = s.get("listed_sizes_mm") or s.get("listed_sizes_as_written", {})
    get = lambda *keys: next((num(v) for k, v in L.items() if any(x.lower() in k.lower() for x in keys)), None)
    A, D, W = get("Lens Width"), get("Bridge"), get("Total Width", "Frame Width")
    folder = os.path.basename(os.path.dirname(path))
    if None in (A, D, W):
        print(f"{folder:40s} missing: A={A} DBL={D} W={W}")
        continue
    print(f"{folder:40s} A={A:4.0f} DBL={D:3.0f} W={W:4.0f}  W-(2A+DBL)={W-(2*A+D):+5.0f} mm")
