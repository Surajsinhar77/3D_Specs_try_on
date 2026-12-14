"""Look up web addresses in logs/fetch-log.csv, for the Source column of docs/07-LIVE-3D-GLASSES-TRY-ON-RESEARCH-REPORT.md.

Usage:
    C:\\Python313\\python.exe -I scripts\\report\\find_urls.py FRAGMENT [FRAGMENT ...]

For each fragment (case ignored), prints every logged request whose address contains it:
time read, result (e.g. HTTP 200), how it was fetched, and the address. Read only.
"""

import csv
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
LOG = os.path.join(HERE, "..", "..", "logs", "fetch-log.csv")


def main():
    if len(sys.argv) < 2:
        print(__doc__)
        return 1
    fragments = [f.lower() for f in sys.argv[1:]]
    with open(LOG, newline="", encoding="utf-8", errors="replace") as fh:
        rows = list(csv.DictReader(fh))
    for frag in fragments:
        print("== " + frag)
        seen = set()
        for row in rows:
            url = row.get("url", "")
            if frag in url.lower():
                key = (url, row.get("result", ""))
                if key in seen:
                    continue
                seen.add(key)
                print("  {} | {} | {} | {}".format(row.get("time", ""), row.get("result", ""),
                                                   row.get("how", ""), url))
    return 0


if __name__ == "__main__":
    sys.exit(main())
