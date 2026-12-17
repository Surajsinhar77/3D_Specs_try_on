"""Study 17, stage S1 (EyeBuyDirect): candidate frames from saved listing/category pages.

Reads only: try-ON/work/pages/www.eyebuydirect.com/<page>.html (rendered by fetch_page.py) and the
existing frame folders (to exclude the 29). Writes only results/17-study/s1-ebd-candidates.json.

Pages, in this fixed order: the 4 listings saved for 06b/11 (page 1 of each), then the category pages
of work/17-study/s1-ebd-category-pages.txt in file order. (The "-page-N" links render page 1 again in
headless Chrome: checked 2026-12-16 on pages 2, 9, 15 -> same 109 records; those copies were deleted.)

Rule = research/06b-shop-frames.md R2, mechanically, from the page's own record fields:
  R2.1 product_type == "eyeglasses"
  R2.2 "full-rim" in product_attrs
  R2.4 material attr acetate / plastic / tr90, and none of metal / titanium / mixed
  R2.6 lens width, bridge, temple length present
  R2.3 opaque solid colour: pre-dropped here only when the colour NAME states non-solid (COLOUR_OUT,
       page vocabulary); opacity itself is judged later by looking at the photos
  existing 29 excluded by product id AND by model id; one colour per model;
  C7 (17-study.md 5a): within a model, a colour named "...black..." first, else first in page order.
"""
import glob
import json
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
ER = os.path.dirname(os.path.dirname(HERE))
TRY = os.path.dirname(ER)
sys.path.insert(0, os.path.join(ER, "scripts", "06b-shop"))
import ebd_products  # noqa: E402  (read-only parser; main() guarded)

OLD_PAGES = ["i6b-ebd-list-acetate", "i6b-ebd-list-round", "i11-ebd-list-rectangle", "i11-ebd-list-square"]
COLOUR_OUT = ("clear", "crystal", "translucent", "transparent", "tortoise", "havana", "floral",
              "striped", "stripe", "pattern", "marble", "gold", "silver", "gradient", "/", "&", " and ")
MAT_IN = {"acetate", "plastic", "tr90"}
MAT_OUT = {"metal", "titanium", "mixed"}
SHAPES = ("rectangle", "square", "round", "cat-eye", "oval", "geometric", "aviator")


def pages():
    lst = os.path.join(ER, "work", "17-study", "s1-ebd-category-pages.txt")
    cat = [ln.split()[1] for ln in open(lst, encoding="utf-8") if ln.strip()] if os.path.exists(lst) else []
    return OLD_PAGES + cat


def existing_ids():
    ids = set()
    for p in glob.glob(os.path.join(ER, "data", "shop-frames*", "eyebuydirect", "*", "sizes.json")):
        ids.add(str(json.load(open(p, encoding="utf-8")).get("product_id")))
    return ids


def why_out(r, old, old_models, seen_models):
    attrs = set(r.get("product_attrs") or [])
    col = str(r.get("product_color_english") or r.get("product_color") or "").lower()
    if r.get("product_type") != "eyeglasses":
        return "R2.1 not eyeglasses"
    if "full-rim" not in attrs:
        return "R2.2 not full-rim"
    if not (attrs & MAT_IN) or (attrs & MAT_OUT):
        return "R2.4 material"
    if not all(r.get(k) for k in ("product_lens_width", "product_bridge", "product_temple_length")):
        return "R2.6 sizes missing"
    if any(w in col for w in COLOUR_OUT):
        return "R2.3 colour name not solid"
    if str(r.get("product_id")) in old or r.get("model_id") in old_models:
        return "already in the 29 (same product or model)"
    if r.get("model_id") in seen_models:
        return "model already taken (one colour per model)"
    return None


def main():
    old = existing_ids()
    allrecs, seen_pid, missing, per_page = [], set(), [], {}
    for name in pages():
        path = os.path.join(TRY, "work", "pages", "www.eyebuydirect.com", name + ".html")
        if not os.path.exists(path):
            missing.append(name)
            continue
        recs = ebd_products.records(path)
        new = 0
        for r in recs:
            pid = str(r.get("product_id"))
            if pid in seen_pid:
                continue
            seen_pid.add(pid); new += 1
            r["_page"] = name
            allrecs.append(r)
        per_page[name] = {"records": len(recs), "new_unique": new}
    old_models = {r.get("model_id") for r in allrecs if str(r.get("product_id")) in old}
    first_pos = {}
    for i, r in enumerate(allrecs):
        first_pos.setdefault(r.get("model_id"), i)
    allrecs.sort(key=lambda r: (first_pos[r.get("model_id")],
                                0 if "black" in str(r.get("product_color") or "").lower() else 1))
    seen_models, out, dropped = set(), [], {}
    for r in allrecs:
        why = why_out(r, old, old_models, seen_models)
        if why:
            dropped[why] = dropped.get(why, 0) + 1
            continue
        seen_models.add(r.get("model_id"))
        attrs = set(r.get("product_attrs") or [])
        out.append({"product_id": str(r.get("product_id")), "model_id": r.get("model_id"),
                    "name": r.get("product_name"), "colour": r.get("product_color"), "page": r["_page"],
                    "shape": next((s for s in SHAPES if s in attrs), None),
                    "material_attr": sorted(attrs & MAT_IN),
                    "A_DBL_L": [r.get("product_lens_width"), r.get("product_bridge"), r.get("product_temple_length")],
                    "url": "https://www.eyebuydirect.com" + str(r.get("product_url"))})
    res = {"n_candidates": len(out), "records_unique": len(allrecs), "pages_missing": missing,
           "per_page": per_page, "dropped": dropped, "candidates": out}
    json.dump(res, open(os.path.join(ER, "results", "17-study", "s1-ebd-candidates.json"), "w", encoding="utf-8"),
              indent=1)
    shapes, cols = {}, {}
    for c in out:
        shapes[c["shape"]] = shapes.get(c["shape"], 0) + 1
        k = "black" if "black" in str(c["colour"]).lower() else "other"
        cols[k] = cols.get(k, 0) + 1
    print("unique records", len(allrecs), "candidates", len(out), "shapes", shapes, "colour", cols)
    print("dropped", dropped)
    print("pages missing", len(missing))


if __name__ == "__main__":
    main()
