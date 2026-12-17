"""v5 scenario check (2026-12-16): plant one error per copy of tip-29.json and confirm the named test catches it.
Copies go to work/17-study/scen-*.json (deleted at the end); the real tip-29.json is only read."""
import copy
import json
import pathlib
import subprocess

ROOT = pathlib.Path(__file__).resolve().parents[2]
base = json.loads((ROOT / "results/16-temple-tip/tip-29.json").read_text(encoding="utf-8"))


def plastic_4mm(d):
    for x in d["records"]:
        if x["material"]["value"] == "plastic":
            x["right"]["side_to_side_thickness"] = {"value": 4.0, "unit": "mm", "source": "ACETATE SHEET PRIOR (planted)"}
            return


def old_reason(d):
    d["records"][0]["right"]["tip_height"]["source"] += " the view shows the arm's side face before the bend"


def outline_without_check(d):
    d["records"][0]["projected_outline"] = {"value": [[0.1, 0.1, 0.05]], "unit": "norm", "source": "PROJECTED OUTLINE (planted)"}


def candidate_applied(d):
    for s in ("right", "left"):
        d["records"][0][s]["tip_height"]["value"] = 4.6


cases = [("plastic given 4 mm", plastic_4mm, "P04"), ("disproved reason back", old_reason, "P08"),
         ("outline without a valid check", outline_without_check, "P05"), ("candidate used as the value", candidate_applied, "P03")]
for name, plant, want in cases:
    d = copy.deepcopy(base); plant(d)
    p = ROOT / f"work/17-study/scen-{want}.json"; p.write_text(json.dumps(d), encoding="utf-8")
    r = subprocess.run([r"C:\Python313\python.exe", str(ROOT / "tests/run_all.py"), "--tip", str(p)], capture_output=True,
                       text=True, encoding="utf-8", errors="replace", cwd=str(ROOT))
    failed = [ln.split()[1] for ln in r.stdout.splitlines() if ln.startswith("FAIL")]
    print(f"{name:32s} -> failed tests {failed} | expected {want}: {'CAUGHT' if want in failed else 'NOT CAUGHT'}")
    p.unlink()
