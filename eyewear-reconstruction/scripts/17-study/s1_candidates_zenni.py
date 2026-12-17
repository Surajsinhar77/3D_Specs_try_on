"""Study 17, stage S1 (Zenni): base products from the ALREADY SAVED listing pages -> page list to render.

Reads only try-ON/work/pages/www.zennioptical.com/i6b-zenni-list-*.html and the existing frame folders.
Writes results/17-study/s1-zenni-bases.json and work/17-study/s1-zenni-product-pages.txt (URL NAME).

Rule (research/17-study.md section 4): product links /p/<slug>/<base> in listing order, unique base;
slug words that state a non-R2 product are pre-dropped (SLUG_OUT: page vocabulary, as R3 did in 06b);
bases of the existing 29 excluded (Zenni SKU = base + 2-digit colour code, e.g. 1252 + 21).
Material, rim and colour are decided later from each product page (JSON-LD + page text).
"""
import glob
import json
import os
import re

HERE = os.path.dirname(os.path.abspath(__file__))
ER = os.path.dirname(os.path.dirname(HERE))
TRY = os.path.dirname(ER)
LISTINGS = ["all", "rectangle", "square", "round", "cat-eye"]
SLUG_OUT = ("half-rim", "semi-rim", "rimless", "metal", "titanium", "stainless", "alloy", "wire",
            "sport", "kid", "child", "sun", "clip", "browline", "safety", "goggle")


def main():
    old = set()
    for p in glob.glob(os.path.join(ER, "data", "shop-frames*", "zenni", "*")):
        sku = os.path.basename(p).split("-")[-1]
        old.add(sku[:-2])
    order, seen, dropped = [], set(), {}
    for name in LISTINGS:
        html = open(os.path.join(TRY, "work", "pages", "www.zennioptical.com",
                                 f"i6b-zenni-list-{name}.html"), encoding="utf-8", errors="replace").read()
        for slug, base in re.findall(r"/p/([a-z0-9-]+)/([0-9]+)", html):
            if base in seen:
                continue
            seen.add(base)
            why = next((f"slug word '{w}'" for w in SLUG_OUT if w in slug), None)
            if why is None and base in old:
                why = "already in the 29"
            if why:
                dropped[why] = dropped.get(why, 0) + 1
                continue
            order.append({"base": base, "slug": slug, "listing": name,
                          "url": f"https://www.zennioptical.com/p/{slug}/{base}"})
    json.dump({"n": len(order), "dropped": dropped, "bases": order},
              open(os.path.join(ER, "results", "17-study", "s1-zenni-bases.json"), "w", encoding="utf-8"),
              indent=1)
    with open(os.path.join(ER, "work", "17-study", "s1-zenni-product-pages.txt"), "w", encoding="utf-8") as f:
        for b in order:
            f.write(f"{b['url']} s17-zenni-p-{b['base']}\n")
    print("bases kept", len(order), "dropped", dropped)


if __name__ == "__main__":
    main()
