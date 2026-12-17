"""Study 17, S2 (Zenni): choose one colour per rendered product page by R2 + C7, then run the EXISTING
scripts/06b-shop/zenni_collect.py (unchanged) for that SKU to make the draft record and download job.

Usage: python s2_select_zenni.py [MAX]     (MAX frames to accept, default 100)
Reads: results/17-study/s1-zenni-bases.json (order), try-ON/work/pages/www.zennioptical.com/s17-zenni-p-<base>.html/.txt
Writes: results/17-study/s2-zenni-select.json; data/study-200/zenni/zenni-<sku>/ (empty frame folder);
        work/17-study/zenni-meta/<sku>.json, work/17-study/zenni-job/<sku>.json (from zenni_collect.py).
Rule:
  R2.1/2.2/2.4 from page text lines "Rim", "Material" (as written): Rim must be "Full Rim"; Material must not
       contain metal / titanium / stainless / mixed (TR and acetate and plastic pass)
  R2.6 page text has Lens Width, Bridge width, Temple Length
  R2.3 / C7: variants from the page's JSON-LD ProductGroup in their listed order; first variant whose colour
       contains "black"; else first whose colour name passes COLOUR_OUT; opacity judged later by looking
  R2.7 at least 2 frame-alone images in the job (zenni_collect.py removes person images by file name)
  Variant size check: all JSON-LD variants must share width and height (else recorded, frame skipped:
  the page text sizes might belong to another variant).
"""
import json
import os
import re
import subprocess
import sys

ER = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
TRY = os.path.dirname(ER)
PAGES = os.path.join(TRY, "work", "pages", "www.zennioptical.com")
COLOUR_OUT = ("clear", "crystal", "translucent", "transparent", "tortoise", "havana", "floral", "striped",
              "stripe", "pattern", "marble", "gold", "silver", "gradient", "/", "&", " and ", "multi")
MAT_OUT = ("metal", "titanium", "stainless", "mixed", "alloy")


def jsonld_group(html):
    for m in re.finditer(r'<script[^>]*application/ld\+json[^>]*>(.*?)</script>', html, re.S):
        try:
            d = json.loads(m.group(1))
        except Exception:
            continue
        if isinstance(d, dict) and d.get("@type") == "ProductGroup":
            return d
    return None


def line(txt, key):
    m = re.search(r"^" + key + r"(.+)$", txt, re.M)
    return m.group(1).strip() if m else None


def main():
    mx = int(sys.argv[1]) if len(sys.argv) > 1 else 100
    bases = json.load(open(os.path.join(ER, "results", "17-study", "s1-zenni-bases.json"), encoding="utf-8"))["bases"]
    rows, accepted = [], 0
    for b in bases:
        row = {"base": b["base"], "slug": b["slug"]}
        page = os.path.join(PAGES, f"s17-zenni-p-{b['base']}.html")
        if not os.path.exists(page):
            row["result"] = "page not rendered"; rows.append(row); continue
        if accepted >= mx:
            row["result"] = "quota reached"; rows.append(row); continue
        html = open(page, encoding="utf-8", errors="replace").read()
        txt = open(page[:-5] + ".txt", encoding="utf-8", errors="replace").read()
        rim, mat = line(txt, "Rim"), line(txt, "Material")
        row.update({"rim": rim, "material": mat})
        g = jsonld_group(html)
        why = None
        if not rim or rim.lower().replace("-", " ") != "full rim":
            why = "R2.2 rim not full"
        elif not mat or any(w in mat.lower() for w in MAT_OUT):
            why = "R2.4 material"
        elif not all(line(txt, k) for k in ("Lens Width", "Bridge width", "Temple Length")):
            why = "R2.6 sizes missing"
        elif g is None or not g.get("hasVariant"):
            why = "no JSON-LD variants"
        if why is None:
            vs = g["hasVariant"]
            dims = {(json.dumps(v.get("width")), json.dumps(v.get("height"))) for v in vs}
            if len(dims) > 1:
                why = "variants differ in size"
        if why is None:
            ok = [v for v in vs if not any(w in str(v.get("color", "")).lower() for w in COLOUR_OUT)]
            black = [v for v in ok if "black" in str(v.get("color", "")).lower()]
            pick = (black or ok or [None])[0]
            if pick is None:
                why = "R2.3 no solid colour name"
        if why:
            row["result"] = why; rows.append(row); continue
        sku = str(pick["sku"]); row.update({"sku": sku, "colour": pick.get("color"),
                                            "variants": [(v.get("sku"), v.get("color")) for v in vs]})
        fdir = os.path.join(ER, "data", "study-200", "zenni", f"zenni-{sku}")
        meta = os.path.join(ER, "work", "17-study", "zenni-meta", f"{sku}.json")
        job = os.path.join(ER, "work", "17-study", "zenni-job", f"{sku}.json")
        for d in (fdir, os.path.dirname(meta), os.path.dirname(job)):
            os.makedirs(d, exist_ok=True)
        r = subprocess.run([r"C:\Python313\python.exe", "-I", os.path.join(ER, "scripts", "06b-shop", "zenni_collect.py"),
                            page, sku, fdir, meta, job], capture_output=True, text=True, encoding="utf-8", errors="replace")
        if r.returncode != 0:
            row["result"] = "zenni_collect failed: " + r.stderr[-300:]; rows.append(row); continue
        jj = json.load(open(job, encoding="utf-8"))
        n_img = len(jj) if isinstance(jj, list) else len(jj.get("files", jj.get("items", [])))
        row["images_in_job"] = n_img
        if n_img < 2:
            row["result"] = "R2.7 fewer than 2 frame images"; rows.append(row); continue
        row["result"] = "accepted"; accepted += 1; rows.append(row)
    summ = {}
    for r in rows:
        k = r["result"] if not r["result"].startswith("zenni_collect") else "zenni_collect failed"
        summ[k] = summ.get(k, 0) + 1
    json.dump({"accepted": accepted, "summary": summ, "rows": rows},
              open(os.path.join(ER, "results", "17-study", "s2-zenni-select.json"), "w", encoding="utf-8"), indent=1)
    print("accepted", accepted, summ)


if __name__ == "__main__":
    main()
