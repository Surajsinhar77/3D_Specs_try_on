"""Part 8 look, build v1 (research/20-look.md section 8, after review 1). No names or hand lists in code.
Inputs: results/13-front/front-29.json (the 29 and their order), data/shop-frames*/.../sizes.json (seller fields),
results/20-look/look-observed-29.json (dated full-size by-eye data), results/20-look/render-presets.json (RENDER
CHOICES), results/20-look/exp/exp_colour_counter.json (decides that photo colour is not measured).
Output: results/20-look/look-29.json (schema look-v1).
Rules:
- seller fields copied verbatim; the word "Matte" in the colour name = SELLER DESCRIPTION (seller_finish_word).
- observed fields only from look-observed-29.json; a frame missing there gets "unverified" / "not observed".
- finish: seller word and observation agree -> "seller-stated + photo-observed"; only one -> that one; they
  disagree -> "conflict"; neither (or "unclear" alone) -> "unknown".
- colour_conflict: the seller colour name's family vs the observed front colour (by keyword: black, grey, navy /
  blue, burgundy / red); written, never decided silently.
- photo_colour_estimate: "not measured" while exp_colour_counter.json says CT2 failed; the build STOPs if it passes
  (section 8 must be revised first).
- render (RENDER CHOICE, a separate section): AMENDMENT written before the run (2026-12-16): the render base colour
  of the front follows the OBSERVED front colour (a full-size look), not the seller name, so a recorded conflict
  (e.g. seller "Black", seen charcoal) does not render a colour known to be wrong; the source is written. Temples:
  a patterned temple gets the flat placeholder (texture pending); else the front's colour. Metallic 1 only for
  observed metal parts; roughness from the finish class; the lens is an ASSUMED RENDER CONFIGURATION."""
import json, pathlib, re

ROOT = pathlib.Path(__file__).resolve().parents[2]
V = lambda v, u, s: {"value": v, "unit": u, "source": s}
FRONT = json.loads((ROOT / "results/13-front/front-29.json").read_text(encoding="utf-8"))["records"]
OBS = json.loads((ROOT / "results/20-look/look-observed-29.json").read_text(encoding="utf-8"))["by_product_id"]
PRE = json.loads((ROOT / "results/20-look/render-presets.json").read_text(encoding="utf-8"))
if json.loads((ROOT / "results/20-look/exp/exp_colour_counter.json").read_text(encoding="utf-8"))["CT2"]["pass"]:
    raise SystemExit("STOP: the colour counter test passes; section 8 must be revised before photo colour is used")
SIZES = {}
for sz in (ROOT / "data").glob("shop-frames*/*/*/sizes.json"):
    j = json.loads(sz.read_text(encoding="utf-8")); SIZES[j["product_name"]] = j
FAM = [("charcoal grey", r"charcoal|gr[ae]y"), ("black", r"black"), ("navy", r"navy|blue"), ("burgundy", r"burgundy|red")]
OBS_SRC = "BY EYE, full size (results/20-look/look-observed-29.json, 2026-12-16)"


def family(text):
    t = (text or "").lower()
    return next((f for f, p in FAM if re.search(p, t)), "unknown")


def material(s):
    return (s.get("page_text_lines") or {}).get("Material") or (s.get("frame_design_as_written") or {}).get("Material")


