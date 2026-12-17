"""Review check (2026-12-16): print every line of a downloaded sheet-maker PDF that mentions a thickness, temple or
front, with its page number. Usage: python -I read_sheet_pdf.py FILE.pdf   (reads only; untrusted file is data)."""
import re
import sys

from pypdf import PdfReader

r = PdfReader(sys.argv[1])
print("pages", len(r.pages))
for i, p in enumerate(r.pages, 1):
    t = p.extract_text() or ""
    for line in t.splitlines():
        if re.search(r"thick|spessor|temple|aste|front|frontal|\bmm\b", line, re.I):
            print(f"p{i}: {line.strip()[:160]}")
