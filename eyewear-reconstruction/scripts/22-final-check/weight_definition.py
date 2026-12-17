"""Part 10 data check, step 2 (2026-12-17): does each saved seller page say how the weight is measured (with or without
lenses)? Visible page text only (scripts and styles removed); sentences with "weight" and "lens". Reads only.
Writes results/22-final-check/weight_definition.json."""
import collections, html, json, pathlib, re

ROOT = pathlib.Path(__file__).resolve().parents[2]
front = json.loads((ROOT / "results/13-front/front-29.json").read_text(encoding="utf-8"))["records"]
sizes = {}
for sz in (ROOT / "data").glob("shop-frames*/*/*/sizes.json"):
    j = json.loads(sz.read_text(encoding="utf-8")); sizes[j["product_name"]] = j
rows, ctx = [], collections.Counter()
for f in front:
    s = sizes[f["spec"]]; raw = pathlib.Path(s["page_copy"]).read_text(encoding="utf-8", errors="replace")
    text = re.sub(r"\s+", " ", html.unescape(re.sub(r"<[^>]+>", " ", re.sub(r"(?is)<(script|style)[^>]*>.*?</\1>", " ", raw))))
    hits = [text[max(0, m.start() - 90):m.end() + 90] for m in re.finditer(r"weights?[^.]{0,80}lens|lens[^.]{0,80}weights?", text, re.I)]
    for h in hits:
        ctx[(s["shop"], h.strip())] += 1
    raw_hit = re.search(r'.{0,20}weights? displayed are without (?:the )?lenses.{0,60}', raw, re.I)   # amended: also page code (the shop's "weight-info" text)
    rows.append({"spec": f["spec"], "shop": s["shop"], "sentences": hits[:3],
                 "says_without_lenses": any(re.search(r"without (the )?lens", h, re.I) for h in hits) or bool(raw_hit),
                 "page_code_text": raw_hit.group(0) if raw_hit else None})
res = {"date": "2026-12-17", "says_without_lenses": dict(collections.Counter(f"{r['shop']} | {r['says_without_lenses']}" for r in rows)),
       "distinct": [{"shop": k[0], "pages": n, "text": k[1]} for k, n in ctx.most_common()], "rows": rows}
(ROOT / "results/22-final-check/weight_definition.json").write_text(json.dumps(res, indent=1, ensure_ascii=False), encoding="utf-8")
print(json.dumps(res["says_without_lenses"], indent=1))
for e in res["distinct"][:6]:
    print(f"[{e['shop']}, {e['pages']} pages] {e['text'][:200]}")
