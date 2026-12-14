"""Make the draft record and the download job for one Zenni frame.

Usage:
    C:\\Python313\\python.exe -I zenni_collect.py SAVED.html SKU FRAME_DIR OUT_META.json OUT_JOB.json

Reads the saved rendered product page (and its .txt twin). Sizes and design lines are taken from
the page text exactly as written (e.g. "Lens Width53 mm / 2.1 in"). Images: every distinct file
under static.zennioptical.com/production/products/general/ whose name starts with this SKU,
at full size (query string removed). Names are printed so the caller can check them; any name
that suggests a person (model, lifestyle, onface, face, worn) is left out of the job.
"""
import json
import os
import re
import sys

PERSON = ("model", "lifestyle", "onface", "on-face", "face", "worn", "person")


def main():
    page, sku, frame_dir, out_meta, out_job = sys.argv[1:6]
    html = open(page, encoding="utf-8", errors="replace").read()
    html = html.replace("\\u002F", "/").replace("\\/", "/")
    txt = open(os.path.splitext(page)[0] + ".txt", encoding="utf-8", errors="replace").read()
    title = re.search(r"<title>([^<]*)</title>", html)
    listed, design = {}, {}
    for key in ("Size", "Frame Width", "Bridge width", "Lens Width", "Lens Height", "Temple Length"):
        found = [x.strip() for x in re.findall(r"^" + key + r"(.+)$", txt, re.M)]
        if found:
            listed[key] = found[0] if len(set(found)) == 1 else " || ".join(dict.fromkeys(found))
    for key in ("Shape", "Rim", "Material", "Weight"):
        m = re.search(r"^" + key + r"(.+)$", txt, re.M)
        if m:
            design[key] = m.group(1).strip()
    m = re.search(r"^Frame Color:(.+)$", txt, re.M)
    colour = m.group(1).strip() if m else None
    names = []
    for mm in re.finditer(r"production/products/general/"
                          r"[0-9A-Za-z]+/[0-9A-Za-z]+/" + re.escape(sku) + r"[^\"'\s\)\\?&]*", html):
        u = "https://static.zennioptical.com/" + mm.group(0)
        if u not in names:
            names.append(u)
    imgs = [u for u in names if not any(p in u.rsplit("/", 1)[-1].lower() for p in PERSON)]
    left_out = [u for u in names if u not in imgs]

    def num(s):
        m2 = re.match(r"(\d+(?:\.\d+)?)\s*mm", s or "")
        return m2.group(1) if m2 else "?"
    size_string = (f'{num(listed.get("Lens Width"))}\u25a1{num(listed.get("Bridge width"))}-'
                   f'{num(listed.get("Temple Length"))}')
    url_m = re.search(r'<link rel="canonical" href="([^"]+)"', html)
    meta = {
        "shop": "Zenni Optical",
        "product_name": (title.group(1).split("|")[0].strip() if title else None),
        "product_id": sku,
        "colour": colour,
        "product_url": url_m.group(1) if url_m else None,
        "page_copy": page,
        "listed_sizes_as_written": listed,
        "frame_design_as_written": design,
        "size_string": size_string,
        "images": [{"url": u, "file": u.rsplit("/", 1)[-1]} for u in imgs],
        "image_urls_left_out_as_person": left_out,
    }
    job = [{"url": u, "dest": os.path.join(frame_dir, u.rsplit("/", 1)[-1])} for u in imgs]
    with open(out_meta, "w", encoding="utf-8") as f:
        json.dump(meta, f, indent=1, ensure_ascii=False)
    with open(out_job, "w", encoding="utf-8") as f:
        json.dump(job, f, indent=1)
    safe = size_string.replace("\u25a1", "[]")
    print(f"{sku} | {meta['product_name']} | {colour} | {safe} | {listed} | {design}")
    for u in imgs:
        print("   IMG", u.rsplit("/", 1)[-1])
    for u in left_out:
        print("   LEFT OUT", u.rsplit("/", 1)[-1])


if __name__ == "__main__":
    main()
