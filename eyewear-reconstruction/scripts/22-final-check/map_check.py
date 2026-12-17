"""Part 10 build, step 2 (2026-12-17): apply label-map.json to every head in label_inventory.json; list the heads that no
rule maps (with counts), and the count per class. Reads only; prints ASCII-safe text (the console cannot print the
square sign). Writes results/22-final-check/map_check.json."""
import collections, json, pathlib, re

ROOT = pathlib.Path(__file__).resolve().parents[2]
D = ROOT / "results/22-final-check"
M = json.loads((D / "label-map.json").read_text(encoding="utf-8"))["rules"]
H = json.loads((D / "label_inventory.json").read_text(encoding="utf-8"))["heads"]


def cls(h):
    return next((c for p, c in M if re.search(p, h)), "unmapped")


by_class = collections.Counter(); unmapped = {}
for h, n in H.items():
    c = cls(h); by_class[c] += n
    if c == "unmapped":
        unmapped[h] = n
res = {"date": "2026-12-17", "fields": sum(H.values()), "by_class": dict(by_class.most_common()),
       "unmapped_heads": len(unmapped), "unmapped_fields": sum(unmapped.values()), "unmapped": unmapped}
(D / "map_check.json").write_text(json.dumps(res, indent=1, ensure_ascii=False), encoding="utf-8")
print(json.dumps({k: v for k, v in res.items() if k != "unmapped"}, indent=1))
for h, n in sorted(unmapped.items(), key=lambda x: -x[1]):
    print(f"{n:4d}  {h[:120].encode('ascii', 'replace').decode()}")
