"""Part 10: every number written in 22-final-check.md section 9, counted from final-29.json (mistake 45). Writes
results/22-final-check/final_counts.json."""
import collections, json, pathlib

ROOT = pathlib.Path(__file__).resolve().parents[2]
d = json.loads((ROOT / "results/22-final-check/final-29.json").read_text(encoding="utf-8")); R = d["records"]
C = lambda it: dict(collections.Counter(it))
chk = [x for x in R if x["weight_diagnostic"]["status"].startswith("checked")]
out = {
    "records": len(R),
    "identity_pass": sum(x["consistency"]["identity_one_to_one"]["result"] == "pass" for x in R),
    "cross_pass": sum(x["consistency"]["cross_part_tests"]["result"] == "pass" for x in R),
    "weight_status": C(x["weight_diagnostic"]["status"].split(" (")[0] for x in R),
    "not_checkable_reasons": C(" + ".join(x["weight_diagnostic"]["reasons"]) for x in R if x["weight_diagnostic"]["status"] == "not checkable"),
    "not_checkable_by_shop": C(x["identity"]["shop"] for x in R if x["weight_diagnostic"]["status"] == "not checkable"),
    "review_flags": [x["identity"]["name"] for x in chk if x["weight_diagnostic"]["flag"] == "review"],
    "inside_partial_interval": [x["identity"]["name"] for x in chk if x["weight_diagnostic"]["seller_inside_partial_interval"]],
    "residual_pct_range": [min(x["weight_diagnostic"]["residual_pct"] for x in chk), max(x["weight_diagnostic"]["residual_pct"] for x in chk)],
    "label_totals_all_frames": dict(sum((collections.Counter(x["label_summary"]["counts"]) for x in R), collections.Counter()).most_common()),
    "fields_per_frame": C(x["label_summary"]["total"] for x in R),
    "guess_or_prior_per_frame": {x["identity"]["name"]: x["label_summary"]["counts"].get("GUESS OR PRIOR", 0) for x in R},
    "seller_per_frame_range": [min(x["label_summary"]["counts"].get("SELLER", 0) for x in R), max(x["label_summary"]["counts"].get("SELLER", 0) for x in R)],
    "part_status": {k: v["status"] for k, v in R[0]["part_status"].items()},
}
g = list(out["guess_or_prior_per_frame"].values()); out["guess_or_prior_range"] = [min(g), max(g)]
(ROOT / "results/22-final-check/final_counts.json").write_text(json.dumps(out, indent=1, ensure_ascii=False), encoding="utf-8")
print(json.dumps({k: v for k, v in out.items() if k != "guess_or_prior_per_frame"}, indent=1, ensure_ascii=True))
