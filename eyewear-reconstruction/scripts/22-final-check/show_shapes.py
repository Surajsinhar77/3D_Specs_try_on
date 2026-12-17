"""Part 10 data check, step 3 (2026-12-17): print the record keys and the type/size of the outline fields of the lens
and front records (first frame) and of lens-contours-29.json, so the weight test uses the right fields. Reads only."""
import json, pathlib

ROOT = pathlib.Path(__file__).resolve().parents[2]
for rel in ("results/12-lens/lens-29.json", "results/13-front/front-29.json", "results/lens-contours-29.json",
            "results/15-temple/temple-29.json", "results/16-temple-tip/tip-29.json"):
    d = json.loads((ROOT / rel).read_text(encoding="utf-8"))
    recs = d.get("records") if isinstance(d, dict) else d
    r = recs[0] if isinstance(recs, list) else next(iter(recs.values())) if isinstance(recs, dict) else d
    print("==", rel, "| top:", list(d.keys())[:8] if isinstance(d, dict) else type(d).__name__)
    if isinstance(r, dict):
        for k, v in r.items():
            if isinstance(v, dict) and "value" in v:
                val = v["value"]
                desc = f"list[{len(val)}] first={val[0] if val else None}" if isinstance(val, list) else repr(val)[:60]
                print(f"   {k}: {desc} | unit {v.get('unit')} | {str(v.get('source'))[:50]}")
            elif isinstance(v, (list, dict)):
                print(f"   {k}: {type(v).__name__}[{len(v)}] keys={list(v)[:6] if isinstance(v, dict) else ''}")
            else:
                print(f"   {k}: {repr(v)[:60]}")
