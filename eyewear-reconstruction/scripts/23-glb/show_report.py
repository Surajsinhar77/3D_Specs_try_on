"""Print the validation checks, read-back and render choices of one model's build report. Reads only.
Usage: python scripts/23-glb/show_report.py PRODUCT_ID"""
import json, pathlib, sys

ROOT = pathlib.Path(__file__).resolve().parents[2]
rep = json.loads((ROOT / f"results/23-glb/models/{sys.argv[1]}-build.json").read_text(encoding="utf-8"))
print("validation pass:", rep["validation"]["pass"])
for c in rep["validation"]["checks"]:
    extra = f"got {c.get('got')} want {c.get('want')} tol {c.get('tol')}" if "want" in c else (f"got {c.get('got')}" if "got" in c else "")
    print(f"  {'PASS' if c['pass'] else 'FAIL'}  {c['name']}  {extra}")
print("readback:", json.dumps(rep["readback"]))
print("render choices used:", rep["render_choices_used"])
print("glb bytes:", rep["glb_bytes"])
