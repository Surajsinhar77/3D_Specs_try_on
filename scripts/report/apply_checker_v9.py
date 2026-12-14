"""Apply checker v9's corrections (docs/09 round 6, "Corrections to make in r21") to
docs/research/r21-frame-to-3d.md. Each old text must be found exactly once (whitespace between
words may differ: line breaks are matched as any whitespace). P.6 and P.8 keep the old text and get
dated additions (r21's own rule).
Usage: python apply_checker_v9.py R21_PATH HH:MM   (HH:MM = the clock time read just before running)
"""
import re
import sys

path, now = sys.argv[1], sys.argv[2]
text = open(path, encoding="utf-8").read()


def pattern(old):
    parts = re.split(r"\s+", old.strip())
    return re.compile(r"\s+".join(re.escape(p) for p in parts))


def replace_once(old, new):
    global text
    found = list(pattern(old).finditer(text))
    if len(found) != 1:
        raise SystemExit(f"FOUND {len(found)}x, stopping (nothing written): {old[:80]}")
    m = found[0]
    text = text[:m.start()] + new + text[m.end():]


def insert_after_once(anchor, addition):
    global text
    found = list(pattern(anchor).finditer(text))
    if len(found) != 1:
        raise SystemExit(f"ANCHOR FOUND {len(found)}x, stopping: {anchor[:80]}")
    end = found[0].end()
    nl = text.find("\n", end)
    nl = len(text) if nl < 0 else nl
    text = text[:nl + 1] + addition + text[nl + 1:]


R = [
    # 1 S.1
    ('**S.1 Input acquisition.** SOURCE: the market uses three inputs: 2 product photos (Fittingbox Basic, "about 30 seconds", "cannot ensure quality rendering for thin-framed or rimless glasses"), a studio turntable with a backlit background and a calibration target (Fittingbox\'s patent; about 3 weeks per order), or the maker\'s CAD drawings (Fittingbox Premium from CAD).',
     '**S.1 Input acquisition.** JUDGEMENT from D.1: the market uses three inputs: 2 product photos\n(Fittingbox Basic, COMPANY CLAIM: "about 30 seconds", "cannot ensure quality rendering for\nthin-framed or rimless glasses"), a studio turntable with a backlit background and a calibration\ntarget (SOURCE: Fittingbox\'s patent US9357204B2; Fittingbox\'s studio service "usually requires 3\nweeks after reception of the frames", COMPANY CLAIM), or the maker\'s CAD drawings (Fittingbox\nPremium from CAD, COMPANY CLAIM).'),
    # 2 S.2
    ("Adding lenses into the hull's openings (M5) fixed the clear-lens case on J1 (F@1 0.735 -> 0.956, both v2).",
     "Adding lenses into the hull's openings (M5) put the missing\nclear lenses back on J1 (F@1 0.735 -> 0.956, Chamfer 1.824 -> 0.389 mm, both v2), still above the\n0.25 mm Chamfer limit."),
    # 3 S.3
    ("the size was about 12% small on the tuning frame.",
     "the frame came out 10 to 13% too\nsmall overall and 22% too small in lens width on the one tuning frame measured (T1)."),
    # 4 S.3
    ("SOURCE (not tested by us): Fittingbox scales", "COMPANY CLAIM (not tested by us):\nFittingbox scales"),
    # 5 S.3
    ("against the printed size automatically (P.6's script does that)",
     "against the printed\nsize automatically (P.6's script measures A, DBL and temple of any model, so such a check could be\nbuilt on it)"),
    # 6 S.4
    ("held-out SSIM stayed 0.71 to 0.97.", "held-out SSIM stayed 0.71 to 0.98."),
    # 7 S.5
    ("hull files are one watertight part each (M2: in 3 to 16 separate pieces), with lenses separate only in M2b and M5.",
     "hull files have one watertight hull part (M2: 3 to 16\nseparate pieces; M2b: 1 to 12; M5: 3 to 16); M2b and M5 add separate lens parts where lenses were\nfound (not M5 on J2)."),
    # 8 S.5, the lead's correction
    ("R.5 says the same)", "R.5 says they are inside the budget; its\n  ranges were written before the degraded runs)"),
    ("the lead re-read the clean rows of the CSV files.",
     "the 35 per-run summary_v2.json files are complete; the _v2.csv files of m2, m2b, m4 and\n  m5 hold only the last condition summarised (checker v9)."),
    # 9 S.6
    ("and that test found a bug in my own code (P.8 change 3)",
     "and that test showed a bug in\nmy own code, which the lead's checker noticed (P.8 change 3)"),
    # 12 R heading
    ("Numbers come from `results/frame3d/eval/<method>_judging_<condition>_<ID>/summary.json` and `results/frame3d/<method>_judging_summary.csv` (printed by `scripts/frame3d/results_blocks.py`).",
     "Numbers come from `results/frame3d/eval/<method>_judging_<condition>_<ID>/summary_v2.json` (v1\nnumbers, where marked, from summary.json) and `results/frame3d/methods_overview_v2.json`; the _v2.csv\nfiles of m2, m2b, m4 and m5 hold only the last condition summarised (`scripts/frame3d/results_blocks.py`\nrewrites them per call)."),
    # 13 R.3
    ("bridge distorted, lens openings missing; IoU min 0.957", "bridge and nose\npads distorted, lens openings missing; IoU min 0.957"),
    # 14 R.5
    ("judged from 20:23 (written 20:52; degraded runs still running).",
     "judged 20:23 to 21:06, all 8 runs (written 20:52, completed 21:08)."),
    ("the clean runs took 135 to 154 s and the last two 67 s",
     "the clean runs took 138 to 154 s, J1 and J2 degraded 135\nand 131 s, and the last two 67 s"),
    # 15 R.5
    ("small (0.18 to 1.03 MB, 7,292 to 42,716 triangles: inside the web budget), one watertight part (in 1 to 25 pieces: J1 2, J2 17, J3 25, J4 1, J1 degraded 1)",
     "small (0.13 to 1.06 MB, 5,322 to 44,308 triangles: inside the web budget), one\nwatertight part (in 1 to 26 pieces: J1 2, J2 17, J3 25, J4 1; degraded J1 1, J2 26, J3 18, J4 1)"),
    # 16 R.7
    ('no run met every limit (35 of 35 judged runs "PASSED ALL: no").',
     'no run met every\nlimit (35 of 35 measured runs "PASSED ALL: no"; the 36th, M1 J2 degraded, failed with no file).'),
    # 17 W.1
    ("(M2b J1 A -0.30, DBL +0.40 mm, inside ISO's ±0.5);",
     "(on J1: A -0.30, DBL +0.40 mm,\ninside ISO's ±0.5; but A was within ±0.5 mm in only 2 of 8 M2b runs, the lens parts were 0.9 to\n3.2 mm too wide on J2 and J3, and the front width was 0.6 to 1.0 mm too wide in all 8);"),
    # 18 W.2
    ("mm on 4 of 7 measured runs (v1);", "mm on 4 of 7 measured runs (dimensions are the\nsame in v1 and v2);"),
    # 19 W.4
    ("a general image-to-3D model at this size does not keep 1 to 5 mm thin parts.",
     "TripoSR, as run here, did not keep the 1 to 5 mm thin parts (other image-to-3D models were NOT\nTRIED)."),
    # 20 N
    ("- Real size was tested only from the printed numbers (M1, M4) and from known camera geometry (M2,",
     "- Real size was tested only from the printed numbers (M1; M4 in one tuning run only) and\nfrom known camera geometry (M2,"),
    # 21 N
    ("- Dense photogrammetry (COLMAP patch-match) was NOT TRIED (needs CUDA); only its feature step (M3).",
     "- Dense photogrammetry was NOT TRIED: COLMAP's own dense step needs CUDA; a separate\ndense tool (COLMAP's FAQ points to one; OpenMVS is AGPL-3.0) was not tried; only the feature step\n(M3)."),
    # 22 N
    ("Run times on this laptop changed by about 2 times with the other load (M4: 67 to 154 s),",
     "Run times on this laptop changed by about 2 times between runs (M4: 67 to 154 s), probably with\nthe other load (JUDGEMENT; not measured per run),"),
    # 23 C
    ("C: holds Windows' page file, which grew under memory pressure;",
     "cause of the drop not\nfound (monitor B: a 0.92 GB drop at 19:35 to 19:46 was not the page file);"),
    # 24 C
    ("`render.js` make them again from the kept true models and scripts)",
     "`render.js`\nshould make them again from the kept true models and scripts; not tested, and a re-render may not\nbe identical, so the exact inputs of 31 of the 35 measured judging runs are gone)"),
]

