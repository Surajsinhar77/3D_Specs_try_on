# Checker v3: confirm that docs/07 section 7's F-rows carry r9's rows unchanged (statement,
# evidence, source, label), apart from rows corrected on the checker's request.
# usage: C:\Python313\python.exe scripts\checker\compare_f_rows.py
import re

ROOT = r"E:\hare krishna\stratup\try-ON"


def rows(path, prefix):
    d = {}
    for line in open(path, encoding="utf-8"):
        m = re.match(r"\|\s*" + prefix + r"(\d+\.\d+[a-z]?)\s*\|", line)
        if m:
            cells = [c.strip() for c in line.strip().strip("|").split("|")]
            d[m.group(1)] = cells[1:5]  # statement, evidence, source, label
    return d


r9 = rows(ROOT + r"\docs\research\r9-frontier-models-vs-live-tryon.md", "")
f = rows(ROOT + r"\docs\07-LIVE-3D-GLASSES-TRY-ON-RESEARCH-REPORT.md", "F")
same = [k for k in r9 if k in f and r9[k] == f[k]]
diff = [k for k in r9 if k in f and r9[k] != f[k]]
missing = [k for k in r9 if k not in f]
extra = [k for k in f if k not in r9]
print("r9 rows:", len(r9), "| F-rows:", len(f), "| identical:", len(same))
print("different:", ", ".join(diff))
print("in r9 but not in docs/07:", ", ".join(missing) or "none")
print("in docs/07 but not in r9:", ", ".join(extra) or "none")
