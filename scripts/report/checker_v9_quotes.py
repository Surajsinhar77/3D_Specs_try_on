"""Checker v9: search quotes from r21 sections S and D in the saved page copies (work/pages).

Reads .txt, .html, .md, .json files written on 2026-12-12 from 16:00 (r21's desk research; older
copies are also searched if no hit is found in the new ones). Normalises case, HTML entities, curly
quotes, dashes, non-breaking spaces and whitespace. Prints, per quote, the files that contain it
(up to 3) and a short context.
Usage: python quotes_v9.py PAGES_DIR
"""
import html
import os
import re
import sys
import time

QUOTES = [
    "about 30 seconds",
    "cannot ensure quality rendering for thin-framed or rimless glasses, sports-style frames, or images with strong reflections or shadows",
    "to two decimal places",
    "powered by Artificial Intelligence",
    "patented StudioBox",
    "bespoke adjustments",
    "less 1 minute",
    "usually requires 3 weeks after reception of the frames",
    "€9 to €250 per frame",
    "upon request with additional fees",
    "VTO Frames with basic renderings",
    "Some type of frames are not suitable to be digitized from photos",
    "A caliper measurement of the frame width is required in order to scale the 3D model to real-life dimensions",
    "perform the measurement three times and average",
    "at least 200mm",
    "Required for Wraparounds",
    "backlit neutral background",
    "transparent/reflective parts (for example: lenses and nose pads)",
    "independent parametric modeling of the lenses",
    "a calibration target composed of colored metallic spheres with a precisely known diameter",
    "Sub-millimeter modeling preserves accurate dimensions",
    "from your product page pictures",
    "a 2D model positioned in space",
    "images or CAD files",
    "3D artists",
    "partially transparent or highly reflective",
    "as poor as +/-1 mm or more",
    "the width of the thickest part of the frame is usually less than 5 mm",
    "due to the difficulty of obtaining accurate measurements of real eyeglass frames",
    "significant noise and missing parts",
    "around 8 hours",
    "88% of measures under 1 mm",
    "lack of features, thin elements, and severe self-occlusions",
    "transparent or reflective objects",
    "the largest object that produces the same silhouettes",
    "cannot model reflective objects",
    "horizontal boxed lens size: ±0,5 mm",
    "distance between lenses: ±0,5 mm",
    "overall length of side: ±2,0 mm",
    "The units for all linear distances are meters",
    "0.4238",
    "1.8466",
    "0.1016",
    "0.9275",
    "real dimensions",
    "4,000",
    "5,000",
    "150,000",
    "1677246742",
    "Community License",
    "excludes",
    "European Union, United Kingdom and South Korea",
    "generative artificial intelligence",
]


def norm(s):
    s = html.unescape(s)
    s = s.replace(" ", " ").replace("’", "'").replace("‘", "'").replace("“", '"').replace("”", '"')
    s = re.sub("[‐‑‒–—−]", "-", s)
    s = re.sub(r"<[^>]{0,400}>", " ", s)
    s = re.sub(r"\s+", " ", s)
    return s.lower()


def main():
    root = sys.argv[1]
    since = time.mktime(time.strptime("2026-12-12 16:00", "%Y-%m-%d %H:%M"))
    files = []
    for d, _, fs in os.walk(root):
        for f in fs:
            if f.lower().endswith((".txt", ".html", ".md", ".json")):
                p = os.path.join(d, f)
                files.append((os.path.getmtime(p) >= since, p))
    texts = {}
    for new, p in files:
        if os.path.getsize(p) > 20_000_000:
            continue
        try:
            texts[p] = (new, norm(open(p, encoding="utf-8", errors="replace").read()))
        except OSError:
            pass
    print(f"files read: {len(texts)} (written since 16:00: {sum(1 for v in texts.values() if v[0])})")
    for q in QUOTES:
        nq = norm(q)
        hits = [(new, p) for p, (new, t) in texts.items() if nq in t]
        hits.sort(key=lambda x: (not x[0], x[1]))
        print(f"\n### {q!r}: {len(hits)} file(s); new since 16:00: {sum(1 for h in hits if h[0])}")
        for new, p in hits[:3]:
            t = texts[p][1]
            i = t.find(nq)
            print(f"  {'NEW' if new else 'old'} {os.path.relpath(p, root)} :: ...{t[max(0, i - 90):i + len(nq) + 90]}...")


if __name__ == "__main__":
    main()
