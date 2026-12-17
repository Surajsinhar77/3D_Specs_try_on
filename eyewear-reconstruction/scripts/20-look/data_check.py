"""Part 8 look: read-only data check (2026-12-16, owner's "start look"). Writes results/20-look/data_check.json.
Per frame of the 29: seller colour name, seller material, EyeBuyDirect attributes, Zenni design lines, the saved
page's lines with finish / colour / pattern words, and the by-eye "seen" note of 2026-12-13 (one per frame).
Counts of material and finish words come from this script, not by hand."""
import json, os, re, pathlib
from collections import Counter

ROOT = pathlib.Path(__file__).resolve().parents[2]
WORDS = re.compile(r"(?i)\b(matte|matt|glossy|gloss|shiny|polished|transparent|translucent|clear|crystal|tortoise|"
                   r"havana|pattern|gradient|two-?tone|brushed|metal|gold|silver|gunmetal|acetate|plastic|tr-?90|titanium|"
                   r"finish|coating|anti-?reflective)\b")
front = json.loads((ROOT / "results/13-front/front-29.json").read_text(encoding="utf-8"))["records"]
sizes = {}
for sz in (ROOT / "data").glob("shop-frames*/*/*/sizes.json"):
    j = json.loads(sz.read_text(encoding="utf-8")); sizes[j["product_name"]] = j
rows = []
for f in front:
    s = sizes[f["spec"]]
    photos = s.get("photos") or s.get("images") or []
    seen = sorted({p.get("seen", "") for p in photos if p.get("seen")})
    mat = (s.get("page_text_lines") or {}).get("Material") or (s.get("frame_design_as_written") or {}).get("Material")
    lines = []
    tp = os.path.splitext(s["page_copy"])[0] + ".txt"
    if os.path.exists(tp):
        for ln in open(tp, encoding="utf-8", errors="replace").read().splitlines():
            ln = ln.strip()
            if 3 < len(ln) < 160 and WORDS.search(ln) and not ln.lower().startswith(("i ", "my ", "these ", "love", "great")):
                lines.append(ln)
    rows.append({"spec": f["spec"], "shop": f["shop"], "seller_colour": s.get("colour"), "seller_material": mat,
                 "ebd_attrs": s.get("attrs_from_page_json"), "zenni_design": s.get("frame_design_as_written"),
                 "seen_2026_12_13": seen, "page_lines_with_look_words": sorted(set(lines))[:15]})
res = {"date": "2026-12-16",
       "seller_material_counts": dict(Counter(str(r["seller_material"]) for r in rows)),
       "seller_colour_counts": dict(Counter(str(r["seller_colour"]) for r in rows)),
       "seen_finish_counts": dict(Counter(w.lower() for r in rows for t in r["seen_2026_12_13"]
                                          for w in re.findall(r"(?i)\b(matte|glossy|opaque|transparent|tortoise|metal|gold|silver|brushed|wood)\w*", t))),
       "rows": rows}
out = ROOT / "results/20-look/data_check.json"; out.parent.mkdir(parents=True, exist_ok=True)
out.write_text(json.dumps(res, indent=1), encoding="utf-8")
for k in ("seller_material_counts", "seller_colour_counts", "seen_finish_counts"):
    print(k, res[k])
for r in rows:
    print(f'{r["spec"][-14:]:14s} | colour {r["seller_colour"]} | material {r["seller_material"]} | seen: {"; ".join(r["seen_2026_12_13"])[17:140]}')
