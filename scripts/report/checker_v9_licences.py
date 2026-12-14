"""Checker v9: print licence and gating facts from saved copies (work/pages) for r21's D.3.
Usage: python licences_v9.py PAGES_DIR"""
import glob
import json
import os
import re
import sys

root = sys.argv[1]
for p in sorted(glob.glob(os.path.join(root, "huggingface.co", "hf-api-blobs-*.txt"))):
    t = open(p, encoding="utf-8", errors="replace").read()
    try:
        d = json.loads(t[t.find("{"):])
        card = d.get("cardData") or {}
        print(os.path.basename(p), "| gated:", d.get("gated"), "| license:", card.get("license"),
              "| license_name:", card.get("license_name"), "| license_link:", card.get("license_link"))
    except Exception as e:
        lic = re.findall(r'"license[^"]*"\s*:\s*"([^"]+)"', t)
        gated = re.findall(r'"gated"\s*:\s*("?[^,}]+)', t)
        print(os.path.basename(p), "| (regex) license:", sorted(set(lic)), "| gated:", gated[:2], "|", type(e).__name__)
for name, pats in {
    os.path.join("huggingface.co", "hf-triposr-card.txt"): [r"licen[sc]e[^\n]{0,80}", r"MIT[^\n]{0,60}"],
    os.path.join("huggingface.co", "hf-sf3d-card.txt"): [r"[^\n]{0,120}(annual|revenue|\$1)[^\n]{0,160}"],
    os.path.join("colmap.github.io", "colmap-license-page.txt"): [r"[^\n]{0,80}BSD[^\n]{0,80}"],
    os.path.join("colmap.github.io", "colmap-faq.txt"): [r"[^\n]{0,100}CUDA[^\n]{0,100}"],
}.items():
    p = os.path.join(root, name)
    if not os.path.exists(p):
        print("MISSING", name)
        continue
    t = open(p, encoding="utf-8", errors="replace").read()
    for pat in pats:
        hits = re.findall(pat, t, flags=re.I)
        print(name, "|", pat, "|", [h if isinstance(h, str) else h for h in hits[:3]])
for p in glob.glob(os.path.join(root, "**", "*.txt"), recursive=True):
    b = os.path.basename(p).lower()
    if any(k in b for k in ("trellis", "openmvs", "meshroom", "alicevision", "stability", "spar3d", "sf3d", "hunyuan", "realityscan")):
        t = open(p, encoding="utf-8", errors="replace").read()
        hits = re.findall(r"[^\n]{0,90}(MIT License|AGPL|Affero|MPL|Mozilla Public|1,000,000|\$1M|\$1 million|annual revenue|European Union)[^\n]{0,90}", t, flags=re.I)
        print(os.path.relpath(p, root), "|", len(hits), "hits |", [h for h in re.findall(r"(MIT License|AGPL[-\w.]*|Affero General Public License|MPL[-\w.]*|Mozilla Public License[^\n,.]{0,10}|\$1,000,000|US ?\$1M|\$1 ?million|annual revenue[^\n.]{0,60}|European Union[^\n.]{0,40})", t, flags=re.I)][:6])