for old, new in R:
    replace_once(old, new)

# 10 P.6: keep the old text, add a dated correction below the temple bullet
insert_after_once(
    "this script measures from 15 mm behind the front, so the true model's number is smaller than its printed temple length; the error is reconstruction minus true model under the same rule.)",
    f"   - CORRECTED ({now}, found by checker v9; the sentence above is kept as written): the true\n"
    "     model's number is not always smaller than its printed temple length: larger for J1 (142.65 vs\n"
    "     140), J3 (146.12 vs 145), T1 (141.03 vs 140), smaller for J2, T2, T3\n"
    "     (floor/<ID>_vs_itself_v2.json, dims_true.temple_L15). Errors stay reconstruction minus true model\n"
    "     under the same rule.\n")

# 11 P.8: two items at its end, just before the R heading
marker = "\n## R. Judging results"
if text.count(marker) != 1:
    raise SystemExit(f"R heading found {text.count(marker)}x, stopping")
add = (
    f"- Not listed before (added {now} after checker v9): about 18:39, after M2's tuning lost T2's rims\n"
    "  and after M1's and M3's judging, a second capture was added (backlit turntable; P.3 had only the\n"
    "  lit one) for M2b and M5; capture_io.py and degrade.py gained the backlit set at 18:40:32. No\n"
    "  earlier result used it.\n"
    f"- Failed install (added {now} after checker v9): the first pip install of TripoSR's helpers failed\n"
    "  on the network (logs/r21-pip-install.log line 28, \"getaddrinfo failed\"); a retry succeeded.\n"
)
i = text.index(marker)
text = text[:i].rstrip("\n") + "\n" + add + text[i:]

# note at the top, under the Status line block
status_end = text.index("\n\nThe owner's question")
text = (text[:status_end] + "\n\n" + f"Checked by checker v9 (docs/09 round 6: 101 claims, 78 CONFIRMED, 20 PARTLY RIGHT, 2 WRONG,\n"
        f"1 UNSUPPORTED). Its 24 corrections were applied by the lead at {now} with\n"
        "`scripts/report/apply_checker_v9.py`; P.6 and P.8 keep their old text with dated additions."
        + text[status_end:])

open(path, "w", encoding="utf-8").write(text)
print(f"applied {len(R)} replacements, P.6 and P.8 additions, top note; written {path}")
