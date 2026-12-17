"""Part 8 evidence register counts (2026-12-17): every number written in 20-look.md section 10 is counted here from the
result files, never typed from memory (mistake 45). Writes results/20-look/evidence/register_counts.json."""
import collections, json, pathlib

ROOT = pathlib.Path(__file__).resolve().parents[2]
L = ROOT / "results/20-look"
rd = lambda p: json.loads(p.read_text(encoding="utf-8"))
C = lambda it: dict(collections.Counter(it))
R = rd(L / "look-29.json")["records"]
O = rd(L / "look-observed-29.json")["by_product_id"]
feas = rd(L / "exp/exp_feasibility.json"); cc = rd(L / "exp/exp_colour_counter.json")
name = {x["product_id"]: x["spec"] for x in R}
out = {
    "records": len(R), "observed_records": len(O),
    "seller_composition": C(x["seller"]["composition"]["value"] for x in R),
    "seller_colour_name": C(x["seller"]["colour_name"]["value"] for x in R),
    "seller_finish_word": C(x["seller"]["finish_word"]["value"] for x in R),
    "observed_front_colour": C(x["observed"]["front_colour"]["value"] for x in R),
    "observed_finish": C(x["observed"]["finish"]["value"] for x in R),
    "observed_opacity": C(x["observed"]["opacity"]["value"] for x in R),
    "opacity_not_opaque": [x["spec"] for x in R if x["observed"]["opacity"]["value"] != "opaque"],
    "patterned": {x["spec"]: x["observed"]["pattern"]["value"] for x in R if x["observed"]["pattern"]["value"] != "none observed"},
    "temples_colour_field": {name[k]: v["temples_colour"] for k, v in O.items() if "temples_colour" in v},
    "metal_frames": sum(1 for x in R if isinstance(x["observed"]["visible_metal"]["value"], list)),
    "metal_parts": C(m for x in R if isinstance(x["observed"]["visible_metal"]["value"], list) for m in x["observed"]["visible_metal"]["value"]),
    "no_metal": [x["spec"] for x in R if not isinstance(x["observed"]["visible_metal"]["value"], list)],
    "no_metal_shop": C(x["shop"] for x in R if not isinstance(x["observed"]["visible_metal"]["value"], list)),
    "finish": C(x["finish"]["value"] for x in R),
    "finish_source": C(x["finish"]["source"] for x in R),
    "finish_unknown": [x["spec"] for x in R if x["finish"]["value"] == "unknown"],
    "matte_word_frames_observed": {x["spec"]: x["observed"]["finish"]["value"] for x in R if x["seller"]["finish_word"]["value"] == "Matte"},
    "colour_conflict": [x["spec"] for x in R if x["colour_conflict"]["value"] == "conflict"],
    "photo_colour": C(x["photo_colour_estimate"]["value"] for x in R),
    "render_front_source": C(x["render"]["front"]["base_colour_source"] for x in R),
    "render_front_colour": C(str(x["render"]["front"]["base_colour"]) for x in R),
    "render_temples_source": C(x["render"]["temples"]["base_colour_source"] for x in R),
    "render_alpha_not_plain": {x["spec"]: x["render"]["front"]["alpha_mode"] for x in R if x["render"]["front"]["alpha_mode"] != "OPAQUE"},
    "render_metal_words": C(("gold" if "gold" in m["part"] else "silver") + (" (seen dark)" if "dark" in m["part"] else "")
                            for x in R for m in x["render"]["metal_parts"]),
    "render_lens_labels": C(x["render"]["lens"]["label"] for x in R),
    "feasibility_T1": {k: v for k, v in feas["T1"].items() if not isinstance(v, (list, dict))},
    "feasibility_T2": {k: v for k, v in feas["T2"].items() if not isinstance(v, (list, dict))},
    "counter_CT1": {k: v for k, v in cc["CT1"].items() if not isinstance(v, (list, dict))},
    "counter_CT2": {k: v for k, v in cc["CT2"].items() if not isinstance(v, (list, dict))},
    "counter_CT3": {k: v for k, v in cc["CT3"].items() if not isinstance(v, (list, dict))},
}
(L / "evidence/register_counts.json").write_text(json.dumps(out, indent=1), encoding="utf-8")
print(json.dumps(out, indent=1))
