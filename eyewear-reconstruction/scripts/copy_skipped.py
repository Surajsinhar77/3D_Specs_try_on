"""Append an item's "Skipped and why" bullets to try-ON/docs/research/skipped-and-why.md as table rows
(that file's existing format), one row per top-level bullet, with the item name and date.

Usage: python copy_skipped.py <research-file> <item-label> <YYYY-MM-DD>
"""
import os, re, sys

src, label, day = sys.argv[1], sys.argv[2], sys.argv[3]
here = os.path.dirname(os.path.abspath(__file__))
dst = os.path.join(os.path.dirname(os.path.dirname(here)), "docs", "research", "skipped-and-why.md")
text = open(src, encoding="utf-8").read()
m = re.search(r"^## K\. Skipped and why\s*$(.*?)^## ", text, re.S | re.M)
bullets, cur = [], None
for line in m.group(1).splitlines():
    if line.startswith("- "):
        if cur: bullets.append(cur)
        cur = line[2:].strip()
    elif cur is not None and line.startswith("  "):
        cur += " " + line.strip()
if cur: bullets.append(cur)
rows = []
for b in bullets:
    b = b.replace("|", "/")
    t = re.search(r"\((\d\d:\d\d)", b)
    rows.append(f"| {day} {t.group(1) if t else ''} | {label}: {b.split(':')[0]} | {b} | see {os.path.basename(src)} section K |")
with open(dst, "a", encoding="utf-8") as f:
    f.write("\n".join(rows) + "\n")
print(f"{len(rows)} rows appended to {dst}")
