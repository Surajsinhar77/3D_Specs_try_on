"""Checker v2: count the verdicts in docs/06-HANDS-ON-CHECK.md, per agent, from the tables.
A table row counts when its third cell starts with a verdict word. Prints a markdown table.

usage: python -I count_verdicts.py
"""
import os
import re

HERE = os.path.dirname(os.path.abspath(__file__))
PROJECT = os.path.dirname(os.path.dirname(HERE))
DOC = os.path.join(PROJECT, "docs", "06-HANDS-ON-CHECK.md")
WORDS = ["CONFIRMED", "PARTLY RIGHT", "OVERSTATED", "WRONG", "NOT CHECKABLE"]


def main():
    counts = {}
    agent = None
    with open(DOC, encoding="utf-8") as f:
        for line in f:
            m = re.match(r"^###\s+(r\d)\b", line)
            if m:
                agent = m.group(1)
                continue
            if line.startswith("## "):
                agent = None
            if agent is None or not line.startswith("|"):
                continue
            cells = [c.strip() for c in line.strip().strip("|").split("|")]
            if len(cells) < 3:
                continue
            v = cells[2]
            for w in WORDS:
                if v.startswith(w):
                    counts.setdefault(agent, {k: 0 for k in WORDS})[w] += 1
                    break
    print("| Write-up | " + " | ".join(WORDS) + " |")
    print("|---|" + "---|" * len(WORDS))
    tot = {k: 0 for k in WORDS}
    for a in sorted(counts):
        print(f"| {a} | " + " | ".join(str(counts[a][w]) for w in WORDS) + " |")
        for w in WORDS:
            tot[w] += counts[a][w]
    print("| **Total** | " + " | ".join(f"**{tot[w]}**" for w in WORDS) + " |")


if __name__ == "__main__":
    main()
