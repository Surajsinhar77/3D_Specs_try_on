# Checker v3: for each web address in docs/07 section 13 ("Sources"), look it up in
# logs/fetch-log.csv and compare the logged times with the "Read" column.
# usage: C:\Python313\python.exe scripts\checker\check_sources.py
# Prints only addresses NOT in the log, or whose stated read time is not among the logged times
# (stated "12-10 23:50" matches any logged request in that minute; "12-10" alone matches the day).
import csv, re

ROOT = r"E:\hare krishna\stratup\try-ON"
log = {}
with open(ROOT + r"\logs\fetch-log.csv", encoding="utf-8", errors="replace") as f:
    for row in csv.DictReader(f):
        u = row["url"].strip().rstrip("/")
        log.setdefault(u, []).append((row["time"], row["result"]))

text = open(ROOT + r"\docs\07-LIVE-3D-GLASSES-TRY-ON-RESEARCH-REPORT.md", encoding="utf-8").read()
sec = text.split("## 13. Sources", 1)[1]
n_rows = n_ok = 0
for line in sec.splitlines():
    if not line.startswith("| http"):
        continue
    cells = [c.strip() for c in line.strip("|").split("|")]
    urls = re.findall(r"https?://[^\s;)]+", cells[0])
    stated = cells[1]
    m = re.match(r"(\d\d)-(\d\d)(?: (\d\d:\d\d))?", stated)
    for u in urls:
        n_rows += 1
        key = u.rstrip("/")
        hits = log.get(key) or [v for k, vs in log.items() if k.startswith(key) for v in vs]
        if not hits:
            print("NOT IN LOG:", u[:110], "| stated", stated)
            continue
        ok_status = [t for t, r in hits if r.startswith("HTTP 200") or r.startswith("200") or "200" in r]
        if m:
            day = "2026-%s-%s" % (m.group(1), m.group(2))
            want = day + (" " + m.group(3) if m.group(3) else "")
            if not any(t.startswith(want) for t, r in hits):
                print("TIME DIFFERS:", u[:90], "| stated", stated, "| logged", ", ".join(sorted(set(t[5:16] for t, r in hits)))[:120])
                continue
        if not ok_status:
            print("NO HTTP 200:", u[:90], "|", ", ".join(r for t, r in hits)[:80])
            continue
        n_ok += 1
print("addresses checked:", n_rows, "| in log with the stated time and HTTP 200:", n_ok)
