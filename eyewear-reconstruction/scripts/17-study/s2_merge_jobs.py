"""Study 17, S2: merge the per-frame download jobs of ACCEPTED frames into one job for the existing
scripts/06b-shop/dl_images.py (unchanged).

Usage: python s2_merge_jobs.py ebd|zenni     -> work/17-study/<shop>-dl-job.json
Every dest must lie inside data/study-200/ (checked; stop otherwise), so the download cannot write elsewhere.
"""
import json
import os
import sys

ER = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
shop = sys.argv[1]
sel = json.load(open(os.path.join(ER, "results", "17-study", f"s2-{shop}-select.json"), encoding="utf-8"))
key = "product_id" if shop == "ebd" else "sku"
root = os.path.normcase(os.path.join(ER, "data", "study-200"))
merged = []
for r in sel["rows"]:
    if r["result"] != "accepted":
        continue
    job = json.load(open(os.path.join(ER, "work", "17-study", f"{shop}-job", f"{r[key]}.json"), encoding="utf-8"))
    for it in job:
        if not os.path.normcase(os.path.abspath(it["dest"])).startswith(root):
            sys.exit(f"STOP: dest outside data/study-200: {it['dest']}")
        merged.append(it)
out = os.path.join(ER, "work", "17-study", f"{shop}-dl-job.json")
json.dump(merged, open(out, "w", encoding="utf-8"), indent=1)
print("frames", sel["accepted"], "files", len(merged), "->", out)
