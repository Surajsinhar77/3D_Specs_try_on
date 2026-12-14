"""Print the issue titles, numbers and dates found in saved GitHub issue-list pages.

Usage:
    C:\\Python313\\python.exe -I r12b_issue_titles.py FILE.txt [FILE.txt ...]
Prints, per file: the "N results" line, then one line per issue: number, date words, title.
"""

import re
import sys

REF = re.compile(r"^([\w.-]+/[\w.-]+)#(\d+)\s.*?(opened|closed)\s+on\s+(\w+ \d+, \d{4})")


def main():
    for path in sys.argv[1:]:
        with open(path, encoding="utf-8", errors="replace") as handle:
            lines = [line.strip() for line in handle]
        print("=== " + path.split("\\")[-1].split("/")[-1])
        for line in lines:
            if re.match(r"^\d[\d,]* results?$", line):
                print("   " + line)
        for index, line in enumerate(lines):
            match = REF.match(line)
            if match:
                title = lines[index - 1] if index else ""
                if re.match(r"^(platform|legacy|type|stat|os|task|gpu|stale)", title) and index > 1:
                    title = lines[index - 2]  # MediaPipe lists put a labels line between
                print(f"   #{match.group(2)} {match.group(3)} {match.group(4)}: {title}")


if __name__ == "__main__":
    main()
