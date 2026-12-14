"""Print a window of text around each match of a pattern in a file (read only).

Usage: python show_match.py <file> <regex> [chars_before_after=250] [max_hits=5]
"""
import re
import sys

path = sys.argv[1]
pat = re.compile(sys.argv[2], re.I)
win = int(sys.argv[3]) if len(sys.argv) > 3 else 250
max_hits = int(sys.argv[4]) if len(sys.argv) > 4 else 5
hits = 0
with open(path, encoding="utf-8", errors="replace") as f:
    for n, line in enumerate(f, 1):
        for m in pat.finditer(line):
            a = max(0, m.start() - win)
            b = min(len(line), m.end() + win)
            print(f"line {n}: ...{line[a:b].strip()}...")
            print("---")
            hits += 1
            if hits >= max_hits:
                sys.exit(0)
if hits == 0:
    print("no match")
