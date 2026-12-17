"""Part 8 save check (2026-12-17): compare each section of the accepted snapshot before and after the part 8 save.
Usage: python scripts/20-look/compare_snapshot.py BEFORE.json AFTER.json
Output: results/20-look/evidence/snapshot_compare.json (per section: EQUAL / CHANGED / NEW, with SHA-256 of both files).
Amended 2026-12-17 (part 9 save): optional 3rd argument = output file, 4th = part label. Without them the output and
text are exactly as before (part 8's evidence). Reason: the first part 9 run overwrote part 8's file (restored)."""
import hashlib, json, pathlib, sys

ROOT = pathlib.Path(__file__).resolve().parents[2]
before_p, after_p = pathlib.Path(sys.argv[1]), pathlib.Path(sys.argv[2])
before = json.loads(before_p.read_text(encoding="utf-8"))
after = json.loads(after_p.read_text(encoding="utf-8"))
sections = {}
for k in sorted(set(before) | set(after)):
    if k == "accepted":
        continue
    if k not in before:
        sections[k] = f"NEW ({len(after[k])} specs)"
    elif k not in after:
        sections[k] = "REMOVED"
    else:
        sections[k] = "EQUAL" if before[k] == after[k] else "CHANGED"
label = sys.argv[4] if len(sys.argv) > 4 else "part 8"
out = {"what": f"accepted snapshot sections before vs after the {label} save",
       "before": {"file": before_p.name, "accepted": before.get("accepted"),
                  "sha256": hashlib.sha256(before_p.read_bytes()).hexdigest()},
       "after": {"file": after_p.name, "accepted": after.get("accepted"),
                 "sha256": hashlib.sha256(after_p.read_bytes()).hexdigest()},
       "sections": sections}
dest = pathlib.Path(sys.argv[3]) if len(sys.argv) > 3 else ROOT / "results/20-look/evidence/snapshot_compare.json"
dest.parent.mkdir(parents=True, exist_ok=True)
dest.write_text(json.dumps(out, indent=1), encoding="utf-8")
print(json.dumps(out, indent=1))