recs = []
for f in FRONT:
    s = SIZES[f["spec"]]; pid = str(s["product_id"]); o = OBS.get(pid)
    colour = s.get("colour"); matte_word = "Matte" if re.search(r"(?i)\bmatte\b", colour or "") else None
    if o:
        obs = {"front_colour": V(o["front_colour"], None, OBS_SRC), "finish": V(o["finish"], None, OBS_SRC),
               "opacity": V(o["opacity"], None, OBS_SRC), "pattern": V(o["pattern"] or "none observed", None, OBS_SRC),
               "visible_metal": V(o["visible_metal"] or "none observed", None, OBS_SRC + "; rivets, screws, decor: part 9")}
        if o.get("note"):
            obs["note"] = o["note"]
    else:
        obs = {k: V("unverified", None, "no full-size look recorded") for k in ("front_colour", "finish", "opacity", "pattern", "visible_metal")}
    seen = o["finish"] if o else None
    if matte_word and seen in ("matte",):
        fin = V("matte", None, "seller-stated + photo-observed (agree)")
    elif matte_word and seen == "glossy":
        fin = V("conflict", None, "seller word 'Matte' vs photo-observed glossy (written, not decided)")
    elif matte_word:
        fin = V("matte", None, "seller-stated only (no clear observation)")
    elif seen in ("matte", "glossy"):
        fin = V(seen, None, "photo-observed (by eye, full size)")
    else:
        fin = V("unknown", None, "no seller word; observation " + (seen or "missing"))
    sf, of = family(colour), family(o["front_colour"]) if o else "unknown"
    conflict = V("conflict" if (o and sf != of) else "none", None,
                 f"seller colour name family '{sf}' vs observed front colour '{of}'" + (" (written, not decided)" if o and sf != of else ""))
    # render (RENDER CHOICE)
    rough = PRE["roughness_by_finish"].get(fin["value"], PRE["roughness_by_finish"]["unclear"])
    base_fam = of if of in PRE["base_colour_by_family"] else sf
    front_r = {"base_colour": PRE["base_colour_by_family"].get(base_fam), "base_colour_source": (
               "observed front colour (full-size look)" if base_fam == of else "seller colour name family"),
               "metallic": 0, "roughness": rough}
    pat = (o or {}).get("pattern") or {}
    temples_r = ({"base_colour": PRE["patterned_part_placeholder"]["base_colour"], "base_colour_source":
                  "flat placeholder for a patterned temple (texture pending)", "metallic": 0, "roughness": rough}
                 if (o or {}).get("temples_colour") == "patterned" else dict(front_r, base_colour_source="same as the front"))
    # the render is opaque (glTF default); an observation other than "opaque" is written beside it, not hidden
    front_r["alpha_mode"] = "OPAQUE" + ("" if (o or {}).get("opacity") == "opaque" else " (observed opacity: "
                                        + ((o or {}).get("opacity") or "unverified") + "; rendered opaque by choice)")
    metals = []
    for m in (o or {}).get("visible_metal") or []:
        word = "gold" if "gold" in m else "silver"
        metals.append({"part": m, "base_colour": PRE["metal_by_colour_word"][word]["base_colour"], "metallic": 1,
                       "roughness": PRE["metal_by_colour_word"][word]["roughness"]})
    recs.append({
        "spec": f["spec"], "product_id": pid, "shop": f["shop"], "use": "INTERNAL R&D ONLY", "schema_note": "look-v1",
        "seller": {"composition": V(material(s), None, "SELLER (material as written)"),
                   "colour_name": V(colour, None, "SELLER (as written; may name an inner layer of a two-tone frame)"),
                   "finish_word": V(matte_word or "none", None, "SELLER DESCRIPTION (word in the colour name), not a measured finish")},
        "observed": obs, "finish": fin, "colour_conflict": conflict,
        "photo_colour_estimate": V("not measured", None, "NOT MEASURED (automatic colour failed the held-out test: "
                                   "exp_colour_counter.json CT2, 51 % on non-black; no colour reference in shop photos)"),
        "render": {"label": "RENDER CHOICE (results/20-look/render-presets.json; not a property of the frame)",
                   "front": front_r, "temples": temples_r, "metal_parts": metals,
                   "lens": dict(PRE["lens"])}})

out = ROOT / "results/20-look/look-29.json"
out.write_text(json.dumps({"schema": "look-v1", "count": len(recs), "rules": "research/20-look.md 8-9; build_look.py docstring",
                           "pending": "per-part photo colour (needs a checked segmentation and a colour reference), textures for patterned / two-tone parts, automatic finish",
                           "records": recs}, indent=1), encoding="utf-8")
for r in recs:
    print(f'{r["spec"][-14:]:14s} finish {r["finish"]["value"]:8s} ({r["finish"]["source"][:30]}) | conflict {r["colour_conflict"]["value"]:8s} | metals {len(r["render"]["metal_parts"])} | temples {r["render"]["temples"]["base_colour_source"][:12]}')
