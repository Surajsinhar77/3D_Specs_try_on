"""Replaces the Fittingbox motion tables in section 8 of docs/research/r6-measurements.md (the
block between the line ending "product runs (section 8b)." and the paragraph starting
"Loss episodes (") with the tables made now from the re-summarised runs. Run without -I."""
import os
import subprocess
import sys

import mtools as mt

DOC = os.path.join(mt.PROJECT, "docs", "research", "r6-measurements.md")
HERE = os.path.dirname(os.path.abspath(__file__))
args = ["fittingbox", "A-front-1", "A-front-2", "A-front-3", "A-dim", "A-side", "A-back", "A-cpu4", "A-cpu6", "A-aff2"]
new = subprocess.run([sys.executable, os.path.join(HERE, "make_tables.py")] + args, capture_output=True, text=True,
                     cwd=HERE).stdout.replace("\r\n", "\n").rstrip("\n")
with open(DOC, encoding="utf-8") as f:
    doc = f.read().replace("\r\n", "\n")
start_mark = "product runs (section 8b).\n"
end_mark = "\nLoss episodes ("
a = doc.index(start_mark) + len(start_mark)
b = doc.index(end_mark, a)
old = doc[a:b]
print(f"old block {old.count(chr(10))} lines, new {new.count(chr(10)) + 1} lines")
doc = doc[:a] + "\n" + new + "\n" + doc[b:]
with open(DOC, "w", encoding="utf-8", newline="\n") as f:
    f.write(doc)
print("replaced")
