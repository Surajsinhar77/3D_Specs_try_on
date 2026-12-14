"""Print the changelog lines that match given words, each with the version heading above it (r12a).

Usage:
    C:\\Python313\\python.exe -I scripts\\r12a_changelog_grep.py FILE.txt "VERSION_REGEX" WORD [WORD ...] [--max N]

    FILE.txt       a saved text copy of a changelog page
    VERSION_REGEX  a regular expression that matches a version heading line, e.g. "^\\[(\\d+\\.\\d+\\.\\d+)\\]"
    WORD           words to look for (case ignored)
    --max N        the most lines to print (default 80)

Also prints how many version headings and how many matching lines there are.
"""

import re
import sys


def main():
    args = sys.argv[1:]
    limit = 80
    if "--max" in args:
        i = args.index("--max")
        limit = int(args[i + 1])
        args = args[:i] + args[i + 2:]
    path, vre, words = args[0], re.compile(args[1]), [w.lower() for w in args[2:]]
    version = "(before first version)"
    nver = 0
    hits = []
    for line in open(path, encoding="utf-8", errors="replace").read().splitlines():
        s = line.strip()
        if vre.search(s):
            version = s[:60]
            nver += 1
            continue
        if any(w in s.lower() for w in words):
            hits.append(f"{version} | {s[:170]}")
    print("version headings:", nver, "| matching lines:", len(hits))
    for h in hits[:limit]:
        print(h.encode("ascii", "replace").decode("ascii"))


if __name__ == "__main__":
    main()
