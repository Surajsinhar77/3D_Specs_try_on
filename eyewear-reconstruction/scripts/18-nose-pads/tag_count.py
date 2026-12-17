"""Kept evidence script (2026-12-16, fix 1 of the owner's "yes do all 5 fixes"): how EyeBuyDirect's 'nosepads' product
attribute relates to frame material, over every saved EyeBuyDirect page. Replaces the deleted scratch probe whose
counts (332 of 1026 in 18-nose-pads.md 3; 245 of 245 metal + 4 of 559 acetate/plastic in 6) could not be re-checked.

Input: every saved rendered page in try-ON/work/pages/www.eyebuydirect.com/*.html, product records read with
scripts/06b-shop/ebd_products.records (the same reader the collectors use). Unique products by product_id (the first
record seen per id is kept; a later record with different attrs is counted in 'attr_conflicts').
Material groups from the product's own attrs (no names, no hand lists):
  metal only      : has 'metal' or 'titanium', has neither 'acetate' nor 'plastic'
  acetate/plastic : has 'acetate' or 'plastic', has neither 'metal' nor 'titanium'
  mixed           : has one of each group
  none            : no material attr
Output: results/18-nose-pads/evidence/tag_count.json (counts per group, with/without the tag) and stdout.
"""
import json, pathlib, sys
from collections import Counter

ROOT = pathlib.Path(__file__).resolve().parents[2]
PAGES = ROOT.parent / "work" / "pages" / "www.eyebuydirect.com"
sys.path.insert(0, str(ROOT / "scripts" / "06b-shop"))
from ebd_products import records  # noqa: E402

OUT = ROOT / "results/18-nose-pads/evidence/tag_count.json"
M, P = {"metal", "titanium"}, {"acetate", "plastic"}


def group(a):
    m, p = bool(a & M), bool(a & P)
    return "mixed" if m and p else "metal only" if m else "acetate/plastic" if p else "none"


seen, conflicts, rec_total, rec_tag, pages, bad = {}, 0, 0, 0, 0, []
for page in sorted(PAGES.glob("*.html")):
    pages += 1
    try:
        rs = list(records(str(page)))
    except Exception as e:  # a page without product JSON is listed, not hidden
        bad.append(f"{page.name}: {type(e).__name__}"); continue
    for r in rs:
        pid = r.get("product_id")
        if pid is None:
            continue
        a = set(r.get("product_attrs") or [])
        rec_total += 1; rec_tag += "nosepads" in a
        if pid in seen:
            conflicts += seen[pid] != a
        else:
            seen[pid] = a

tot, tag = Counter(), Counter()
for a in seen.values():
    g = group(a); tot[g] += 1; tag[g] += "nosepads" in a
res = {"date": "2026-12-16", "pages_read": pages, "pages_without_records": bad,
       "records_total_with_repeats": rec_total, "records_with_tag_with_repeats": rec_tag,
       "unique_products": len(seen), "unique_with_tag": sum(tag.values()), "attr_conflicts_between_repeats": conflicts,
       "by_material_group": {g: {"products": tot[g], "with_nosepads_tag": tag[g]} for g in sorted(tot)},
       "rule": "scripts/18-nose-pads/tag_count.py docstring"}
OUT.parent.mkdir(parents=True, exist_ok=True)
OUT.write_text(json.dumps(res, indent=1), encoding="utf-8")
print(json.dumps(res, indent=1))
