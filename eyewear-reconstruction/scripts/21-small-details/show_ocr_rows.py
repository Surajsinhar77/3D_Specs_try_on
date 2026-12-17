"""Print the DEV rows of an OCR result file (truth, read, OCR text) for the failure look. Reads only.
Usage: python show_ocr_rows.py [exp_print_ocr.json | exp_print_ocr_v2.json]"""
import json, pathlib, sys

ROOT = pathlib.Path(__file__).resolve().parents[2]
name = sys.argv[1] if len(sys.argv) > 1 else "exp_print_ocr.json"
d = json.loads((ROOT / "results/21-small-details/exp" / name).read_text(encoding="utf-8"))
for r in d["DEV"]["rows"]:
    print(r["product_id"], r["truth"], r["read"], r["result"], "|", r["ocr_text"][:150])
