"""Print the readable part of saved GitHub issue pages (title, date, problem, comments).

Usage:
    C:\\Python313\\python.exe -I r12b_issue_body.py MAXCHARS FILE.txt [FILE.txt ...]
For each file: the title line (with "#"), the "opened on" line, the problem text (from
"Describe the actual behavior" or the start of the description), then the comments after
"Activity" without GitHub's event lines (added, assigned, removed labels). At most MAXCHARS
letters of comments; each line cut to 350 letters.
"""

import re
import sys

EVENT = re.compile(r"^(added|removed|assigned|unassigned|mentioned this|closed this|reopened|"
                   r"changed the title|self-assigned|Issue body actions|Copy link|New issue|"
                   r"on \w+ \d+, \d{4}|type:|stat:|platform:|task:|os:|legacy:|stale)")


def main():
    sys.stdout.reconfigure(encoding="utf-8", errors="replace")
    limit = int(sys.argv[1])
    for path in sys.argv[2:]:
        with open(path, encoding="utf-8", errors="replace") as handle:
            lines = [line.strip() for line in handle if line.strip()]
        print("=== " + path.replace("\\", "/").split("/")[-1])
        title = next((l for l in lines if re.search(r"#\d+$", l)), "")
        opened = next((l for l in lines if l.startswith("opened on")), "")
        print("TITLE: " + title + " | " + opened)
        try:
            start = next(i for i, l in enumerate(lines)
                         if l.startswith("Describe the actual behavior") or l == "Description")
        except StopIteration:
            start = 0
        problem = []
        for line in lines[start + 1:]:
            if line.startswith("Describe the expected") or line == "Activity":
                break
            if EVENT.match(line):
                continue
            problem.append(line[:350])
            if sum(len(p) for p in problem) > 900:
                break
        print("PROBLEM: " + " / ".join(problem))
        try:
            act = lines.index("Activity")
        except ValueError:
            act = len(lines)
        size = 0
        out = []
        for line in lines[act + 1:]:
            if line.startswith("You can") and "perform that action" in line:
                break
            if line.startswith("Footer") or EVENT.match(line):
                continue
            out.append(line[:350])
            size += len(line[:350])
            if size > limit:
                break
        print("COMMENTS: " + " / ".join(out))


if __name__ == "__main__":
    main()
