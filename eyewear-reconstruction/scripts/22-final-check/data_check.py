"""Part 10 final check: data check BEFORE any plan says "can" (2026-12-17). Reads only.
1. Every part file: top-level keys, record count, record keys, and every value/unit/source triple with unit "mm" or
   "g" (path, how many frames, the source labels seen), so the plan knows what each part gives in real units.
2. Seller weight per frame: as written, parsed grams, material.
Writes results/22-final-check/data_check.json."""
import collections, json, pathlib, re

ROOT = pathlib.Path(__file__).resolve().parents[2]
PARTS = {"1 lens": "results/12-lens/lens-29.json", "2 front": "results/13-front/front-29.json",
         "3 hinge": "results/14-hinge/hinge-29.json", "4 temple": "results/15-temple/temple-29.json",
         "5 temple tip": "results/16-temple-tip/tip-29.json", "6 nose pads": "results/18-nose-pads/nose-29.json",
         "7 depth and curve": "results/19-depth-curve/depth-29.json", "8 look": "results/20-look/look-29.json",
         "9 small details": "results/21-small-details/details-29.json"}


def walk(o, path, hits):
    if isinstance(o, dict):
        if {"value", "unit", "source"} <= set(o) and o.get("unit") in ("mm", "g", "deg", "mm2", "cm3"):
            hits[path].append((o["unit"], str(o["source"]).split(" (")[0].split(";")[0][:70], o["value"] is not None))
        for k, v in o.items():
            walk(v, f"{path}.{k}", hits)
    elif isinstance(o, list):
        for v in o[:1]:
            walk(v, path + "[]", hits)


res = {"date": "2026-12-17", "parts": {}}
for name, rel in PARTS.items():
    d = json.loads((ROOT / rel).read_text(encoding="utf-8"))
    recs = d.get("records") or []
    hits = collections.defaultdict(list)
    for r in recs:
        walk(r, "", hits)
    res["parts"][name] = {"file": rel, "top_keys": sorted(d.keys()), "records": len(recs),
                          "record_keys": sorted(recs[0].keys()) if recs else [],
                          "unit_fields": {p: {"frames": len(v), "unit": v[0][0], "with_value": sum(x[2] for x in v),
                                              "labels": dict(collections.Counter(x[1] for x in v))} for p, v in sorted(hits.items())}}
rows = []
for f in json.loads((ROOT / PARTS["2 front"]).read_text(encoding="utf-8"))["records"]:
    for sz in (ROOT / "data").glob("shop-frames*/*/*/sizes.json"):
        j = json.loads(sz.read_text(encoding="utf-8"))
        if j["product_name"] == f["spec"]:
            w = ((j.get("listed_sizes_mm") or {}).get("Weight (g)") or (j.get("frame_design_as_written") or {}).get("Weight")
                 or (j.get("page_text_lines") or {}).get("Weight"))
            m = re.search(r"(\d+(?:\.\d+)?)\s*(?:g|grams)?", str(w or ""))
            mat = (j.get("page_text_lines") or {}).get("Material") or (j.get("frame_design_as_written") or {}).get("Material")
            rows.append({"spec": f["spec"], "shop": j["shop"], "weight_as_written": w, "grams": float(m.group(1)) if m else None,
                         "material": mat})
res["seller_weight"] = {"rows": rows, "with_weight": sum(r["grams"] is not None for r in rows),
                        "frames_by_shop_material": dict(collections.Counter(f"{r['shop']} | {r['material']}" for r in rows)),
                        "grams_by_material": {k: sorted(r["grams"] for r in rows if r["material"] == k and r["grams"] is not None)
                                              for k in sorted({r["material"] for r in rows})}}
out = ROOT / "results/22-final-check/data_check.json"; out.parent.mkdir(parents=True, exist_ok=True)
out.write_text(json.dumps(res, indent=1, ensure_ascii=False, default=str), encoding="utf-8")
for name, p in res["parts"].items():
    print(f"== {name}: {p['records']} records; unit fields:")
    for path, v in p["unit_fields"].items():
        print(f"   {path}: {v['frames']} frames, {v['unit']}, with value {v['with_value']}, labels {v['labels']}")
print("seller weight:", res["seller_weight"]["with_weight"], "of", len(rows))
print(json.dumps(res["seller_weight"]["grams_by_material"]))
