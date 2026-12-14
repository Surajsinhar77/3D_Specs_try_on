"""Checker v8: count the verdict lines of Round 5 in docs/09, per statement block and in all.
Run: C:\\Python313\\python.exe scripts/report/checker_v8_count.py
"""
import os
import re

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
P = os.path.join(ROOT, "docs", "09-REPORT-CHECK-SECTIONS-13-15.md")

with open(P, encoding="utf-8") as f:
    text = f.read()
start = text.index("## Round 5: checker v8 on section 8e")
end = text.index("## Round 5 totals (checker v8)")
part = text[start:end]

section = None
per = {}
total = {}
for line in part.splitlines():
    if line.startswith("### "):
        section = line[4:].strip()
        per[section] = {}
        continue
    m = re.match(r"- \*\*Verdict:\*\* (CONFIRMED|PARTLY RIGHT|WRONG|UNSUPPORTED)", line)
    if m and section:
        v = m.group(1)
        per[section][v] = per[section].get(v, 0) + 1
        total[v] = total.get(v, 0) + 1

for s, c in per.items():
    print(f"{s}: {sum(c.values())} {c}")
print("ALL:", sum(total.values()), total)
