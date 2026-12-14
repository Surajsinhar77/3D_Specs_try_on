Status: FINISHED 21:32:56

Clean-up: `work/check-tmp/` (7 scripts, 9,915 bytes) and the empty `work/` folder deleted at 21:32:56;
no process of this checker left running (process list checked at 21:32:56). Kept as evidence: 3 page
copies `chk04-*` in `try-ON/work/pages/` (one failed GitHub API copy was deleted; its line stays in
`try-ON/logs/fetch-log.csv`).

# 04. Checker's verdicts on the eyewear-reconstruction research

Checker started after the lead's clock read 21:21:34 (brief). Read only; this is the only file written
(plus scratch scripts in `work/check-tmp/`, deleted at the end, and 3 page copies named `chk04-*` in
`try-ON/work/pages/`, kept as evidence). The lead applies the corrections.

Verdicts: CONFIRMED (the source or result file says it), PARTLY RIGHT, WRONG, UNSUPPORTED (no file or
page behind it). Every non-confirmed claim has an exact correction.

## S. Summary

**Counts (claims checked, then CONFIRMED / PARTLY RIGHT / WRONG / UNSUPPORTED):**
- docs/03-DECISIONS.md: 62 checked; 50 / 11 / 1 / 0.
- research/05-routes.md: 85 checked (every gate number in its summary and every run block against
  `verdict.json`, `measure.json`, `run.json`, `params.json`, logs, `truth_alignment.json`, `inspect.json`,
  `floor_truth_vs_itself.json`, `seg_results.json`, `metadata.json`); 80 / 3 / 2 / 0.
- research/06-inventory.md: 72 checked (40 quotes and licences against 33 saved page copies, 3 API
  facts fetched again, 29 numbers against `data/`, `data/SOURCES.md` and the GLB files); 65 / 5 / 1 / 1.
- research/01-first-result.md: 16; 16 / 0 / 0 / 0.
- research/02-input.md: 10; 9 / 0 / 1 / 0.
- research/03-scale-and-camera.md: 24 (both PDFs read with PyMuPDF; Sensors 2019 copy; EDID and
  printers re-run; all arithmetic); 23 / 1 / 0 / 0.
- research/04-parts-map.md: 9; 9 / 0 / 0 / 0.
- research/07-accuracy-test.md: 12; 11 / 1 / 0 / 0.
- research/08-output-and-handover.md with `results/08-handover/check_contract.json` and `app.js`: 12;
  11 / 1 / 0 / 0.
- research/09-appearance.md: 6; 5 / 1 / 0 / 0.
- docs/01-REVIEW-OF-OWNER-PLAN.md: 22 (every quote against its saved copy); 22 / 0 / 0 / 0.
- docs/02-RESEARCH-PLAN.md: 10; 9 / 1 / 0 / 0.
- **Total: 340 checked; 310 CONFIRMED, 24 PARTLY RIGHT, 5 WRONG, 1 UNSUPPORTED.**

**Every WRONG and UNSUPPORTED claim (details and exact corrections in section A):**
1. WRONG, docs/03-DECISIONS.md:115: item 2 "**Tested without the owner** on computer-made captures ...
   in exactly this mode": nothing was run in that mode (02-input 2.3 is a plan; 05 N "NOT TRIED").
2. WRONG, research/05-routes.md:252: "6 of the 12 yaw starts ended at psi 2.1 to 2.2": the log shows 5
   (and 6 at about 182 degrees, 1 at 103).
3. WRONG, research/05-routes.md:46-47: "Both are 2 to 6 times the 0.25 mm Chamfer limit": 5.6 and 5.0
   times.
4. WRONG, research/06-inventory.md:118-119: glasses_002 "about 125 x 168 x 75 raw units": computed with
   the wrong scale 0.0044; with the file's 0.0058109 it is about 95 x 128 x 57 (item 5 measured 127.5 x
   57.1 x 94.6 mm).
5. WRONG, research/02-input.md:51-54: "40 photos in all": 24 + 12 + 1 + 1 + 2 + 1 = 41.
6. UNSUPPORTED, research/06-inventory.md:606-607: "the three shops' terms forbid ...": Warby Parker's
   terms were never read (HTTP 403); only EyeBuyDirect's and Zenni's are confirmed.

