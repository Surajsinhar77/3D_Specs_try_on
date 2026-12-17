"""Part 9 small details (logos, screws): data check BEFORE any plan says "can" (2026-12-17). Reads only.
For the 29 frames: which views exist and at what pixel size; what the sellers write about logos, screws, rivets,
pins, engraving, hinges; what the earlier by-eye notes and parts already say (hinge mounting_style, look notes).
Writes results/21-small-details/data_check.json. Words are searched case-insensitively; a page-copy hit may be site
text (menus, other products), so page counts are reported separately and never used as a frame property."""
import collections, json, pathlib, re

ROOT = pathlib.Path(__file__).resolve().parents[2]
WORDS = r"logo|brand mark|emblem|engrav|rivet|screw|pin\b|stud|spring hinge|flex hinge|inlay|embellish|printed|monogram"
front = json.loads((ROOT / "results/13-front/front-29.json").read_text(encoding="utf-8"))["records"]
hinge = {r["spec"]: r for r in json.loads((ROOT / "results/14-hinge/hinge-29.json").read_text(encoding="utf-8"))["records"]}
look_obs = json.loads((ROOT / "results/20-look/look-observed-29.json").read_text(encoding="utf-8"))["by_product_id"]
sizes = {}
for sz in (ROOT / "data").glob("shop-frames*/*/*/sizes.json"):
    j = json.loads(sz.read_text(encoding="utf-8")); sizes[j["product_name"]] = j
rows, views_all, px_by_shop_view = [], collections.Counter(), collections.defaultdict(set)
for f in front:
    s = sizes[f["spec"]]; h = hinge[f["spec"]]
    views = [(p["view"], p.get("pixels")) for p in s.get("photos") or []]
    for v, px in views:
        views_all[(s["shop"], v)] += 1; px_by_shop_view[(s["shop"], v)].add(px)
    seller_text = json.dumps({k: s.get(k) for k in ("page_text_lines", "frame_design_as_written", "attrs_from_page_json",
                                                    "listed_sizes_mm", "listed_sizes_as_written")})
    seen = " | ".join(sorted({p.get("seen", "") for p in s.get("photos") or []}))
    page = pathlib.Path(s["page_copy"]) if s.get("page_copy") else None
    page_hits = collections.Counter(m.lower() for m in re.findall(WORDS, page.read_text(encoding="utf-8", errors="replace"), re.I)) if page and page.exists() else None
    o = look_obs.get(str(s["product_id"]), {})
    rows.append({"spec": f["spec"], "product_id": s["product_id"], "shop": s["shop"],
                 "views": views,
                 "seller_fields_words": sorted(set(m.lower() for m in re.findall(WORDS, seller_text, re.I))),
                 "seen_notes_words": sorted(set(m.lower() for m in re.findall(WORDS + r"|dot|text|letter", seen, re.I))),
                 "seen_notes": seen,
                 "page_copy_exists": bool(page and page.exists()), "page_copy_word_hits": dict(page_hits) if page_hits else page_hits,
                 "hinge_type": h["hinge_type"]["value"], "hinge_mounting_style": h["mounting_style"]["value"],
                 "look_note": o.get("note"), "look_visible_metal": o.get("visible_metal")})
res = {"date": "2026-12-17", "rules": "scripts/21-small-details/data_check.py docstring",
       "views_by_shop": {f"{a} | {b}": n for (a, b), n in sorted(views_all.items())},
       "pixels_by_shop_view": {f"{a} | {b}": sorted(p for p in v if p) for (a, b), v in sorted(px_by_shop_view.items())},
       "frames_with_seller_field_words": {r["spec"]: r["seller_fields_words"] for r in rows if r["seller_fields_words"]},
       "frames_with_seen_note_words": {r["spec"]: r["seen_notes_words"] for r in rows if r["seen_notes_words"]},
       "page_copies_found": sum(r["page_copy_exists"] for r in rows),
       "page_word_frames": dict(collections.Counter(w for r in rows if r["page_copy_word_hits"] for w in r["page_copy_word_hits"])),
       "hinge_mounting_style": dict(collections.Counter(r["hinge_mounting_style"] for r in rows)),
       "hinge_type": dict(collections.Counter(r["hinge_type"] for r in rows)),
       "rows": rows}
out = ROOT / "results/21-small-details/data_check.json"; out.parent.mkdir(parents=True, exist_ok=True)
out.write_text(json.dumps(res, indent=1), encoding="utf-8")
print(json.dumps({k: v for k, v in res.items() if k != "rows"}, indent=1))
