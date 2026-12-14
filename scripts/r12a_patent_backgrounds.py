"""Print the start of the background (problem) section of each saved patent text (researcher r12a).

Usage:
    C:\\Python313\\python.exe -I scripts\\r12a_patent_backgrounds.py FILE.txt [FILE.txt ...] [--chars N]

For each file: prints the title line(s) holding "US" and the assignee if found, then N letters
(default 1800) of text starting at the first heading that reads like a background section
("BACKGROUND", "Background", "PRIOR ART", "Technical problem", "TECHNICAL FIELD"). If no such
heading is found, says so. Standard library only.
"""

import re
import sys


HEADINGS = [
    r"BACKGROUND OF THE INVENTION", r"BACKGROUND", r"Background", r"PRIOR ART", r"Prior art",
    r"STATE OF THE ART", r"State of the art", r"TECHNICAL FIELD", r"Technical field",
]


def main():
    args = sys.argv[1:]
    chars = 1800
    if "--chars" in args:
        i = args.index("--chars")
        chars = int(args[i + 1])
        args = args[:i] + args[i + 2:]
    for path in args:
        text = open(path, encoding="utf-8", errors="replace").read()
        print("=" * 100)
        print("FILE:", path)
        m = re.search(r"(Current Assignee|Original Assignee|Assignee)[^\n]*\n?[^\n]*", text)
        if m:
            print("ASSIGNEE:", " ".join(m.group(0).split())[:200])
        m = re.search(r"Priority date[^\n]*\n?[^\n]*", text)
        if m:
            print("PRIORITY:", " ".join(m.group(0).split())[:120])
        # The description starts at a line "Description" (Google Patents layout); headings in the
        # page's metadata before it ("Prior art keywords") are skipped.
        d = re.search(r"\n\s*Description\s*\n", text)
        start = d.end() if d else 0
        pos = -1
        found = None
        for h in HEADINGS:
            mm = re.compile(r"\n\s*" + h + r"[^\n]{0,60}\n").search(text, start)
            if mm and (pos == -1 or mm.start() < pos):
                pos, found = mm.start(), h
        if pos == -1:
            print("No background heading found.")
            continue
        print("HEADING:", found)
        print(" ".join(text[pos:pos + chars].split()))


if __name__ == "__main__":
    main()