**Honesty checks (brief point 5):**
- (a) Computer-made results: every route result in 03 and 05 says "computer-made renders of a real
  scan ... NOT real photos" in the same sentence or block heading. The one breach is item 2 in 03
  ("Tested", WRONG 1 above), which claims a test that never happened.
- (b) Summaries stronger than the evidence: the part model's "5 named parts" in 03 and 05 S leave out
  that the checklist marks bridge, temples and hinges MISSING; the hull's "every part present" hides
  "distorted". Corrections in A. No "validated", "works" or "passes" was found for a route; 03 and 07
  state THE GAP plainly.
- (c) JUDGEMENT numbers: 03 item 1 shows r21's choices and JUDGEMENT limits without labels; 03 item 5
  states the segmentation looks as findings; 05 P.2 puts a reading under SOURCE. Corrections in A.
- (d) Times: the stated fetch and run times match `try-ON/logs/fetch-log.csv`, file times and the logs
  to within 1 second; one mismatch: 03 dates the test-set change 21:21:34, 07 and 06 say 21:21:08.
- (e) SEEN or MEASURED without a file: OpenCV self-test, EDID, printer list and item 6's API answers
  have no kept output; the read-only ones were re-run and agree; three API facts were fetched again and
  agree (section B). The picture claims spot-checked by opening 2 pictures agree.

**Consistency across files:** test-set counts agree (07 and 03: test 25, tuning 11; the arithmetic 30
drawn = 10 + 20, plus Khronos and 5 scans, is right), but 05 S still says the scan is in the test set.
Limits: 01, 05 and 07 agree; 03 leaves out the computer-made gate-4 limit of 0.90. Item 6's scale:
corrected in D1 (21:21:08) but the extent in the same block still uses 0.0044.

