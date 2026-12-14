"""Checker v9: are the 'old' texts of the corrections list really in the r21 file (once each)?
Whitespace (line breaks and indentation) is normalised before the search.
Usage: python oldtext_v9.py R21_PATH"""
import re
import sys

OLD = [
    '**S.1 Input acquisition.** SOURCE: the market uses three inputs: 2 product photos (Fittingbox Basic, "about 30 seconds", "cannot ensure quality rendering for thin-framed or rimless glasses"), a studio turntable with a backlit background and a calibration target (Fittingbox\'s patent; about 3 weeks per order), or the maker\'s CAD drawings (Fittingbox Premium from CAD).',
    "Adding lenses into the hull's openings (M5) fixed the clear-lens case on J1 (F@1 0.735 -> 0.956, both v2).",
    "the size was about 12% small on the tuning frame.",
    "SOURCE (not tested by us): Fittingbox scales",
    "against the printed size automatically (P.6's script does that)",
    "held-out SSIM stayed 0.71 to 0.97.",
    "hull files are one watertight part each (M2: in 3 to 16 separate pieces), with lenses separate only in M2b and M5.",
    "R.5 says the same)",
    "the lead re-read the clean rows of the CSV files.",
    "and that test found a bug in my own code (P.8 change 3)",
    "so the true model's number is smaller than its printed temple length;",
    "Numbers come from `results/frame3d/eval/<method>_judging_<condition>_<ID>/summary.json` and `results/frame3d/<method>_judging_summary.csv` (printed by `scripts/frame3d/results_blocks.py`).",
    "bridge distorted, lens openings missing; IoU min 0.957",
    "judged from 20:23 (written 20:52; degraded runs still running).",
    "the clean runs took 135 to 154 s and the last two 67 s",
    "small (0.18 to 1.03 MB, 7,292 to 42,716 triangles: inside the web budget), one watertight part (in 1 to 25 pieces: J1 2, J2 17, J3 25, J4 1, J1 degraded 1)",
    'no run met every limit (35 of 35 judged runs "PASSED ALL: no").',
    "(M2b J1 A -0.30, DBL +0.40 mm, inside ISO's ±0.5);",
    "mm on 4 of 7 measured runs (v1);",
    "a general image-to-3D model at this size does not keep 1 to 5 mm thin parts.",
    "- Real size was tested only from the printed numbers (M1, M4) and from known camera geometry (M2,",
    "- Dense photogrammetry (COLMAP patch-match) was NOT TRIED (needs CUDA); only its feature step (M3).",
    "Run times on this laptop changed by about 2 times with the other load (M4: 67 to 154 s),",
    "C: holds Windows' page file, which grew under memory pressure;",
    "`render.js` make them again from the kept true models and scripts)",
]


def n(s):
    return re.sub(r"\s+", " ", s)


t = n(open(sys.argv[1], encoding="utf-8").read())
for i, o in enumerate(OLD, 1):
    c = t.count(n(o))
    print(f"{i:2d} found {c}x : {o[:70]}")
