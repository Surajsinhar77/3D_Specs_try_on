# Checker v3: list the rows and paragraphs of docs/07 that changed since a snapshot.
# usage: C:\Python313\python.exe scripts\checker\diff_rows.py SNAPSHOT.md [docs/07 path]
# Table rows are keyed by their first cell (row id); other non-empty lines by their first 40
# characters. Prints CHANGED / NEW / GONE with the id and the current text (cut to 600 chars).
import sys

ROOT = r"E:\hare krishna\stratup\try-ON"
old_path = sys.argv[1]
new_path = sys.argv[2] if len(sys.argv) > 2 else ROOT + r"\docs\07-LIVE-3D-GLASSES-TRY-ON-RESEARCH-REPORT.md"


def items(path):
    d, order = {}, []
    for line in open(path, encoding="utf-8"):
        line = line.rstrip("\n")
        if not line.strip() or line.startswith("|---"):
            continue
        if line.startswith("|"):
            key = "row " + line.strip("|").split("|")[0].strip()
        else:
            key = "text " + line[:40]
        if key in d:
            key = key + " #%d" % len(order)
        d[key] = line
        order.append(key)
    return d, order


old, _ = items(old_path)
new, order = items(new_path)
for k in order:
    if k not in old:
        print("NEW    ", k[:50], "|", new[k][:600])
    elif old[k] != new[k]:
        print("CHANGED", k[:50], "|", new[k][:600])
for k in old:
    if k not in new:
        print("GONE   ", k[:50])
