"""Part 10 build, step 1 (2026-12-17): inventory of every label head used by the 9 part files, so the explicit label map
(results/22-final-check/label-map.json) can be written from data. Counting unit (22-final-check.md 8): one field =
one dict holding both "value" and "source" (a shape outline counts once). Label head = the source text before the first
" (" or ";" (trimmed). Reads only. Writes results/22-final-check/label_inventory.json."""
import collections, json, pathlib, re

ROOT = pathlib.Path(__file__).resolve().parents[2]
PARTS = {"lens": "results/12-lens/lens-29.json", "front": "results/13-front/front-29.json", "hinge": "results/14-hinge/hinge-29.json",
         "temple": "results/15-temple/temple-29.json", "tip": "results/16-temple-tip/tip-29.json", "nose": "results/18-nose-pads/nose-29.json",
         "depth": "results/19-depth-curve/depth-29.json", "look": "results/20-look/look-29.json", "details": "results/21-small-details/details-29.json"}


def head(src):
    return re.split(r" \(|;", str(src).strip())[0].strip()


def fields(o, out):
    if isinstance(o, dict):
        if "value" in o and "source" in o:
            out.append(head(o["source"]))
        for v in o.values():
            fields(v, out)
    elif isinstance(o, list):
        for v in o:
            fields(v, out)


heads, per_part = collections.Counter(), {}
for name, rel in PARTS.items():
    hs = []
    for r in json.loads((ROOT / rel).read_text(encoding="utf-8"))["records"]:
        fields(r, hs)
    per_part[name] = dict(collections.Counter(hs)); heads.update(hs)
res = {"date": "2026-12-17", "distinct_heads": len(heads), "heads": dict(heads.most_common()), "per_part": per_part}
(ROOT / "results/22-final-check/label_inventory.json").write_text(json.dumps(res, indent=1, ensure_ascii=False), encoding="utf-8")
print(res["distinct_heads"], "distinct heads")
for h, n in heads.most_common():
    print(f"{n:5d}  {h[:110].encode('ascii', 'replace').decode()}")   # the console cannot print the square sign
