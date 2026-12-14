# Usage: C:\Python313\python.exe -I r16_pdf_text.py PDF_PATH OUT_TXT [WORD ...]
# Writes the text of a local PDF (by pypdf) to OUT_TXT, then prints the lines holding one of the
# WORDs (case ignored) with their line numbers. Written by researcher r16 for the MediaPipe model card.
import sys
from pypdf import PdfReader

pdf_path, out_path = sys.argv[1], sys.argv[2]
words = [w.lower() for w in sys.argv[3:]]
reader = PdfReader(pdf_path)
pages = [p.extract_text() or "" for p in reader.pages]
text = "\n".join(f"--- page {i + 1} ---\n{t}" for i, t in enumerate(pages))
with open(out_path, "w", encoding="utf-8") as f:
    f.write(text)
print(f"pages: {len(pages)}; letters: {len(text)}; saved: {out_path}")
for n, line in enumerate(text.splitlines(), 1):
    if not words or any(w in line.lower() for w in words):
        print(f"{n:5d}: {line[:220]}")
