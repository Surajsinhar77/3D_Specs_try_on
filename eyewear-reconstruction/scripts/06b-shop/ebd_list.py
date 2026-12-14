"""List the products found in a saved (rendered) EyeBuyDirect listing or product page.

Usage: C:\\Python313\\python.exe -I ebd_list.py SAVED.html [SAVED2.html ...]

Prints, one line per product URL found, in page order: URL, and if the embedded product JSON is
found nearby: size abbr, lens width, bridge, temple, attrs (material/rim/shape words).
Reads only; writes nothing.
"""
import re
import sys

for path in sys.argv[1:]:
    t = open(path, encoding="utf-8", errors="replace").read()
    t2 = t.replace('\\"', '"').replace("\\/", "/")
    seen = []
    for m in re.finditer(r'https://www\.eyebuydirect\.com/eyeglasses/frames/[a-z0-9\-]+', t2):
        u = m.group(0)
        if u not in seen:
            seen.append(u)
    print(f"# {path}: {len(seen)} product URLs")
    for u in seen:
        pid = u.rsplit("-", 1)[-1]
        info = ""
        # product JSON blobs carry "product_id" or similar; look for attrs near the id
        k = t2.find(f'similar-styles?id={pid}"')
        if k < 0:
            k = t2.find(f'"{pid}"')
        if k >= 0:
            seg = t2[max(0, k - 6000):k + 6000]
            a = re.search(r'"product_attrs":\[([^\]]*)\]', seg)
            lw = re.search(r'"product_lens_width":"?(\d+)', seg)
            br = re.search(r'"product_bridge":"?(\d+)', seg)
            tl = re.search(r'"product_temple_length":"?(\d+)', seg)
            if a:
                words = [w.strip('"') for w in a.group(1).split(",")]
                keep = [w for w in words if w in (
                    "full-rim", "semi-rimless", "rimless", "plastic", "acetate", "metal", "mixed",
                    "tr90", "titanium", "rectangle", "square", "round", "cat-eye", "oval",
                    "geometric", "aviator", "browline", "horn", "clubmaster", "wayframe")]
                info = " ".join(keep)
            info += f" | {lw.group(1) if lw else '?'}-{br.group(1) if br else '?'}-{tl.group(1) if tl else '?'}"
        print(u, "|", info)
