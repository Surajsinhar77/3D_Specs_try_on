"""Temple check 3: compare the by-eye stamp readings with the seller numbers (lens width, bridge, temple length)."""
import json, pathlib

ROOT = pathlib.Path(__file__).resolve().parents[2]
rd = json.loads((ROOT / "results/15-temple/checks/stamps_read_by_eye.json").read_text(encoding="utf-8"))["readings"]
same = diff = 0
for sz in sorted((ROOT / "data").glob("shop-frames*/eyebuydirect/*/sizes.json")):
    j = json.loads(sz.read_text(encoding="utf-8")); s = j["listed_sizes_mm"]
    seller = [float(s["Lens Width"]), float(s["Bridge Width"]), float(s["Arm Width (temple length; EyeBuyDirect's own label)"])]
    st = [float(v) for v in rd[j["product_name"]]]
    ok = seller == st; same += ok; diff += not ok
    print(f'{j["product_name"]:10s} stamp {st} seller {seller} {"SAME" if ok else "DIFFERENT"}')
print("same", same, "different", diff)
