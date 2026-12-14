"""Checker v6: print the cited statements of the one-page summary (heading + evidence, no source)."""
import re
import sys

REPORT = r"E:\hare krishna\stratup\try-ON\docs\07-LIVE-3D-GLASSES-TRY-ON-RESEARCH-REPORT.md"
OUT = r"E:\hare krishna\stratup\try-ON\work\checker-v6-statements.txt"

nums = sys.argv[1].split(",")
lines = open(REPORT, encoding="utf-8").read().split("\n")
# main body only: up to "## 16. Sources"
end = next(i for i, l in enumerate(lines) if l.startswith("## 16. Sources"))
body = lines[:end]
heads = {}
for i, l in enumerate(body):
    m = re.match(r"^\*\*(\d+\.\d+)\*\*", l)
    if m and m.group(1) not in heads:
        heads[m.group(1)] = i
out = []
for n in nums:
    if n not in heads:
        out.append(f"===== {n}: NOT FOUND\n")
        continue
    i = heads[n]
    chunk = [f"===== {n} (line {i+1})"]
    j = i
    while j < len(body):
        l = body[j]
        if j > i and (re.match(r"^\*\*\d+\.\d+\*\*", l) or l.startswith("#")):
            break
        if l.startswith("- **Source"):
            # skip source lines until next bullet
            j += 1
            while j < len(body) and body[j].startswith("  "):
                j += 1
            continue
        chunk.append(l)
        j += 1
    out.append("\n".join(chunk).rstrip() + "\n")
open(OUT, "w", encoding="utf-8").write("\n".join(out))
print("wrote", OUT, len(nums))