**Not checked:** the Objaverse licence counts (278 objects; the 482 MB of metadata shards were deleted
and were not fetched again); ABO's 147,702 listings; Hugging Face, GitHub and PyPI facts other than the
three fetched again; the content of the r21/r22 claims beyond the lines cited (the earlier checkers
covered them); the 10 SEG crops and 6 route sheets not opened; 05's E: free-space numbers (past state);
whether the item-5 progress window PID 21664 is still running (not this checker's process).

## A. Non-confirmed claims, one block each

### docs/03-DECISIONS.md

**docs/03-DECISIONS.md:115 (Item 2) — WRONG**
- Claim: "**Tested without the owner** on computer-made captures of CC BY models in exactly this mode (never proof for real photos)."
- Evidence: nothing was rendered or run in item 2's capture mode. `research/02-input.md` 2.3 is titled "How this will be tested without the owner" (future). `research/05-routes.md` N: "Item 2's full capture (40 views with top, sides, straight front and back): not available here ... Results with 40 views: NOT TRIED." No result folder for item 2 exists.
- Correction: "**To be tested without the owner (NOT TRIED yet)** on computer-made captures of CC BY models in exactly this mode (computer-made pictures only; never proof for real photos)."

**docs/03-DECISIONS.md:23-24 (Item 1, gate 4) — PARTLY RIGHT**
- Claim: "**Agreement with real held-out photos:** IoU with 2 px tolerance at least 0.60 and mean edge distance at most 1.0 mm. SSIM never decides on its own."
- Evidence: `research/01-first-result.md` 1.3 gate 4 has TWO limits: real photos 0.60 + 1.0 mm (r22 A.5, JUDGEMENT) AND "On computer-made pictures with known cameras: silhouette IoU at least 0.90 (r21 P.7)". Item 5 judged its routes with the 0.90 limit (`scripts/05-routes/eval_route.py` line 63: `min(held) >= 0.90`). Read alone, 03 suggests the hull's held-out IoU 0.73 to 0.87 would pass gate 4.
- Correction: "**Agreement with held-out photos:** on real photos, IoU with 2 px tolerance at least 0.60 and mean edge distance at most 1.0 mm (r22's rule, JUDGEMENT); on computer-made pictures with known cameras, silhouette IoU at least 0.90 on each held-out view (r21 P.7). SSIM never decides on its own."

**docs/03-DECISIONS.md:11-31 (Item 1, limits) — PARTLY RIGHT (JUDGEMENT numbers not labelled)**
- Claim: "lens height B, boxed centre distance c, total front width, rim thickness, front depth: ±0.5 mm; ... wrap and pantoscopic angles: ±2 degrees; temple opening: ±3 degrees; nose-pad position: ±1.0 mm" and "at least 90% of first-scope test frames pass ... 95% intervals contain the reference in at least 90% of dimensions."
- Evidence: `research/01-first-result.md` labels each: B, front width, rim thickness, front depth = "r21's own choice"; c = "JUDGEMENT"; angles and pads = "JUDGEMENT"; success rates "(JUDGEMENT numbers)". Only A, d (±0.5) and l (±2.0) are ISO 12870. 03 labels only the ISO ones.
- Correction: after "front depth: ±0.5 mm" add "(r21's own choices and JUDGEMENT, not ISO)"; after "nose-pad position: ±1.0 mm" add "(all three JUDGEMENT starting values)"; after the success-rate bullets add "(JUDGEMENT numbers)".

**docs/03-DECISIONS.md:179-185 (Item 5, hull) — PARTLY RIGHT**
- Claim: "every part present but bridge, hinges and temples too fat"
- Evidence: `results/05-routes/route_a/try2_missk1/eval/verdict.json` parts: rim_R, rim_L, lens openings "present"; bridge, temple_R, temple_L, hinge_R, hinge_L "distorted" (coverage within 1 mm 0.617 to 0.793, `measure.json`; "distorted" = coverage 0.50 to 0.90, `measure_wrap.py` line 61). "Too fat" is the agent's reading of the overlay (05 R.A2, SEEN/JUDGEMENT).
- Correction: "rims and lens openings present; bridge, hinges and temples distorted (coverage 0.62 to 0.79 within 1 mm; the hull is fatter than the frame, JUDGEMENT from the overlay)"

**docs/03-DECISIONS.md:186-192 (Item 5, part model) — PARTLY RIGHT (omission makes it rosier than the file)**
- Claim: "5 named parts, lens openings right (IoU 0.94)" (no parts-checklist verdict, while the hull bullet has one)
- Evidence: `results/05-routes/route_b/try3/eval/verdict.json` parts: rim_R, rim_L "distorted" (0.609, 0.605); bridge (0.412), temple_R (0.427), temple_L (0.430), hinge_R (0.384), hinge_L (0.399) "missing"; lens openings "present" (0.937, 0.944).
- Correction: "5 named parts; parts checklist: lens openings present (IoU 0.94), rims distorted (coverage 0.61), bridge, temples and hinges missing by the checklist (coverage 0.38 to 0.43) although they overlap the real ones in the pictures (SEEN)"

**docs/03-DECISIONS.md:182 and 190 (Item 5, temple numbers) — PARTLY RIGHT**
- Claim: "temple +3.10 mm" (hull) and "temple +19.9" (part model); "front width -6.17 (cat ears not modelled)"
- Evidence: `research/05-routes.md` P.2: the temple number is r21's L15 rule, "NOT the ISO temple length" (truth 38.49 mm on a 94.6 mm deep frame). R.B3: front width fails because of "the cat ears' outer tips and the hinge blocks"; the model has neither.
- Correction: "temple (r21's L15 rule, not the ISO length) +3.10 mm" and "+19.9 (L15 rule)"; "front width -6.17 (cat ears and hinge blocks not modelled)".

**docs/03-DECISIONS.md:198-201 (Item 5, segmentation) — PARTLY RIGHT**
- Claim: "With a box placed by eye: good in 3 of 6 real pictures, partly right in 3."
- Evidence: `research/05-routes.md` SEG.4: "these are judgements from looking, not numbers" (no true masks; pixel accuracy not measured). Numbers in `seg_results.json` are only shares and timings.
- Correction: "With a box placed by eye: good in 3 of 6 real pictures, partly right in 3 (JUDGEMENT from looking; pixel accuracy not measured, no true masks exist)."

**docs/03-DECISIONS.md:151-152 (Item 7, time of the change) — PARTLY RIGHT**
- Claim: "**Changed at 21:21:34:** OmniObject3D glasses_002 ... moved from the test set to the tuning set (test 25, tuning 11)."
- Evidence: `research/07-accuracy-test.md` line 42: "[CHANGED by the lead at 21:21:08 ...]"; `research/06-inventory.md` line 150: "CORRECTED by the lead at 21:21:08 (clock read in the same command ...)". 21:21:34 is the clock read before the checker's brief and the mtime of 03 itself. Counts 25 / 11 are right (30 drawn = 10 tuning + 20 test; + Khronos + 5 scans; one scan moved).
- Correction: "**Changed at 21:21:08 (in 07; written here at 21:21:34):**"

**docs/03-DECISIONS.md:84-85 (Item 6) — PARTLY RIGHT**
- Claim: "MEGANE, the 2026 paper and the 2024 paper never released their frames."
- Evidence: `research/06-inventory.md` N1 to N3: "Not released = not found by me; a request to the authors was not made"; the 2026 paper "500 measurements", "1,002 images" with no access statement.
- Correction: "No release of the frames of MEGANE, the 2026 paper or the 2024 paper was found (item 6 agent, 20:35; authors not asked)."

**docs/03-DECISIONS.md:98 (Item 6) — PARTLY RIGHT**
- Claim: "shop product photos (terms forbid it)"
- Evidence: 06 N16: EyeBuyDirect and Zenni terms read and quoted (confirmed in `try-ON/work/pages/www.eyebuydirect.com/i6-eyebuydirect-terms.txt`, `www.zennioptical.com/i6-zenni-terms2.txt`); Warby Parker "refused, HTTP 403 ... not read".
- Correction: "shop product photos (EyeBuyDirect's and Zenni's terms forbid it; Warby Parker's could not be read)"

**docs/03-DECISIONS.md:169-170 (Item 9) — PARTLY RIGHT**
- Claim: "**Open material-estimation methods found** (MaterialGAN and others) are for near-flat samples lit by a flash, not thin 3D frames: not used."
- Evidence: `research/09-appearance.md` 9.2: the MaterialGAN quote is "SEARCH RESULT ONLY" (page not opened); one search; the others are named only.
- Correction: "**Open material-estimation methods found by one search** (MaterialGAN and others; SEARCH RESULT ONLY) are for near-flat samples lit by a flash, not thin 3D frames: not used (JUDGEMENT)."

### research/05-routes.md

**research/05-routes.md:252-253 (R.B1, pose search) — WRONG**
- Claim: "6 of the 12 yaw starts ended at psi 2.1 to 2.2 degrees with the lowest loss (7.98 px), the others at 182 degrees (10.0 px) or 103 degrees (15.5 px)."
- Evidence: `logs/05-route-b-try1.log`: starts 0, 30, 60, 300, 330 -> psi 2.1 to 2.2, loss 7.976 to 7.978 (5 starts); 120, 150, 180, 210, 240, 270 -> psi 181.8 to 183.3, loss 10.040 to 10.144 (6 starts); 90 -> psi 103.1, loss 15.515 (1 start). Same in `05-route-b-try2.log`.
- Correction: "5 of the 12 yaw starts ended at psi 2.1 to 2.2 degrees with the lowest loss (7.98 px), 6 at about 182 degrees (10.0 to 10.1 px) and 1 at 103 degrees (15.5 px)."

**research/05-routes.md:46-47 (S) — WRONG**
- Claim: "Both are 2 to 6 times the 0.25 mm Chamfer limit."
- Evidence: Chamfer 1.404 mm (route A try 2) and 1.243 mm (route B try 3), `eval/verdict.json`: 1.404 / 0.25 = 5.6; 1.243 / 0.25 = 5.0.
- Correction: "Both are about 5 to 6 times the 0.25 mm Chamfer limit (5.6 and 5.0)."

**research/05-routes.md:38-39 (S, alternative) — PARTLY RIGHT**
- Claim: "Five named parts (rims, bridge, two temples), real lens openings (IoU 0.94)"
- Evidence: same as the item-5 block above: by the checklist, bridge, temples and hinges "missing" (0.38 to 0.43), rims "distorted" (0.61) (`route_b/try3/eval/verdict.json`; R.B3 says so, the summary does not).
- Correction: "Five named parts (rims, bridge, two temples), real lens openings (IoU 0.94); by the parts checklist the rims are distorted (0.61) and the bridge, temples and hinges missing (0.38 to 0.43)"

**research/05-routes.md:56-57 (S, limits) — PARTLY RIGHT (stale after 21:21)**
- Claim: "this scan is also in item 7's tier-1 test set and is now seen (P.2)."
- Evidence: 07 line 42, changed 21:21:08: glasses_002 moved to the tuning set (test 25, tuning 11).
- Correction: "this scan was in item 7's tier-1 test set; since it is now seen, the lead moved it to the tuning set at 21:21:08 (07 7.2)."

**research/05-routes.md:130-131 (P.2) — PARTLY RIGHT (JUDGEMENT under a SOURCE label)**
- Claim: "The dataset's own metadata gives an "all_view_alpha_consistency_median" of 0.858, which also says the two are not perfectly aligned (SOURCE, metadata.json)."
- Evidence: the number is in `data/omniobject3d-glasses/glasses_002/metadata.json` ("all_view_alpha_consistency_median": 0.858154296875); what the field measures is not documented in that file, so "which also says the two are not perfectly aligned" is a reading.
- Correction: "... a value of 0.858 (SOURCE, metadata.json); that this field shows the misalignment is my reading (JUDGEMENT; the field is not documented)."

### research/06-inventory.md

**research/06-inventory.md:118-119 (D1, extent) — WRONG**
- Claim: "Extent of glasses_002 in render units 0.5495 x 0.741 x 0.3316, so about 125 x 168 x 75 raw units (my arithmetic ...)"
- Evidence: the arithmetic used the wrong scale 0.0044113 (corrected at 21:21:08 in line 150, but this line was not). With the file's "scale": 0.005810900147511153 (`metadata.json`): 0.5495 / 0.0058109 = 94.6, 0.741 / 0.0058109 = 127.5, 0.3316 / 0.0058109 = 57.1. Item 5 measured the truth at 127.53 x 57.05 x 94.60 mm (`results/05-routes/truth_alignment.json`, "truth_extent_mm_project_xyz"), which agrees.
- Correction: "so about 95 x 128 x 57 raw units (0.5495, 0.741, 0.3316 divided by the file's scale 0.0058109; my arithmetic; raw units assumed mm: JUDGEMENT; item 5 measured 127.5 x 57.1 x 94.6 mm)."

**research/06-inventory.md:606-607 (N16 heading) — UNSUPPORTED (for Warby Parker)**
- Claim: "NOT USABLE (the three shops' terms forbid copying, commercial use and robots)"
- Evidence: lines 621-622 of the same block: "Warby Parker terms: refused, HTTP 403 ... not read". The EyeBuyDirect and Zenni quotes are confirmed in their saved copies.
- Correction: "NOT USABLE (the terms of EyeBuyDirect and Zenni forbid copying, commercial use and robots; Warby Parker's terms could not be read, HTTP 403)"

**research/06-inventory.md:71 (S) — PARTLY RIGHT**
- Claim: "Code and models, all CPU-capable by their makers' pages, none run here except OpenCV"
- Evidence: C1 (SAM 2.1): "CPU: not stated as a requirement in the lines read"; C4 BiRefNet CPU only via rembg's "CPU support". Also "none run here" is now outdated: item 5 ran EfficientSAM-Ti on this CPU (05 SEG.3).
- Correction: "Code and models, CPU-capable by their makers' pages except SAM 2.1 (CPU not stated in the lines read); none run in this item except OpenCV (item 5 later ran EfficientSAM-Ti on this CPU: 1.6 to 2.7 s per image)"

**research/06-inventory.md:32-34 (S, Clopper-Pearson) — PARTLY RIGHT (wording)**
- Claim: "if all 10 pass, the 95% lower bound on the true pass rate is 0.025^(1/10) = 69% (Clopper-Pearson ...); with 20 test frames it is 83%."
- Evidence: arithmetic checked: 0.025^(1/10) = 0.692, 0.025^(1/20) = 0.832. 0.025 is the lower tail of a TWO-sided 95% interval (one-sided 97.5%). A one-sided 95% lower bound would be 0.05^(1/10) = 74% and 0.05^(1/20) = 86%.
- Correction: "the lower end of the two-sided 95% Clopper-Pearson interval is 0.025^(1/10) = 69%; with 20 test frames it is 83%." (same wording fix in 07 line 52: "two-sided 95% lower limit".)

**research/06-inventory.md:22 (S) — PARTLY RIGHT**
- Claim: "the 2026 paper's 500 traced frames"
- Evidence: the paper (`try-ON/work/pages/arxiv.org/arxiv-html-2602.16281-submm-frame.txt`, line 64): "A new dataset with 500 measurements (4 images for each one)"; how many distinct frames is not stated in the lines read.
- Correction: "the 2026 paper's 500 trace measurements"

**research/06-inventory.md:48-49 (S) vs 552 (N12) — PARTLY RIGHT**
- Claim: "seen for one EyeBuyDirect product re-uploaded to Hugging Face: 5 product photos"
- Evidence: N12: the folder lists `mt6960_0.jpg` to `_3.jpg` and `_m0.jpg` (5 files), but "What I saw (3 photos of product "mt6960", 20:17)". The photos were deleted; nothing kept.
- Correction: "seen for one EyeBuyDirect product re-uploaded to Hugging Face: 5 product photos listed, 3 opened"

**research/06-inventory.md:177-178 (D2) — PARTLY RIGHT**
- Claim: "So 4 of 5 come out at a plausible real size if read as mm (or m), and one is 8 units wide (not real size)."
- Evidence: the same block's table gives "Black Round Glasses" 0.008 x 0.0027 x 0.0081 in world units (node transforms applied); 8.0 x 2.7 x 8.1 is the size in file units before the node scales (line 171).
- Correction: "and one is 0.008 world units wide (8 file units before its node scales): not real size either way."

### research/02-input.md

**research/02-input.md:51-54 — WRONG (arithmetic)**
- Claim: "an orbit of 24 photos ...; an orbit of 12 photos ...; 1 straight front view, 1 straight top view, 1 view from each side, 1 from behind; 40 photos in all."
- Evidence: 24 + 12 + 1 + 1 + 2 + 1 = 41. (03 says "About 40 photos", which is acceptable; 04 line 11 and 05 repeat "40".)
- Correction: "41 photos in all" (or drop one orbit photo to make it 40).

### research/03-scale-and-camera.md

**research/03-scale-and-camera.md:78-84 (R2) — PARTLY RIGHT**
- Claim: "new card: ±0.125 mm on 85.6 mm, about 0.08% (1 sigma), about 0.17% (95%)" and "lines 375 to 445 of the text"
- Evidence: ISO/IEC 7810 values confirmed in the PDF (PyMuPDF text, lines 370-445 and 506-510: 85,72 / 85,47 / 54,03 / 53,92; returned 85,90 / 85,37 / 54,18 / 53,82; nominal "85,60 mm ... by 53,98 mm" line 301). 0.125/√3/85.6 = 0.084% ✓. "0.17%" is 2 sigma (coverage factor k = 2); the actual 95% interval of a uniform distribution is ±0.95 x 0.125 mm = 0.14%. The used-card 0.36% is also 2 sigma. The quoted clause starts at line 370, not 375.
- Correction: "about 0.08% (1 sigma), about 0.17% (U95 taken as 2 sigma, k = 2)"; "used card: about 0.18% (1 sigma), about 0.36% (2 sigma)"; "lines 370 to 445 and 506 to 510 of the text". (03-DECISIONS line 47 "about 0.17% at 95%" -> "about 0.17% (2 sigma)".)

### research/07-accuracy-test.md

**research/07-accuracy-test.md:33-34 — PARTLY RIGHT**
- Claim: "List the Objaverse 1.0 "spectacles" and "sunglasses" objects under CC BY or CC BY-SA (06 D2: about 215)."
- Evidence: 06 D2: 112 + 103 = 215 under CC BY, plus 2 under CC BY-SA = 217.
- Correction: "(06 D2: 215 under CC BY plus 2 under CC BY-SA, 217 in all)". (Line 52: see the Clopper-Pearson wording above.)

### research/08-output-and-handover.md

**research/08-output-and-handover.md:103 and 105 — PARTLY RIGHT**
- Claim: "`rim_L` found as a mesh, width 0.03 m (metres kept), `userData` {label: MEASURED}"; "`anchor_nose_L` ... `userData` {label: INFERRED, rule: symmetry}"
- Evidence: `results/08-handover/check_contract.json`: "rim_userData": {"name": "rim_L", "label": "MEASURED"}; "anchor_userData": {"name": "anchor_nose_L", "label": "INFERRED", "rule": "symmetry"}. The reader adds the node name to userData. Everything else (revision "160", width 0.03, position, quaternion [0, 0.707107, 0, 0.707107], asset extras) matches. Note: the check used a tiny hand-built GLB, not a project output.
- Correction: "`userData` {name: rim_L, label: MEASURED} (the reader adds the name)"; "`userData` {name: anchor_nose_L, label: INFERRED, rule: symmetry}".

### research/09-appearance.md

**research/09-appearance.md:34 — PARTLY RIGHT**
- Claim: "Item 6 did not search this (06, "Not finished")."
- Evidence: 06 has no section "Not finished"; the line is in 06 F: "Material / BRDF estimation from a few photos on CPU with a company licence: not searched in this item (time spent on data first; left to item 9's short check)."
- Correction: "Item 6 did not search this (06 F: "not searched in this item ... left to item 9's short check")."

### docs/02-RESEARCH-PLAN.md

**docs/02-RESEARCH-PLAN.md:45-46 — PARTLY RIGHT**
- Claim: "The same kind of check on r21 and r22 found 2 wrong claims and gave 49 corrections."
- Evidence: try-ON CLAUDE.md: checker v9 on r21: 2 wrong, 24 corrections; checker v10 on r22 AND r23: 0 wrong, 25 corrections. 24 + 25 = 49, but 25 of them include r23.
- Correction: "The same kind of check on r21, r22 and r23 found 2 wrong claims and gave 49 corrections."

## B. Observation (no verdict; for the lead)

- The truth file of item 5 is the mirror's simplification of the raw scan (1,198,976 faces to 100,000). `metadata.json` "mesh_point_metrics" gives "target_to_source_median": 0.00311 and "p95": 0.00643 (render units; x 172.09 mm per unit = about 0.54 mm and 1.1 mm). What these two point sets are is not documented (one may be the sparse 16,384-point cloud, which would inflate them), so this is not a finding, but 05's floor test (Chamfer 0.042 mm) only checks the scorer against itself, not the truth's fidelity to the real object. 05 already says "the scan's own accuracy unknown"; it could add this number as a possible extra reference error of the order of the 0.25 mm Chamfer limit (JUDGEMENT).
- "SEEN" claims spot-checked by opening the pictures: `route_b/try3/eval/sheet_heldout.png` (IoU labels 0.717, 0.709, 0.658, 0.678; green cat ears left over; red at temple ends) and `seg/lerobot_t3_auto.png` (the mask is the table; the glasses are left out): both as written.
- Item 6's API-based facts (GitHub licences, Hugging Face "gated" flags and file sizes, PyPI wheels, Objaverse counts) have no kept evidence: the API answers were deleted at the end (06 C2). Spot-checked again today: SAM 2.1 tiny model.safetensors 155,908,064 bytes (HF tree API) ✓; LeRobot manipulate_glasses "license:apache-2.0", "gated":false ✓; MobileSAM LICENSE "Apache License Version 2.0" ✓ (copies `try-ON/work/pages/huggingface.co/chk04-*.txt`, `raw.githubusercontent.com/chk04-mobilesam-license.txt`). EfficientSAM sizes and licence are confirmed by item 5's own download log.
- MEASURED items without a kept output were re-run read-only: EDID gives "maker LEN product 40A9 texts [NV140FHM-N4U] DTD 1920x1080 px image 309 x 174 mm" and a Samsung C24F390; Get-Printer lists "OneNote (Desktop) - Protected | OneNote (Desktop) | Microsoft Print to PDF"; cv2 4.12.0 with every listed function present. All as written.

## Applied by the lead (21:37:30)

All 6 WRONG/UNSUPPORTED corrections and the partly-right corrections were applied with
`scripts/apply_check04.py` (29 replacements, each matched exactly once) and 7 single-line edits (41 photos in
04, 07 and 03; item 5's parts checklist in 05 S; SAM 2.1's CPU note, the 3 of 5 product photos, and
0.008 world units in 06). The truth-mesh note was added to 07 section 7.5 at 21:35:08. Not applied: the
label of one reading in 05 P.2 (minor). Old wording is kept where a correction marks a WRONG statement.
