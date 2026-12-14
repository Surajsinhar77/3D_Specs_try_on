# Checker v3: find each quote (one per line in a text file) in the project's evidence files.
# Matching ignores case, curly vs straight quotes and line breaks/whitespace.
# usage: C:\Python313\python.exe scripts\checker\find_quotes.py QUOTES.txt [MAXHITS]
# Prints, per quote: hits in docs/ and docs/research/ (file:line), then hits in work/pages/ (file:line).
import sys, os, glob, bisect, re

ROOT = r"E:\hare krishna\stratup\try-ON"
SKIP = {"07-LIVE-3D-GLASSES-TRY-ON-RESEARCH-REPORT.md", "08-REPORT-CHECK.md", "r9-frontier-models-vs-live-tryon.md"}


def norm(s):
    s = s.replace("\u2019", "'").replace("\u2018", "'").replace("\u201c", '"').replace("\u201d", '"')
    s = s.replace("\u2013", "-").replace("\u2014", "-").replace("\u00a0", " ")
    return re.sub(r"\s+", " ", s).lower()


def load(path):
    try:
        with open(path, encoding="utf-8", errors="replace") as f:
            lines = f.read().split("\n")
    except OSError:
        return None
    starts, parts, pos = [], [], 0
    for ln in lines:
        n = norm(ln) + " "
        starts.append(pos)
        parts.append(n)
        pos += len(n)
    return "".join(parts), starts


def main():
    qfile = sys.argv[1]
    maxhits = int(sys.argv[2]) if len(sys.argv) > 2 else 3
    with open(qfile, encoding="utf-8") as f:
        quotes = [q.strip() for q in f if q.strip() and not q.startswith("#")]
    docs = [p for p in glob.glob(os.path.join(ROOT, "docs", "*.md")) + glob.glob(os.path.join(ROOT, "docs", "research", "*.md")) + [os.path.join(ROOT, "CLAUDE.md"), os.path.join(ROOT, "scripts", "rig", "README.md")] if os.path.basename(p) not in SKIP]
    pages = glob.glob(os.path.join(ROOT, "work", "pages", "**", "*.txt"), recursive=True)
    cache = {}
    for group, files in (("docs", docs), ("pages", pages)):
        for p in files:
            cache[p] = load(p)
    for q in quotes:
        nq = re.sub(r"\s+", " ", norm(q)).strip()
        out = []
        for group, files in (("docs", docs), ("pages", pages)):
            hits = []
            for p in files:
                d = cache.get(p)
                if not d:
                    continue
                text, starts = d
                i = text.find(nq)
                while i >= 0 and len(hits) < maxhits:
                    line = bisect.bisect_right(starts, i)
                    hits.append("%s:%d" % (os.path.relpath(p, ROOT).replace("\\", "/"), line))
                    i = text.find(nq, i + 1)
                if len(hits) >= maxhits:
                    break
            out.append("%s=%s" % (group, "; ".join(hits) if hits else "NONE"))
        print("Q: %s\n   %s" % (q[:90], " | ".join(out)))


if __name__ == "__main__":
    main()
