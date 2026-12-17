"""Part 10 review 1 (owner's paste, 2026-12-17): checks of the review's claims, by script. Reads only.
C1 how many seller weights fall inside T1's lower-upper values (density 1.27-1.34 with metal 1.5-3.0 g, sizes fixed).
C2 assumption sweep (can errors cancel?): front depth 3/4/5/6/7 mm x temple thickness 3/4/5 mm x metal 0/1.5/2.25/3 g
   x density 1.27/1.30/1.34 (180 combinations), recomputed from T1's saved volumes; for each: MAE, Spearman, and
   whether T1's criterion (MAE < baseline 3.40 g AND Spearman >= 0.5) is met.
C3 identity across the 9 part files: which fields each record carries (spec, product_id, shop); (shop, product_id)
   unique and one-to-one with sizes.json; same set in every file.
C4 label variety: distinct source-label first words across the 9 files (how a first-word count would read).
C5 part status as written by the parts themselves (fields named status / schema / header notes), so the assembled
   record can carry it; plus the owner's acceptance words found in the research notes (lines with ACCEPTED / SAVED).
Writes results/22-final-check/review1_checks.json."""
import collections, itertools, json, pathlib, re, statistics

ROOT = pathlib.Path(__file__).resolve().parents[2]
rd = lambda rel: json.loads((ROOT / rel).read_text(encoding="utf-8"))
T1 = rd("results/22-final-check/exp/exp_weight.json"); R = T1["rows"]; sel = [r["seller_g"] for r in R]
res = {"date": "2026-12-17"}
inside = [r["spec"] for r in R if r["pred_lo_g"] <= r["seller_g"] <= r["pred_hi_g"]]
res["C1"] = {"inside": len(inside), "of": len(R), "frames_inside": inside,
             "note": "lower-upper values vary density and metal only; sizes fixed (a partial sensitivity interval)"}


def ranks(xs):
    order = sorted(range(len(xs)), key=lambda i: xs[i]); r = [0.0] * len(xs); i = 0
    while i < len(order):
        j = i
        while j + 1 < len(order) and xs[order[j + 1]] == xs[order[i]]:
            j += 1
        for k in range(i, j + 1):
            r[order[k]] = (i + j) / 2.0 + 1
        i = j + 1
    return r


def spearman(a, b):
    ra, rb = ranks(a), ranks(b); ma, mb = statistics.mean(ra), statistics.mean(rb)
    return sum((x - ma) * (y - mb) for x, y in zip(ra, rb)) / (sum((x - ma) ** 2 for x in ra) * sum((y - mb) ** 2 for y in rb)) ** 0.5


base = T1["mae_baseline_median_g"]; combos = []
for depth, t, metal, rho in itertools.product([3, 4, 5, 6, 7], [3, 4, 5], [0, 1.5, 2.25, 3.0], [1.27, 1.30, 1.34]):
    pred = [rho * (r["v_front_cm3"] * depth / r["depth_mm"] + r["v_temple_cm3"] * t / r["t_mm"]) + metal for r in R]
    mae = statistics.mean(abs(p - s) for p, s in zip(pred, sel)); sp = spearman(pred, sel)
    combos.append({"depth": depth, "t": t, "metal": metal, "rho": rho, "mae": round(mae, 2), "spearman": round(sp, 3),
                   "met": mae < base and sp >= 0.5})
met = [c for c in combos if c["met"]]
best = sorted(combos, key=lambda c: c["mae"])[:8]
res["C2"] = {"combinations": len(combos), "criterion_met": len(met), "share_met": round(len(met) / len(combos), 3),
             "depths_meeting": dict(collections.Counter(c["depth"] for c in met)),
             "best_8_by_mae": best, "T1_setting_rank_by_mae": 1 + sorted(c["mae"] for c in combos).index(
                 next(c["mae"] for c in combos if (c["depth"], c["t"], c["metal"], c["rho"]) == (5, 4, 2.25, 1.30)))}
PARTS = {"lens": "results/12-lens/lens-29.json", "front": "results/13-front/front-29.json", "hinge": "results/14-hinge/hinge-29.json",
         "temple": "results/15-temple/temple-29.json", "tip": "results/16-temple-tip/tip-29.json", "nose": "results/18-nose-pads/nose-29.json",
         "depth": "results/19-depth-curve/depth-29.json", "look": "results/20-look/look-29.json", "details": "results/21-small-details/details-29.json"}
sizes = {}
for sz in (ROOT / "data").glob("shop-frames*/*/*/sizes.json"):
    j = json.loads(sz.read_text(encoding="utf-8")); sizes[j["product_name"]] = (j["shop"], str(j["product_id"]))
ident, labels = {}, collections.Counter()
for name, rel in PARTS.items():
    recs = rd(rel)["records"]
    keys = {k for k in ("spec", "product", "product_id", "shop", "seller") if k in recs[0]}
    names = [r.get("spec") or r.get("product") for r in recs]
    pids = [str(r["product_id"]) for r in recs if "product_id" in r]
    via_sizes = [sizes.get(n) for n in names]
    ident[name] = {"identity_fields": sorted(keys), "records": len(recs), "names_unique": len(set(names)) == len(names),
                   "product_id_field": "product_id" in keys,
                   "product_id_matches_sizes": (all(sizes[n][1] == p for n, p in zip(names, pids)) if pids else "no product_id field"),
                   "all_names_in_sizes": all(v is not None for v in via_sizes)}

    def walk(o):
        if isinstance(o, dict):
            if "source" in o and isinstance(o["source"], str):
                labels[re.split(r"[\s(:;,]", o["source"].strip())[0]] += 1
            for v in o.values():
                walk(v)
        elif isinstance(o, list):
            for v in o:
                walk(v)
    walk(recs)
sets = {n: frozenset((r.get("spec") or r.get("product")) for r in rd(rel)["records"]) for n, rel in PARTS.items()}
res["C3"] = {"per_file": ident, "same_29_names_in_all": len(set(sets.values())) == 1,
             "shop_pid_unique_in_sizes": len(set(sizes.values())) == len(sizes)}
res["C4"] = {"distinct_first_words": len(labels), "first_word_counts": dict(labels.most_common())}
acc = []
for p in sorted((ROOT / "research").glob("1[2-9]-*.md")) + sorted((ROOT / "research").glob("2[0-1]-*.md")):
    for i, line in enumerate(p.read_text(encoding="utf-8").splitlines(), 1):
        if re.search(r"\b(ACCEPTED|PROVISIONAL|SAVED|re-locked|COMPLETE)\b", line) and re.search(r"owner|his|snapshot|accept", line, re.I):
            acc.append({"file": p.name, "line": i, "text": line.strip()[:150]})
res["C5"] = {"acceptance_lines": acc[:60], "count": len(acc)}
(ROOT / "results/22-final-check/review1_checks.json").write_text(json.dumps(res, indent=1, ensure_ascii=False), encoding="utf-8")
print(json.dumps({"C1": res["C1"], "C2": {k: v for k, v in res["C2"].items() if k != "best_8_by_mae"}, "C3": res["C3"]}, indent=1))
print("C2 best:", json.dumps(res["C2"]["best_8_by_mae"][:5]))
print("C4:", res["C4"]["distinct_first_words"], "distinct first words")
print(json.dumps(res["C4"]["first_word_counts"]))
