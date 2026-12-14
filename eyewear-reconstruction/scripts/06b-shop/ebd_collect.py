"""Make the draft record and the download job for one EyeBuyDirect frame.

Usage:
    C:\\Python313\\python.exe -I ebd_collect.py SAVED.html PRODUCT_ID FRAME_DIR OUT_META.json OUT_JOB.json

Reads the saved rendered product page (and its .txt twin), takes the product record with that id,
and writes:
  - OUT_META.json: shop, name, colour, URL, listed sizes (the page's own labels), the page's
    text lines for Size/Color/Weight/Material/Shape/Rim, and the frame-alone image URLs
    ("product_images.frame" only; the "model" images show people and are never taken).
  - OUT_JOB.json: the download job for dl_images.py (dest inside FRAME_DIR).
"""
import json
import os
import re
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from ebd_products import records  # noqa: E402


def main():
    page, pid, frame_dir, out_meta, out_job = sys.argv[1:6]
    rec = None
    for r in records(page):
        if str(r.get("product_id")) == pid:
            rec = r
            break
    if rec is None:
        sys.exit(f"product {pid} not found in {page}")
    txt = open(os.path.splitext(page)[0] + ".txt", encoding="utf-8", errors="replace").read()
    lines = {}
    for key in ("Size", "Color", "Weight", "Material", "Shape", "Rim"):
        m = re.search(r"^" + key + r":(.+)$", txt, re.M)
        if m:
            lines[key] = m.group(1).strip()
    imgs = rec.get("product_images", {}).get("frame", [])
    url = "https://www.eyebuydirect.com" + rec.get("product_url", "")
    listed = {
        "Lens Width": rec.get("product_lens_width"),
        "Bridge Width": rec.get("product_bridge"),
        "Arm Width (temple length; EyeBuyDirect's own label)": rec.get("product_temple_length"),
        "Lens Height": rec.get("product_lens_height"),
        "Total Width": rec.get("product_total_width"),
        "Weight (g)": rec.get("product_weight"),
    }
    meta = {
        "shop": "EyeBuyDirect",
        "product_name": rec.get("product_name"),
        "product_id": pid,
        "colour": rec.get("product_color"),
        "product_url": url,
        "page_copy": page,
        "listed_sizes_mm": listed,
        "page_text_lines": lines,
        "size_string": (f'{rec.get("product_lens_width")}\u25a1{rec.get("product_bridge")}-'
                        f'{rec.get("product_temple_length")}'),
        "attrs_from_page_json": rec.get("product_attrs"),
        "images": [],
    }
    job = []
    for u in imgs:
        name = u.rsplit("/", 1)[-1]
        meta["images"].append({"url": u, "file": name})
        job.append({"url": u, "dest": os.path.join(frame_dir, name)})
    with open(out_meta, "w", encoding="utf-8") as f:
        json.dump(meta, f, indent=1, ensure_ascii=False)
    with open(out_job, "w", encoding="utf-8") as f:
        json.dump(job, f, indent=1)
    print(f"{pid} {meta['product_name']} {meta['colour']} {meta['size_string'].replace(chr(0x25a1), '[]')} imgs={len(imgs)} {lines}")


if __name__ == "__main__":
    main()
