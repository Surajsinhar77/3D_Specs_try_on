# Checker v3: count the verdicts in docs/08-REPORT-CHECK.md, one per table row (a row may cover
# several docs/07 rows, e.g. "8.33 to 8.38"; it is counted once). Reads the 2nd column.
# usage: C:\Python313\python.exe scripts\checker\count_v3.py
import re

ROOT = r"E:\hare krishna\stratup\try-ON"
KINDS = ["NOT CHECKABLE NOW", "PARTLY RIGHT", "OVERSTATED", "UNSUPPORTED", "WRONG", "CONFIRMED"]
counts = {k: 0 for k in KINDS}
section = None
per = {}
for line in open(ROOT + r"\docs\08-REPORT-CHECK.md", encoding="utf-8"):
    if line.startswith("## Round") or line.startswith("### "):
        section = line.strip("# \n")[:60]
    if not line.startswith("|") or line.startswith("|---") or line.startswith("| #") or line.startswith("| Row") or line.startswith("| r9 row"):
        continue
    cells = [c.strip() for c in line.strip().strip("|").split("|")]
    if len(cells) < 2:
        continue
    v = cells[1].upper()
    for k in KINDS:
        if v.startswith(k) or v.startswith("AS R9") and k == "PARTLY RIGHT" and False:
            counts[k] += 1
            per.setdefault(section, {}).setdefault(k, 0)
            per[section][k] += 1
            break
    else:
        print("UNCOUNTED:", cells[0][:50], "|", cells[1][:40])
print("TOTAL", sum(counts.values()), counts)
for s, d in per.items():
    print(" ", s, d)
