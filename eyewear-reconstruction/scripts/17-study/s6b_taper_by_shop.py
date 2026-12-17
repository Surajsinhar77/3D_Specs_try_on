"""Study 17, S6-B: taper ratio by shop and set (reads only; prints). Tests whether the ratio depends on the shop's
photo style (hypothesis H-T: same kind of frames, different ratio per shop = a photo effect, not the arm).
Usage: python s6b_taper_by_shop.py SET [SET ...]
Shop is read from each mirror set's sizes.json (shop field).
"""
import json
import pathlib
import statistics as st
import sys

ER = pathlib.Path(__file__).resolve().parents[2]
for name in sys.argv[1:]:
    M = ER / "work/17-study/mirror" / name
    shop_of = {}
    for sz in (M / "data").glob("shop-frames*/*/*/sizes.json"):
        s = json.loads(sz.read_text(encoding="utf-8")); shop_of[s["product_name"]] = s["shop"]
    tap = json.loads((M / "results/16-temple-tip/taper.json").read_text(encoding="utf-8"))["specs"]
    by = {}
    for spec, v in tap.items():
        if "taper_ratio" in v:
            by.setdefault(shop_of.get(spec, "?"), []).append(v["taper_ratio"])
    for shop, r in sorted(by.items()):
        q = st.quantiles(r, n=4) if len(r) >= 4 else [None, None, None]
        print(f"{name:6s} {shop:13s} n {len(r):3d} median {st.median(r):.3f} IQR {q[0] and round(q[0], 3)} to "
              f"{q[2] and round(q[2], 3)}")
