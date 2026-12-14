"""Replaces, in docs/research/r6-measurements.md, every table made by make_tables.py /
product_table.py with the same table made from the re-summarised runs. The old table text is
rebuilt from the kept old summaries (summary-before-resummary.json) and must be found exactly;
anything not found is reported, not guessed. Run without -I:
    C:\\Python313\\python.exe swap_tables.py"""
import os
import subprocess
import sys

import mtools as mt

DOC = os.path.join(mt.PROJECT, "docs", "research", "r6-measurements.md")
PY = sys.executable
HERE = os.path.dirname(os.path.abspath(__file__))
JOBS = [
    ("make_tables.py", ["fittingbox", "start-still-1", "start-still-2", "start-still-3", "start-still-cpu4", "start-still-cpu6",
                        "start-still-fast4g", "start-still-slow4g", "start-still-3g"]),
    ("make_tables.py", ["fittingbox", "A-start-still-1", "A-start-still-2", "A-start-still-3", "A-start-still-cpu4",
                        "A-start-still-cpu6", "A-start-still-fast4g", "A-start-still-slow4g"]),
    ("make_tables.py", ["fittingbox", "A-front-1", "A-front-2", "A-front-3", "A-dim", "A-side", "A-back", "A-cpu4", "A-cpu6", "A-aff2"]),
    ("product_table.py", ["fittingbox:A-front-1", "fittingbox:A-front-2", "fittingbox:A-front-3", "auglio:A-front-1",
                          "shopar:A-front-1", "jeeliz:A-front-1", "warbyparker:A-front-1", "trylive:A-front-1",
                          "webarrocks:A-front-1", "virtualtry:A-front-1"]),
]


def run(script, args, summary_name):
    env = dict(os.environ, R6_SUMMARY=summary_name)
    out = subprocess.run([PY, os.path.join(HERE, script)] + args, capture_output=True, text=True, env=env, cwd=HERE)
    return out.stdout.replace("\r\n", "\n").rstrip("\n")


def main():
    with open(DOC, encoding="utf-8") as f:
        doc = f.read().replace("\r\n", "\n")
    for script, args in JOBS:
        old = run(script, args, "summary-before-resummary.json")
        new = run(script, args, "summary.json")
        # the doc got these tables through PowerShell, line by line: compare line by line
        if old in doc:
            doc = doc.replace(old, new)
            changed = sum(1 for a, b in zip(old.split("\n"), new.split("\n")) if a != b)
            print(f"{script} {args[0]}..: replaced, {changed} lines differ")
        else:
            print(f"{script} {args[0]}..: OLD TABLE NOT FOUND in the doc; not replaced")
    with open(DOC, "w", encoding="utf-8", newline="\n") as f:
        f.write(doc)


if __name__ == "__main__":
    main()
