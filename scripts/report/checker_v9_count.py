"""Checker v9: count the numbered claims and their verdicts in Round 6 of docs/09.
Counts only the numbered blocks ("**<n>. ...") and the first word group of their Verdict line.
Usage: python count_v9.py DOCS09_PATH"""
import re
import sys

text = open(sys.argv[1], encoding="utf-8").read()
start = text.index("## Round 6: checker v9")
part = text[start:]
blocks = re.split(r"\n(?=\*\*\d+\. )", part)
counts = {}
nums = []
for b in blocks:
    m = re.match(r"\*\*(\d+)\. ", b)
    if not m:
        continue
    v = re.search(r"- \*\*Verdict:\*\* (CONFIRMED|PARTLY RIGHT|WRONG|UNSUPPORTED)", b)
    nums.append(int(m.group(1)))
    key = v.group(1) if v else "NO VERDICT"
    counts[key] = counts.get(key, 0) + 1
    if key in ("WRONG", "UNSUPPORTED", "NO VERDICT"):
        print(m.group(1), key)
print("numbered claims:", len(nums), "| first", min(nums), "last", max(nums),
      "| missing numbers:", sorted(set(range(1, max(nums) + 1)) - set(nums)))
print(counts)
