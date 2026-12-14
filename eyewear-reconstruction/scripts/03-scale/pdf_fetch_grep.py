"""Download one PDF as raw bytes into eyewear-reconstruction/work/03-tmp/, log it, and print the
lines holding any of the given words (case ignored), using PyMuPDF.

Usage: python pdf_fetch_grep.py URL NAME WORD [WORD ...]
The fetch is logged in try-ON/logs/fetch-log.csv like the project fetcher does.
"""
import csv, datetime, os, sys, urllib.request

url, name, words = sys.argv[1], sys.argv[2], [w.lower() for w in sys.argv[3:]]
here = os.path.dirname(os.path.abspath(__file__))
proj = os.path.dirname(os.path.dirname(here))            # eyewear-reconstruction
root = os.path.dirname(proj)                             # try-ON
out_dir = os.path.join(proj, "work", "03-tmp")
os.makedirs(out_dir, exist_ok=True)
path = os.path.join(out_dir, name + ".pdf")
now = datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S")
req = urllib.request.Request(url, headers={"User-Agent": "Mozilla/5.0 (research reader)"})
try:
    data = urllib.request.urlopen(req, timeout=60).read()
    result = "HTTP 200"
except Exception as e:
    data, result = b"", "ERROR " + repr(e)[:120]
with open(os.path.join(root, "logs", "fetch-log.csv"), "a", newline="", encoding="utf-8") as f:
    csv.writer(f).writerow([now, url, "raw pdf", result, len(data)])
print(f"[{now}] {url}\n{result}, {len(data)} bytes -> {path}")
if not data:
    sys.exit(1)
with open(path, "wb") as f:
    f.write(data)
import pymupdf
doc = pymupdf.open(path)
lines = "\n".join(p.get_text() for p in doc).splitlines()
print(f"{doc.page_count} pages, {len(lines)} lines")
for i, ln in enumerate(lines):
    if any(w in ln.lower() for w in words):
        print(f"{i}: " + " / ".join(x.strip() for x in lines[max(0, i - 2): i + 3])[:320])
