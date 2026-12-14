"""Read one PDF from the web for the try-on research, keep the PDF and its text in this folder.

Usage:
    C:\\Python313\\python.exe -I fetch_pdf_text.py URL NAME [--grep WORD ...]

    URL    the PDF to read (a site that allows it; the robots.txt check is in fetch_page.py,
           run that first on the same URL: it logs the robots answer)
    NAME   a short file name for the copy

What it does: fetches the PDF once, saves it as work/pages/<site>/<NAME>.pdf, writes its text
(by pypdf) to <NAME>.pdf.txt beside it, adds one line to logs/fetch-log.csv, and prints the
lines holding one of the --grep words (case ignored), or the first 3000 letters of the text.
"""

import csv
import datetime
import os
import sys
import urllib.parse
import urllib.request

from pypdf import PdfReader

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
USER_AGENT = "TryOnResearchReader/1.0 (one page at a time; respects robots.txt)"


def main():
    sys.stdout.reconfigure(encoding="utf-8", errors="replace")
    if len(sys.argv) < 3:
        print(__doc__)
        sys.exit(2)
    url, name = sys.argv[1], sys.argv[2]
    words = []
    if "--grep" in sys.argv:
        words = [w.lower() for w in sys.argv[sys.argv.index("--grep") + 1:]]
    site = urllib.parse.urlparse(url).netloc
    folder = os.path.join(ROOT, "work", "pages", site)
    os.makedirs(folder, exist_ok=True)
    pdf_path = os.path.join(folder, name + ".pdf")
    request = urllib.request.Request(url, headers={"User-Agent": USER_AGENT})
    with urllib.request.urlopen(request, timeout=60) as answer:
        body = answer.read()
        status = answer.status
    with open(pdf_path, "wb") as handle:
        handle.write(body)
    reader = PdfReader(pdf_path)
    pages = [page.extract_text() or "" for page in reader.pages]
    text = "\n".join(pages)
    with open(pdf_path + ".txt", "w", encoding="utf-8") as handle:
        handle.write(text)
    log_path = os.path.join(ROOT, "logs", "fetch-log.csv")
    os.makedirs(os.path.dirname(log_path), exist_ok=True)
    with open(log_path, "a", newline="", encoding="utf-8") as handle:
        csv.writer(handle).writerow([
            datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S"), url, "pdf (fetch_pdf_text.py)",
            f"HTTP {status}; {len(reader.pages)} pages", len(body)])
    print(f"saved: {pdf_path} ({len(body):,} bytes, {len(reader.pages)} pages) and .txt")
    lines = text.splitlines()
    if not words:
        print(text[:3000])
        return
    for number, line in enumerate(lines, 1):
        if any(word in line.lower() for word in words):
            print(f"{number:5d}: {line}")


if __name__ == "__main__":
    main()
