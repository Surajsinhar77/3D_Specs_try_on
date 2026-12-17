"""Part 7 depth and curve: read-only data check (2026-12-16, owner's "start depth and curve"). Writes nothing but
results/19-depth-curve/data_check.json.
1. Side views per frame: bend_iso.json 'view' (true side / angled) for the 29.
2. Seller words about curve / tilt / depth in each frame's saved page text (sizes.json page_copy .txt): base curve,
   wrap, curve, pantoscopic, tilt, depth, face form; the lines are kept as written.
3. What earlier parts already give: front depth and curve fields (front-29), hinge z (hinge-29), temple pose."""
import json, os, re, pathlib
from collections import Counter

ROOT = pathlib.Path(__file__).resolve().parents[2]
WORDS = re.compile(r"(?i)\b(base curve|wrap|curv\w*|pantoscopic|tilt|depth|face ?form)\b")
bend = {r["spec"]: r for r in json.loads((ROOT / "results/15-temple/checks/bend_iso/bend_iso.json").read_text(encoding="utf-8"))}
front = {r["spec"]: r for r in json.loads((ROOT / "results/13-front/front-29.json").read_text(encoding="utf-8"))["records"]}
sizes = {}
for sz in (ROOT / "data").glob("shop-frames*/*/*/sizes.json"):
    j = json.loads(sz.read_text(encoding="utf-8")); sizes[j["product_name"]] = j
rows, views = [], Counter()
for spec, f in front.items():
    s = sizes[spec]; b = bend.get(spec, {})
    views[(f["shop"], b.get("view"))] += 1
    txt_path = os.path.splitext(s["page_copy"])[0] + ".txt"
    lines = []
    if os.path.exists(txt_path):
        for ln in open(txt_path, encoding="utf-8", errors="replace").read().splitlines():
            if WORDS.search(ln) and len(ln) < 300:
                lines.append(ln.strip())
    rows.append({"spec": spec, "shop": f["shop"], "side_view": b.get("view"),
                 "front_depth": f["depth"], "front_curve_and_tilt": f["front_curve_and_tilt"],
                 "seller_lines_with_curve_words": sorted(set(lines))[:12]})
word_hits = Counter(w.lower() for r in rows for ln in r["seller_lines_with_curve_words"] for w in WORDS.findall(ln))
res = {"date": "2026-12-16", "side_views_by_shop": {f"{k[0]} / {k[1]}": n for k, n in views.items()},
       "seller_word_hits": dict(word_hits), "rows": rows}
out = ROOT / "results/19-depth-curve/data_check.json"; out.parent.mkdir(parents=True, exist_ok=True)
out.write_text(json.dumps(res, indent=1), encoding="utf-8")
print(res["side_views_by_shop"]); print(res["seller_word_hits"])
for r in rows:
    if r["seller_lines_with_curve_words"]:
        print(r["spec"], "|", " || ".join(r["seller_lines_with_curve_words"])[:400])
