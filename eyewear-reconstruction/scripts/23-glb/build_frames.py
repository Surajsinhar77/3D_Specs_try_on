"""THE way to build 3D models (2026-12-17, owner: "we had automation script add this all test case should be pass next
time before building any frame"). One command, in dependency order; it stops at the first failing step and says which:
  1. arm_profile.py   side-photo arm shape (input of the build)
  2. run_build.mjs    producer + bounded queue + worker threads -> GLB + build report (geometry validation inside)
  3. embed_prints.py  print image into the GLB
  4. look_check.py    render vs shop photo, every visible part (colour; parts identified by rendering them alone)
  5. tests/run_all.py ALL tests (B01-B10 check the models, the arm shape, the moulded pads and that step 4 ran on THIS
                      GLB); a frame counts as built only when this prints ACCEPTED.
Usage: python build_frames.py <frame name> [<frame name> ...]   (names as in the ledger, e.g. from models/index.json)"""
import json, pathlib, subprocess, sys

ROOT = pathlib.Path(__file__).resolve().parents[2]
PY = sys.executable
names = sys.argv[1:]
if not names:
    raise SystemExit(__doc__)
recs = json.loads((ROOT / "results/22-final-check/final-29.json").read_text(encoding="utf-8"))["records"]
ids = [r["identity"]["product_id"] for n in names for r in recs if r["identity"]["name"] == n]
if len(ids) != len(names):
    raise SystemExit(f"unknown frame name among {names}")
steps = [
    # added 2026-12-17: the print / brand-word images are an INPUT of the build (their text, CE width, sizes); before,
    # a change there reached a build only if make_prints.py was run by hand
    ("print images", [PY, "-X", "utf8", "scripts/23-glb/make_prints.py"]),
    ("arm profile", [PY, "scripts/23-glb/arm_profile.py", *ids]),
    ("build", ["node", "scripts/23-glb/run_build.mjs", "--frames", ",".join(names)]),
    ("embed prints", [PY, "scripts/23-glb/embed_prints.py"]),
    ("look check", [PY, "scripts/23-glb/look_check.py", *ids]),
    ("all tests", [PY, "tests/run_all.py"]),
]
for name, cmd in steps:
    print(f"== {name}: {' '.join(cmd[1:])}", flush=True)
    r = subprocess.run(cmd, cwd=ROOT)
    if r.returncode != 0:
        print(f"STOPPED at '{name}' (exit {r.returncode}): the frame is NOT built; fix this step first")
        sys.exit(1)
print(f"FRAMES BUILT AND ACCEPTED: {', '.join(names)}")
