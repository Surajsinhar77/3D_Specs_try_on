"""Apply the checker's corrections (docs/04-CHECK.md, 2026-12-13 21:32) to the research files.

Each replacement: (file, old, new). The old text is matched with any run of whitespace standing for
any run of whitespace (so line wraps do not matter) and must occur EXACTLY ONCE; otherwise that file is
not written and the problem is printed. Files are written UTF-8; a BOM at the start is kept.
Usage: python apply_check04.py
"""
import os, re, sys

P = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))   # eyewear-reconstruction
D, R = "docs/03-DECISIONS.md", "research/"
FIX = [
 # --- WRONG / UNSUPPORTED ---
 (D, "- **Tested without the owner** on computer-made captures of CC BY models in exactly this mode (never proof for real photos).",
     "- **To be tested without the owner (NOT TRIED yet)** on computer-made captures of CC BY models in\n  exactly this mode (computer-made pictures only; never proof for real photos). [checker 04, 21:32]"),
 (R+"05-routes.md", "6 of the 12 yaw starts ended at psi 2.1 to 2.2 degrees with the lowest loss (7.98 px), the others at 182 degrees (10.0 px) or 103 degrees (15.5 px).",
     "5 of the 12 yaw starts ended at psi 2.1 to 2.2 degrees with the lowest loss (7.98 px), 6 at about 182 degrees (10.0 to 10.1 px) and 1 at 103 degrees (15.5 px) [corrected from the log by checker 04]."),
 (R+"05-routes.md", "Both are 2 to 6 times the 0.25 mm Chamfer limit.",
     "Both are about 5 to 6 times the 0.25 mm Chamfer limit (5.6 and 5.0) [checker 04]."),
 (R+"06-inventory.md", "so about 125 x 168 x 75 raw units (my arithmetic; raw units assumed mm, not stated in the files: JUDGEMENT).",
     "so about 125 x 168 x 75 raw units (my arithmetic; raw units assumed mm, not stated in the files: JUDGEMENT). [WRONG, checker 04: computed with the wrong scale 0.0044; with the file's 0.0058109 it is about 95 x 128 x 57 raw units; item 5 measured 127.5 x 57.1 x 94.6 mm.]"),
 (R+"02-input.md", "  - 40 photos in all. MEGANE used about 70",
     "  - 41 photos in all (24 + 12 + 1 + 1 + 2 + 1; first written \"40\", corrected after checker 04). MEGANE used about 70"),
 (R+"06-inventory.md", "NOT USABLE (the three shops' terms forbid copying, commercial use and robots)**",
     "NOT USABLE (the terms of EyeBuyDirect and Zenni forbid copying, commercial use and robots; Warby Parker's terms could not be read, HTTP 403) [checker 04]**"),
 # --- PARTLY RIGHT ---
 (D, "- **Agreement with real held-out photos:** IoU with 2 px tolerance at least 0.60 and mean edge distance at most 1.0 mm. SSIM never decides on its own.",
     "- **Agreement with real held-out photos:** IoU with 2 px tolerance at least 0.60 and mean edge\n  distance at most 1.0 mm. On computer-made pictures with known cameras: silhouette IoU at least 0.90\n  on each held-out view (r21 P.7). SSIM never decides on its own."),
 (D, "  - lens height B, boxed centre distance c, total front width, rim thickness, front depth: ±0.5 mm;",
     "  - lens height B, boxed centre distance c, total front width, rim thickness, front depth: ±0.5 mm\n    (r21's own choices / JUDGEMENT; only A, d and l come from ISO);"),
 (D, "  - wrap and pantoscopic angles: ±2 degrees;\n  - temple opening: ±3 degrees;\n  - nose-pad position: ±1.0 mm.",
     "  - wrap and pantoscopic angles: ±2 degrees; temple opening: ±3 degrees; nose-pad position: ±1.0 mm\n    (all JUDGEMENT).\n  The success-rate numbers below are JUDGEMENT too."),
 (D, "    - every part present but bridge, hinges and temples too fat;",
     "    - rims and lens openings present; bridge, hinges and temples distorted (coverage 0.62 to 0.79\n      within 1 mm; the hull is fatter than the frame, JUDGEMENT from the overlay);"),
 (D, "    - A -1.73, DBL +2.85, front width +1.02, temple +3.10 mm;",
     "    - A -1.73, DBL +2.85, front width +1.02, temple (r21's L15 rule, not the ISO length) +3.10 mm;"),
 (D, "    - 5 named parts, lens openings right (IoU 0.94);",
     "    - 5 named parts; by the checklist: lens openings present (IoU 0.94), rims distorted (0.61),\n      bridge, temples and hinges missing (coverage 0.38 to 0.43);"),
 (D, "temple +19.9;", "temple (r21's L15 rule) +19.9;"),
 (D, "  - With a box placed by eye: good in 3 of 6 real pictures, partly right in 3.",
     "  - With a box placed by eye: good in 3 of 6 real pictures, partly right in 3 (JUDGEMENT from\n    looking; pixel accuracy not measured, no true masks exist)."),
 (D, "- **Changed at 21:21:34:**", "- **Changed at 21:21:08 (in 07; written here at 21:21:34):**"),
 (D, "MEGANE, the 2026 paper and the 2024 paper never released their frames.",
     "No release was found of the frames of MEGANE, the 2026 paper or the 2024 paper."),
 (D, "shop product photos (terms forbid it)",
     "shop product photos (EyeBuyDirect's and Zenni's terms forbid it; Warby Parker's could not be read)"),
 (D, "- **Open material-estimation methods found** (MaterialGAN and others)",
     "- **Open material-estimation methods found** (MaterialGAN and others; SEARCH RESULT ONLY)"),
 (D, "(ISO/IEC 7810: new card 85.47 to 85.72 mm, about 0.17% at 95%)",
     "(ISO/IEC 7810: new card 85.47 to 85.72 mm, about 0.17% at 2 sigma, k = 2)"),
 (R+"03-scale-and-camera.md", "about 0.08% (1 sigma), about 0.17% (95%);", "about 0.08% (1 sigma), about 0.17% (2 sigma, k = 2);"),
 (R+"03-scale-and-camera.md", "about 0.18% (1 sigma), about 0.36% (95%).", "about 0.18% (1 sigma), about 0.36% (2 sigma)."),
 (R+"05-routes.md", "this scan is also in item 7's tier-1 test set and is now seen (P.2).",
     "this scan was in item 7's tier-1 test set and is now seen (P.2); the lead moved it to the tuning set at 21:21:08."),
 (R+"06-inventory.md", "the 2026 paper's 500 traced frames", "the 2026 paper's 500 trace measurements"),
 (R+"06-inventory.md", "the 95% lower bound on the true pass rate is 0.025^(1/10) = 69% (Clopper-Pearson,",
     "the two-sided 95% lower limit on the true pass rate is 0.025^(1/10) = 69% (one-sided: 74%) (Clopper-Pearson,"),
 (R+"07-accuracy-test.md", "would tighten the pass-rate bound from 69% to 83% if all pass (06 S, Clopper-Pearson arithmetic).",
     "would raise the two-sided 95% lower limit on the pass rate from 69% to 83% if all pass (one-sided: 74% and 86%; 06 S, Clopper-Pearson arithmetic)."),
 (R+"07-accuracy-test.md", "are about 215 CC BY Objaverse eyewear models (computer-made).",
     "are about 215 company-usable Objaverse eyewear models (217 under CC BY or CC BY-SA by item 6's counts; computer-made)."),
 (R+"09-appearance.md", "Item 6 did not search this (06, \"Not finished\").", "Item 6 did not search this (06 section F and the agent's hand-back)."),
 (R+"08-output-and-handover.md", "gives node extras as `userData`", "gives node extras as `userData` (together with the node's name)"),
 ("docs/02-RESEARCH-PLAN.md", "The same kind of check on r21 and r22 found 2 wrong claims and gave 49 corrections.",
     "The same kind of check on r21, r22 and r23 found 2 wrong claims and gave 49 corrections."),
]

def pat(old):
    return re.compile(r"\s+".join(re.escape(w) for w in old.split()))

by_file = {}
for f, o, n in FIX:
    by_file.setdefault(f, []).append((o, n))
bad = 0
for f, pairs in by_file.items():
    path = os.path.join(P, f)
    raw = open(path, encoding="utf-8").read()
    text, ok = raw, True
    for o, n in pairs:
        hits = pat(o).findall(text)
        if len(hits) != 1:
            print(f"SKIP FILE {f}: {len(hits)} matches for: {o[:70]}")
            ok = False
            break
        text = pat(o).sub(lambda m: n, text, count=1)
    if ok:
        open(path, "w", encoding="utf-8").write(text)
        print(f"{f}: {len(pairs)} corrections applied")
    else:
        bad += 1
sys.exit(1 if bad else 0)
