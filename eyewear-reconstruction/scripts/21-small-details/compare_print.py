"""Part 9 data check, step 4 (2026-12-17): compare the BY-EYE reading of the temple print
(results/21-small-details/temple-print-observed.json) with the seller size string in sizes.json, by numbers only
(the print may write "54□19 140" where the seller writes "54□19-140"). The reading and the seller page come from the
same shop, so agreement is a consistency check of the listing against the frame's own marking, not an independent
measurement. Writes results/21-small-details/print_vs_seller.json."""
import collections, json, pathlib, re

ROOT = pathlib.Path(__file__).resolve().parents[2]
obs = json.loads((ROOT / "results/21-small-details/temple-print-observed.json").read_text(encoding="utf-8"))["by_product_id"]
sizes = {}
for sz in (ROOT / "data").glob("shop-frames*/*/*/sizes.json"):
    j = json.loads(sz.read_text(encoding="utf-8")); sizes[str(j["product_id"])] = j
nums = lambda t: [int(x) for x in re.findall(r"\d+", t or "")]
rows = []
for pid, o in obs.items():
    s = sizes[pid]; seller = nums(s.get("size_string"))
    printed = None
    if o["print"]:
        m = re.search(r"(\d+)\s*□\s*(\d+)[\s-]+(\d+)", o["print"])
        printed = [int(g) for g in m.groups()] if m else None
    rows.append({"product_id": pid, "spec": s["product_name"], "shop": s["shop"], "seller": seller, "printed": printed,
                 "result": "no readable print" if printed is None else ("match" if printed == seller else "MISMATCH")})
res = {"date": "2026-12-17", "counts": dict(collections.Counter((r["shop"], r["result"]) for r in rows).items()), "rows": rows}
res["counts"] = {f"{a} | {b}": n for (a, b), n in res["counts"].items()}
(ROOT / "results/21-small-details/print_vs_seller.json").write_text(json.dumps(res, indent=1), encoding="utf-8")
print(json.dumps(res["counts"], indent=1))
for r in rows:
    if r["result"] == "MISMATCH":
        print("MISMATCH", r)
