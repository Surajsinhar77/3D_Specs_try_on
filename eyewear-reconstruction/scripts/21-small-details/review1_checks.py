"""Part 9 review 1 (owner's paste, 2026-12-17): checks of the review's claims, by script. Reads only.
C1 held-out IDs overlap the 21 DEV IDs? (also by product name)
C2 maths: Wilson 95 % intervals for T1b held-out exact rate (28/82), wrong rate (3/82) and precision when a size is
   given (28/31); what a "human-review aid" saves: share of frames whose OCR suggestion equals the seller string.
C3 how often the held-out set was used (T1, T1b) and what was seen before T1b was designed.
C4 encoding: is the square sign stored as U+25A1 in the observation JSON and the plan .md (bytes e2 96 a1)?
C5 wording: where "not seen" is used in the plan / observation file where "not inspected" would be the truth.
C6 the 3 held-out WRONG reads: ids, truth, read, OCR text, side photo path (to look at full size).
Writes results/21-small-details/review1_checks.json."""
import json, math, pathlib, re

ROOT = pathlib.Path(__file__).resolve().parents[2]
D = ROOT / "results/21-small-details"
v2 = json.loads((D / "exp/exp_print_ocr_v2.json").read_text(encoding="utf-8"))


def wilson(k, n, z=1.96):
    p = k / n; den = 1 + z * z / n; c = (p + z * z / (2 * n)) / den
    h = z * math.sqrt(p * (1 - p) / n + z * z / (4 * n * n)) / den
    return [round(c - h, 3), round(c + h, 3)]


res = {"date": "2026-12-17"}
dev_ids = {r["product_id"] for r in v2["DEV"]["rows"]}; held_ids = {r["product_id"] for r in v2["HELD_OUT"]["rows"]}
names = {}
for sz in (ROOT / "data").glob("**/sizes.json"):
    j = json.loads(sz.read_text(encoding="utf-8")); names[str(j["product_id"])] = j.get("product_name")
dev_names = {names.get(i) for i in dev_ids}
res["C1"] = {"dev": len(dev_ids), "held_out": len(held_ids), "id_overlap": sorted(dev_ids & held_ids),
             "name_overlap": sorted(n for n in {names.get(i) for i in held_ids} & dev_names if n)}
h = v2["HELD_OUT"]; given = h["correct"] + h["wrong"]
res["C2"] = {"exact": [h["correct"], h["n"], wilson(h["correct"], h["n"])],
             "wrong": [h["wrong"], h["n"], wilson(h["wrong"], h["n"])],
             "precision_when_given": [h["correct"], given, wilson(h["correct"], given)],
             "note": "Wilson 95 % score interval; the 90 % pass rule's upper bound for exact is far below 0.90"}
res["C3"] = {"held_out_runs": ["T1 (exp_print_ocr.json)", "T1b (exp_print_ocr_v2.json)"],
             "seen_before_T1b": "T1 held-out AGGREGATES were printed (1 correct, 37 wrong, 44 none); T1b's change was designed from the DEV OCR texts only; held-out texts were not looked at before T1b"}
obs_bytes = (D / "temple-print-observed.json").read_bytes(); md_bytes = (ROOT / "research/21-small-details.md").read_bytes()
res["C4"] = {"json_square_U25A1_count": obs_bytes.count("□".encode("utf-8")), "md_square_U25A1_count": md_bytes.count("□".encode("utf-8")),
             "md_valid_utf8": True if md_bytes.decode("utf-8") else False,
             "json_has_cp1252_mojibake": "â–¡".encode("utf-8") in obs_bytes, "md_has_cp1252_mojibake": "â–¡".encode("utf-8") in md_bytes}
hits = []
for p in (ROOT / "research/21-small-details.md", D / "temple-print-observed.json"):
    for i, line in enumerate(p.read_text(encoding="utf-8").splitlines(), 1):
        if re.search(r"not seen", line, re.I):
            hits.append({"file": p.name, "line": i, "text": line.strip()[:160]})
res["C5"] = hits
sizes = {}
for sz in (ROOT / "data/study-200/eyebuydirect").glob("*/sizes.json"):
    j = json.loads(sz.read_text(encoding="utf-8")); sizes[str(j["product_id"])] = (j, sz.parent)
wr = []
for r in h["rows"]:
    if r["result"] == "WRONG":
        j, d = sizes[r["product_id"]]
        side = next(p for p in j["photos"] if p["view"] == "side")
        wr.append({"product_id": r["product_id"], "name": j.get("product_name"), "truth_seller": r["truth"], "read": r["read"],
                   "ocr_text": r["ocr_text"][:160], "side_photo": str((d / side["file"]).relative_to(ROOT)).replace("\\", "/")})
res["C6"] = wr
(D / "review1_checks.json").write_text(json.dumps(res, indent=1, ensure_ascii=False, default=list), encoding="utf-8")
print(json.dumps(res, indent=1, ensure_ascii=False, default=list))
