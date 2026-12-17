"""Part 9 data check, step 2 (2026-12-17): the context (80 characters each side, HTML tags removed) of every page-copy
hit for rivet, engrav, embellish, printed, flex hinge, spring hinge, screw, logo, so a reader can see whether a hit is
about THIS frame or site text. Writes results/21-small-details/page_context.json. Reads only."""
import collections, html, json, pathlib, re

ROOT = pathlib.Path(__file__).resolve().parents[2]
WORDS = r"rivet|engrav|embellish|printed|flex hinge|spring hinge|screw|logo"
dc = json.loads((ROOT / "results/21-small-details/data_check.json").read_text(encoding="utf-8"))
sizes = {}
for sz in (ROOT / "data").glob("shop-frames*/*/*/sizes.json"):
    j = json.loads(sz.read_text(encoding="utf-8")); sizes[j["product_name"]] = j
out, distinct = {}, collections.defaultdict(collections.Counter)
for r in dc["rows"]:
    raw = pathlib.Path(sizes[r["spec"]]["page_copy"]).read_text(encoding="utf-8", errors="replace")
    text = re.sub(r"\s+", " ", html.unescape(re.sub(r"<[^>]+>", " ", re.sub(r"(?is)<(script|style)[^>]*>.*?</\1>", " ", raw))))
    hits = []
    for m in re.finditer(WORDS, text, re.I):
        ctx = text[max(0, m.start() - 80):m.end() + 80]
        hits.append({"word": m.group(0).lower(), "context": ctx})
        distinct[m.group(0).lower()][ctx] += 1
    out[r["spec"]] = hits
hinge = {r["spec"]: r["hinge_type"] for r in dc["rows"]}
per_word = {w: sorted(k for k, h in out.items() if any(x["word"] == w for x in h)) for w in distinct}
res = {"date": "2026-12-17", "note": "visible page text only (script/style removed); counts how many of the 29 pages share each context",
       "frames_per_word": {w: {"n": len(v), "frames": v} for w, v in per_word.items()},
       "spring_hinge_text_vs_hinge_part": {"text_yes_part_spring": sum(1 for k in per_word.get("spring hinge", []) if hinge[k] == "spring"),
                                           "text_yes_part_not": [k for k in per_word.get("spring hinge", []) if hinge[k] != "spring"],
                                           "part_spring_text_no": [k for k, v in hinge.items() if v == "spring" and k not in per_word.get("spring hinge", [])]},
       "distinct_contexts": {w: [{"pages": n, "context": c} for c, n in cnt.most_common()] for w, cnt in distinct.items()},
       "by_frame": out}
p = ROOT / "results/21-small-details/page_context.json"; p.write_text(json.dumps(res, indent=1), encoding="utf-8")
print(json.dumps({"frames_per_word": res["frames_per_word"], "spring": res["spring_hinge_text_vs_hinge_part"]}, indent=1))
for w, lst in res["distinct_contexts"].items():
    print(f"== {w}: {len(lst)} distinct contexts")
    for e in lst[:6]:
        print(f"   [{e['pages']} pages] {e['context']}")
