"""Study 17, S2 (EyeBuyDirect).

Usage:
  python s2_select_ebd.py pages K     -> work/17-study/s2-ebd-product-pages.txt: product pages of the first K candidates
                                         of results/17-study/s1-ebd-candidates.json, in candidate order (URL NAME)
  python s2_select_ebd.py collect MAX -> for each rendered page in candidate order: run the EXISTING
                                         scripts/06b-shop/ebd_collect.py (unchanged) -> work/17-study/ebd-meta/<id>.json,
                                         work/17-study/ebd-job/<id>.json; accept until MAX frames.
Checks on the product page record (the listing record lacks lens height and weight: checked 2026-12-16,
listing "BNone", no product_weight):
  R2 again on the product page's own attrs (full-rim; acetate/plastic/tr90; no metal/titanium/mixed);
  R2.7 at least 2 frame-alone images (ebd_collect.py takes only product_images.frame; model photos never taken).
Material for the study is read from attrs_from_page_json, NOT page_text_lines["Material"] (that one is the
first "Material:" line of the page text, which on listing pages belongs to another product: 06b finding).
Writes results/17-study/s2-ebd-select.json.
"""
import json
import os
import subprocess
import sys

ER = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
TRY = os.path.dirname(ER)
PAGES = os.path.join(TRY, "work", "pages", "www.eyebuydirect.com")
MAT_IN = {"acetate", "plastic", "tr90"}
MAT_OUT = {"metal", "titanium", "mixed"}


def cands():
    return json.load(open(os.path.join(ER, "results", "17-study", "s1-ebd-candidates.json"), encoding="utf-8"))["candidates"]


def main():
    mode, n = sys.argv[1], int(sys.argv[2])
    if mode == "pages":
        with open(os.path.join(ER, "work", "17-study", "s2-ebd-product-pages.txt"), "w", encoding="utf-8") as f:
            for c in cands()[:n]:
                f.write(f"{c['url']} s17-ebd-p-{c['product_id']}\n")
        print("pages listed", min(n, len(cands())))
        return
    rows, accepted = [], 0
    for c in cands():
        pid = c["product_id"]; row = {"product_id": pid, "name": c["name"], "colour": c["colour"]}
        page = os.path.join(PAGES, f"s17-ebd-p-{pid}.html")
        if not os.path.exists(page):
            row["result"] = "page not rendered"; rows.append(row); continue
        if accepted >= n:
            row["result"] = "quota reached"; rows.append(row); continue
        fdir = os.path.join(ER, "data", "study-200", "eyebuydirect", f"ebd-{pid}")
        meta = os.path.join(ER, "work", "17-study", "ebd-meta", f"{pid}.json")
        job = os.path.join(ER, "work", "17-study", "ebd-job", f"{pid}.json")
        for d in (fdir, os.path.dirname(meta), os.path.dirname(job)):
            os.makedirs(d, exist_ok=True)
        r = subprocess.run([r"C:\Python313\python.exe", "-I", os.path.join(ER, "scripts", "06b-shop", "ebd_collect.py"),
                            page, pid, fdir, meta, job], capture_output=True, text=True, encoding="utf-8", errors="replace")
        if r.returncode != 0:
            row["result"] = "ebd_collect failed: " + (r.stderr or r.stdout)[-200:]; rows.append(row)
            if not os.listdir(fdir):
                os.rmdir(fdir)
            continue
        m = json.load(open(meta, encoding="utf-8"))
        attrs = set(m.get("attrs_from_page_json") or [])
        row.update({"weight": m["listed_sizes_mm"].get("Weight (g)"), "B": m["listed_sizes_mm"].get("Lens Height"),
                    "images": len(m.get("images", [])), "material_attr": sorted(attrs & MAT_IN)})
        why = None
        if "full-rim" not in attrs:
            why = "R2.2 not full-rim (product page)"
        elif not (attrs & MAT_IN) or (attrs & MAT_OUT):
            why = "R2.4 material (product page)"
        elif row["images"] < 2:
            why = "R2.7 fewer than 2 frame images"
        if why:
            row["result"] = why; rows.append(row)
            if not os.listdir(fdir):
                os.rmdir(fdir)
            continue
        row["result"] = "accepted"; accepted += 1; rows.append(row)
    summ = {}
    for r in rows:
        k = r["result"].split(":")[0]
        summ[k] = summ.get(k, 0) + 1
    json.dump({"accepted": accepted, "summary": summ, "rows": rows},
              open(os.path.join(ER, "results", "17-study", "s2-ebd-select.json"), "w", encoding="utf-8"), indent=1)
    print("accepted", accepted, summ)


if __name__ == "__main__":
    main()
