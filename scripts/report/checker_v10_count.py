"""Checker v10: count the verdicts of Round 7 in docs/09 (first verdict word after each numbered item)."""
import re, sys
t = open(sys.argv[1], encoding="utf-8").read()
r7 = t[t.index("## Round 7: checker v10"):]
parts = {"r22": r7[r7.index("### r22 claims"):r7.index("### r23 claims")],
         "r23": r7[r7.index("### r23 claims"):r7.index("### Clean-up and processes")]}
for name, s in parts.items():
    items = re.split(r"\n(?=\d+\. \*\*)", s)[1:]
    counts = {}
    for it in items:
        tail = it.split("**", 2)[2] if it.count("**") >= 2 else it
        tail = re.sub(r"\s+", " ", tail)
        m = re.search(r"\b(CONFIRMED|PARTLY RIGHT|WRONG|UNSUPPORTED|HOLDS)\b", tail)
        v = m.group(1) if m else "NONE"
        if v == "HOLDS":
            v = "PARTLY RIGHT"
        counts[v] = counts.get(v, 0) + 1
    print(name, len(items), counts)
