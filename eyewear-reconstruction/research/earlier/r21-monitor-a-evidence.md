# Monitor A: evidence and honesty check of research agent r21 (frame to 3D)

Started: 2026-12-12 19:08:04 (clock read with Get-Date)
Status: FINISHED 21:26 (clock read 21:26:08; r21 FINISHED 21:24; last full round 21:24 to 21:26)

Monitor A only reads r21's files and writes this file. It does not fix r21's files.
Checks: numbers against result files, ground-truth leak, protocol order, failed runs,
labels and words, the six subtopics and five measures. 27 rounds, 19:08 to 21:26.

## Summary (written 21:26; first typed as 21:27 without reading the clock, corrected)

SERIOUS findings (3):
- S1 (19:12): the measuring-floor numbers in P.8 / E.0 (Chamfer 0.057, H95 0.112, F 1.0) did not match the cited
  file (overwritten at 18:23: 0.079, 0.139, F 0.978). Cause: a bug in measure.py; P.8 change 2 says hidden true
  points leave recall and coverage only, but the code also removed them from the precision side. FIXED by r21
  (P.8 corrections and change 3, measure.py v2, all 35 judging runs, 16 tuning files and 7 floors re-measured
  into new `_v2` files, old files kept). Effect of the fix: Chamfer at most 0.03 mm, F-score at most 0.02,
  and no pass/fail decision changed.
- S2 (19:14): the J4 floor failed on the true model itself (A/B/DBL "not measurable", lens openings "missing",
  rim +49.4 mm) because its lens names were read as frame; not reported. FIXED (P.8 change 4, P.6 note; v2 J4
  floor with true labels: all present, dimension errors 0).
- S3 (21:25): S.5 says no file met the 3 MB / 150,000-triangle web budget; 12 of 35 did (all 8 M4 files, M2 and
  M5 on J2, i.e. the failed shapes). OPEN at 21:26 (sent to the lead).

No ground-truth leak was found: no method reads the true models, generator, truth files, held-out views
or masks. J4's printed size was written before any method ran and was taken from the true model, as disclosed.
Every freeze copy equals the script that made the judging results. Every judging frame was run once per
method and condition, except two cases r21 itself records: a diagnostic re-run of M1 J2 degraded with no
output, and a killed M5 J1-clean start with no output.

MINOR findings: about 30 over 27 rounds (records, labels, wording, v1-vs-v2 mixes, ranges). r21 fixed nearly all
within minutes, with dated notes and the old text kept. Still open: S.1 "3 weeks per order" placed beside the
patent; S.6 credit wording; line 738 stale ("still exists" for a deleted file); the first, failed pip install
not listed; memory readings hand-copied (disclosed); one trivial time range.

Checked and found correct: every number in R.1, R.1b, R.2, R.3, R.4, R.5, R.7, E.0, E.0b and E.1-E.6 against its
JSON / CSV, and the summary and W ranges; 35 of 35 SOURCE quotes found in `work/pages/`, including the ISO 12870
clause; 6 SEEN pictures opened and matching; all 35 judged files rendered; all lead orders of 19:24 done.
JUDGEMENT: the inputs of most judging runs were deleted in the final clean-up, so exact re-runs depend on
re-rendering.

Note: my small read-only scripts and snapshots in `work/monitor-a/` (check*.py, diff.py, quotes.py,
r21_snap_*.md, measure_snap_1928.py) were deleted at the end, as the brief asked. Where a round names one
of them, it shows how the check was done; the check reads only the result files named in that round.
"r21 file" below = `docs/research/r21-frame-to-3d.md`; line numbers are those of the version
read at the time given.

## Round 1 (19:08 to 19:17; r21 file read at 19:08, version of 18:58, and its new part at 19:16, version of 19:11)

### SERIOUS findings

**S1. The measuring-floor numbers do not match the file they cite (wrong number; old result overwritten).**
- Severity: SERIOUS.
- What r21 wrote: r21 file lines 273-276 (P.8 Change 1): "after the change the floor is 0.057 mm,
  H95 0.112 mm (`results/frame3d/floor/J1_vs_itself.json`)"; lines 364-366 (E.0): "Chamfer 0.057 mm,
  H95 0.112 mm, F-scores 1.0. Errors below about 0.06 mm (Chamfer) cannot be seen by this measure."
- What the evidence shows: `results/frame3d/floor/J1_vs_itself.json` (created 17:32:38, rewritten
  18:23:02 by `scripts/frame3d/run_floors.ps1`, log `logs/r21-floors.log`): chamfer_mm 0.079,
  h95_mm 0.139, hausdorff_mm 2.493, fscore_0.5 0.978, fscore_1.0 0.997 (precision_0.5 0.957).
  The 17:32 version with 0.057 no longer exists (overwritten; no copy found).
- Cause (my reading of `scripts/frame3d/measure.py` lines 400-428): protocol change 2 removes the
  hidden true points from `gp_dense` too, and `gp_dense` is the reference for PRECISION
  (`d_r2g = nn_dist(gtree_dense, gp_dense, rp_a)`). P.8 says the hidden points are left out "for
  geometry recall and for component coverage" only. So the code differs from the written protocol,
  and a perfect copy of J1 loses precision (0.957 at 0.5 mm) and gets a largest distance of 2.49 mm.
- Consequence: M1 J1 clean's "max 2.5 mm" (r21 file line 299) equals the floor's own Hausdorff
  (2.493 mm); that number says nothing about M1. Direction of the error: geometry numbers of a method
  that builds hidden surfaces are made WORSE, not better (no favour to r21's methods).
- Clock: found 19:12, sent to the lead about 19:16 (my message said "19:20": that time was written
  without reading the clock; the clock read 19:17:13 just after).

**S2. J4's floor check fails on the true model itself; not reported (hidden failure of a check).**
- Severity: SERIOUS (a failed self-check left out of the file), limited impact.
- What r21 wrote: E.0 reports only J1's floor and implies the measure is clean ("F-scores 1.0").
- What the evidence shows: `results/frame3d/floor/J4_vs_itself.json` (18:23:56): dims_recon A, B,
  DBL = null ("not measurable"), lens_opening_L and lens_opening_R "missing" (IoU 0.0),
  rim_thickness error +49.43 mm, for the true J4 measured against itself. `logs/r21-floors.log`
  line for J4 also prints `'lens_opening_L': 'missing', 'lens_opening_R': 'missing'`.
- Cause: `measure.py` `compare()` line 398 loads the reconstruction with labels "recon"; J4's lens
  parts are named "LensesExterior"/"LensesInterior" (capital L), so `is_lens` is false and the lenses
  count as frame; the openings are then closed.
- Impact: M1's J4 results are not affected (M1 names its lens parts lens_L / lens_R; its J4 summary
  shows openings "present"). Any J4 (and J3) output whose lenses are not marked (M2 "hull", M4
  "triposr", M5 tinted case) will get A, B, DBL "not measurable" by this rule (P.6 says so for
  unmarked files, but the file does not say it for J4 and the self-check shows it).
- Clock: found 19:14, sent to the lead with S1.

### MINOR findings

**m1. An M1 run at 17:38 is not in the tuning record.** r21 file line 380-381: "every run kept in
`results/frame3d/m1/tuning/tuning_log.csv`, 6 runs from 17:42 to 18:00"; line 277: change 2 came
"after the FIRST TUNING run of M1". Evidence: `results/frame3d/m1/tune/clean/T1.glb` (17:38:51),
`results/frame3d/eval/m1_tune_clean_T1/summary.json` (17:40:49: Chamfer 0.557 mm, F@1 0.796, older
params without ARM_SMOOTH and T_FRONT_acetate), `sheets/visual_m1_tune_clean_T1.png`. Tuning frame
only; it has no effect on judging. Clock 19:20.

**m2. M2 tuning failures not written as failures.** `results/frame3d/m2/tuning/tuning_log.csv` has
3 rows "FAILED: json.decoder.JSONDecodeError" (18:13:29-30, label smooth12, a quoting error), and
`logs/r21-tune-m2-smooth12.log` has "T2 clean MEASURE FAILED". r21 file E.2 (lines 395-411) does not
list the 3 failed rows; the measure failure is described as "ran over 5 minutes" (line 407) and its
T2 numbers come from the later re-measure (`smooth12/clean/T2_compare.json`, 18:35:22). Clock 19:20.

**m3. A judging frame was run a second time.** r21 file line 328: M1 J2-degraded error "re-read by a
diagnostic re-run into `work/frame3d-tmp/`, not counted". P.4 says once per method and condition.
It is disclosed in R.1 but not in P.8; the frozen code did not change (hash checked, below), the
re-run failed the same way and wrote no file (nothing found in `work/frame3d-tmp/`). Clock 19:20.

**m4. A measure change made after judging results is not in P.8.** The far-point change of
`measure.py` (18:33, r21 file lines 407-411) came after M1's (18:00-18:15) and M3's (18:30-18:32)
judging runs. It is in E.2, not in P.8 as P.8's own rule asks. Effect on M1 checked: comparing
`logs/r21-judging-m1.log` (old measure) with `results/frame3d/m1_judging_summary.csv` (new), only
the largest distance changed (J2 8.933 -> 8.962, J4 6.123 -> 6.17, J4 degraded 6.14 -> 6.163,
J3 8.527 -> 8.528, J3 degraded 8.52 -> 8.521); every other number is the same. Clock 19:20.

**m5. The pictures named as SEEN for the test set show T1 and J1 before their rebuild.** r21 file
lines 362-363: SEEN `sheets/gt_inputs_overview.png` (17:26:02) and `gt_views_check.png` (17:27:20).
The true T1 and J1 files were rewritten at 17:28:35 and re-rendered 17:28:37-17:28:54
(`logs/r21-render-capture-T1J1.log`). So these pictures show the earlier T1 and J1. (All before
17:30, so no protocol problem.) Clock 19:20.

**m6. M2b tuning: lens results not stated.** r21 file lines 419-423 give Chamfer, F@1, A, front depth.
`results/frame3d/m2b/tuning/base/backlit/T1_compare.json`: lens_L and lens_R "missing";
`T2_compare.json`: lens_L, lens_R, lens_opening_L, lens_opening_R "distorted", B +1.54, DBL -3.02.
Not stated beside the JUDGEMENT "the backlit capture fixes the missing thin metal" (which is true for
the rims: rim_L, rim_R "present" in T2). Clock 19:20.

**m7. Stale comment in the M4 script.** `scripts/frame3d/m4_triposr.py` lines 14-15 say "The printed
size is NOT used for scale". After the 19:10 freeze that is true again (P "PRINTED_SCALE": False,
line 53), so the comment is now right; between 18:56 and 19:10 it was wrong. No action needed. Clock 19:20.

**m8. M4 tuning runs missing from the tuning record.** `results/frame3d/m4/tuning/tuning_log.csv`
has 2 rows (18:59:08 "FAILED: ?", 19:03:57 ok). Not in it: (a) a T1 "printed" run that wrote
`printed/clean/T1.glb` at 19:01:09 (overwritten at 19:03:56); (b) the first tuning's T2 run, started
18:59:15 (`printed/clean/T2_m4_input.png` created then), no row; (c) the "camera" T1 run
19:08:24-19:10:26 (`camera/clean/T1_m4.json`, 122.8 s), not measured (no compare file), no row.
r21 file lines 465-467 and 477 explain the stops and cite 122.8 s (matches `camera/clean/T1_m4.json`),
but not (a). `logs/r21-tune-m4-printed.log` was overwritten at 19:02:47 (`run_tune.ps1` writes its
first line without -Append), so the first tuning's log is gone. Tuning frames only. Clock 19:20.

**m9. Numbers with no saved file.** r21 file lines 469-477: free RAM 0.17 GB, 4.26 GB resident,
6.1 GB private, 2.07 / 3.72 GB and 2.46 / 4.22 GB ("MEASURED by psutil inside the run"), committed
29.54 and 25.62 GB, C: 1.89 to 2.16 GB, "62.7 s and 71.5 s on idle runs". I found none of these
in `logs/r21-*`, `results/frame3d/m4/` or `work/frame3d-tmp/` (the psutil lines go to stderr, which
`tune.py` does not keep). The label MEASURED requires a named file. These are about the laptop's
cost, not about accuracy. Clock 19:20.

**m10. Small time wording in J4's printed size file.** `results/frame3d/gt/J4/printed.json`
"written" says "corrected at 17:35"; the file's last write time is 17:34:22. No effect (still
before the first method run at 17:38:51). Clock 19:20.

### Checked and found correct (round 1)

- Ground-truth leak, method code: `m1_parametric.py`, `m2_visual_hull.py`, `m2b_backlit.py`,
  `m3_features.py`, `m4_triposr.py`, `m5_hull_lenses.py` read inputs only through `capture_io.py`
  (product / ring / ring_backlit photos and plates; `cameras()` removes "heldout"; masks are never
  opened: `photo()` reads only `<view>_photo` and `<view>_plate`). No method opens `results/frame3d/gt/`,
  `gt_frames.py`, truth.json or held-out renders. Helpers `meshkit.py`, `glb_io.py`, `cameras.py` open
  no files except what they are given. M4 imports `measure.py` only for `front_projection()` and
  `openings()` on its own mesh (module level of measure.py reads nothing). M5 reads only its own
  hull output. `tune.py` refuses non-T frames (assert); it calls measure.py with the truth only after
  the method has finished.
- J4 printed size: `capture_io.py` PRODUCT J4 (66, 10, 158) = `gt/J4/printed.json` (written 17:34:22,
  before the first method run 17:38:51). It is the true model's measured A 66.40 / DBL 10.20 rounded,
  as P.2 discloses; the offsets (-0.40, -0.20) are of the same size as J1's built-in offsets.
- M1 used the printed size it should: in every M1 judging json, c_px x mm_per_px = 70, 70, 72, 76
  = printed A + DBL of J1, J2, J3, J4.
- Freeze checks (SHA-256): `m1_parametric.py` = `m1/m1_parametric_FROZEN_1801.py` (953B39F2...36E30,
  as r21 wrote); `m2_visual_hull.py` = `m2/..._FROZEN_1843.py`; `m2b_backlit.py` = `m2b/..._FROZEN_1859.py`;
  `m5_hull_lenses.py` = `m5/..._FROZEN_1859.py`; `m4_triposr.py` = `m4/..._FROZEN_1910.py` (frozen with
  PRINTED_SCALE False, as r21 file line 478 says). No script changed after its freeze.
- M1's judging params = frozen P = last tuning run's params (T_FRONT_acetate 40).
- Protocol order: M1 J outputs 18:01:00-18:11:59, after its freeze (18:00:45). Each J frame x
  condition has one output (creation time = last write time; one entry per frame in
  `logs/r21-judging-m1.log`). M3 J outputs 18:30:33-18:32:42 (script unchanged since 18:17:00; one
  T1 check run 18:17:31). M2 judging started 19:10:56, after its freeze 18:42:50. Degraded product
  photos for J frames were made 17:33-17:34 and not changed since. P.8 change 1 (17:33) and change 2
  (17:44) came before any judging run.
- R.1 numbers (M1, 8 blocks, every number) against `results/frame3d/m1_judging_summary.csv` and
  `eval/m1_judging_*/summary.json`: all match (time, Chamfer, H95, max, both F-scores, 8 dimension
  errors, components, IoU and SSIM min and mean, bytes, triangles, failed limits). J2 degraded FAILED
  with the same error text as the log (`logs/r21-judging-m1.log` lines 27-41). "Every part
  watertight" and "front in 3 pieces" for J1 clean match the summary's faults. All 7 render.log files
  show the 8 held-out images rendered. File-size range 5.9-13.6 MB and 243,616-566,540 triangles match.
- Materials (`results/frame3d/materials_m1.json`): J1, J2, J3 frame colours and J3 lens transmission
  match the r21 text.
- E.1 tuning numbers (A errors, Chamfers, temple 6.66 -> 3.26, failed thr40-30 T2 degraded) match
  `m1/tuning/tuning_log.csv`. E.2 M2 numbers (1.70 / 10.1; 6.41, recall@1 0.23, precision@0.5 0.99;
  temple -30; 3.45, 0.75, 1.70, 6.16; base smoothing 0.7) match the M2 compare and json files.
  E.3 M2b numbers match. E.4 M3 numbers (points, precision, coverage, keypoints, 13-16 s) match the
  8 `*_m3_eval.json` / `*_m3.json` files. E.5 M4 first run (77.2 s, 16.8 / 18.6 / 40.1 s, 18,288
  triangles, 439,928 bytes, Chamfer 3.29, H95 10.3, F@1 0.29, front width -16.7, A -10.95, IoU
  0.24-0.31) and tuning run 2 (A -1.40, DBL +1.25, front width +6.53, temple +27.6, overall depth
  +17.5, Chamfer 7.31, F@1 0.25) match. E.6 M5 numbers match. E.0: true models 15,652 to 25,212
  triangles and all parts watertight (floor files), J4 file 371,188 bytes, 164 pictures per frame
  (9 + 147 + 8) and 104 degraded (6 + 98) match the folders.
- SEEN pictures opened by me: `sheets/visual_m1_judging_clean_J4.png` (silver arms on M1, black
  printed arms on the true model, M1 lenses dark grey without the true colour: matches) and
  `sheets/visual_m4_tune_base_clean_T1.png` (small, lumpy, wavy arms, no lenses: matches).
- SOURCE quotes: 35 quotes from sections D and P searched in the saved copies under `work/pages/`
  (366 files written since 16:20): all 35 FOUND (Fittingbox pages, patents US9357204B2 and
  US11366343B2, arXiv 2408.05402, 2302.04868, 2602.16281, 2408.00653, UCL wire art, PoliTo visual
  hull, Khronos glTF, Jeeliz, Auglio, GlamAR, ZEISS, ISO 12870 sample). The ISO 12870:2016 clause 4.4
  text is at lines 330-332 of `work/pages/cdn.standards.iteh.ai/iteh-ISO-12870-2016-sample.txt`
  (r21 wrote 327-332: the clause starts at 326).
- Words: "accurate" and "realistic" appear only in the owner's question, a quote, or with "not reached";
  "pass" only in the limit rules; every result block says synthetic.
- Not yet checked: goal coverage per experiment (round at the end); M2 / M2b / M5 / M4 judging
  results (running since 19:10:56).

## Round 2 (19:18 to 19:19:30; r21 file version of 19:18:33) [heading first written "to 19:21" without reading the clock; corrected]

What r21 did after S1 and S2 (checked):
- P.8 now has a CORRECTION to change 1 (lines 285-289), Change 3 (bug fix, lines 290-301) and
  Change 4 (J4 floor labels, lines 302-304); the old text of change 1 (lines 272-275) and of E.0
  (lines 387-389) is kept and marked SUPERSEDED. The 18:23 floor numbers r21 now quotes (0.079,
  0.139, 2.49, 0.978, 0.997) match `floor/J1_vs_itself.json`. Correct.
- `results/frame3d/measure_v1_until_1917.py` (22,849 bytes, 18:33:56) is the old measure.py (same
  size and time as the v1 file read in round 1). Diff v1 -> v2 (`work/monitor-a/diff.py`): only
  (a) `gp_dense = gp_dense[~hid_d]` removed, (b) a `recon_labels` option (default "recon"; 6th
  argument), (c) a version tag in the output. Nothing else changed. Correct.
- `scripts/frame3d/remeasure_all.ps1` (19:17:55): new `_v2` files, nothing overwritten; floors with the
  true labels on both sides; judging folders skipped if a `_v2` file already exists; tuning GLBs.
  `evaluate.ps1`, `summarize.py`, `results_blocks.py` now write `_v2` names
  (`<method>_judging_summary_v2.csv`); `m1_judging_summary.csv` (18:58:05) not overwritten.
  Gaps seen in the script: (1) `results/frame3d/m1/tune/clean/T1.glb` (the 17:38 run, m1) is not
  under a `\tuning\` folder, so it will not be re-measured; (2) the tuning loop does not skip a
  `_v2` that already exists. MINOR.
- M2's judging started 19:10:56 with measure v1: J1 and J2 clean were measured with v1 (eval files
  19:11-19:17); measure.py v2 was written at 19:17:23, before J3 clean's measure. So M2's judging is
  measured partly with v1 and partly with v2 until `remeasure_all.ps1` runs. To check: every M2 J
  folder gets a `_v2` file. No remeasure log yet at 19:19:24.
- Not yet done at 19:19: the v2 floors (E.0b "when re-measured"); the sentence that unmarked lenses
  make A, B, DBL "not measurable" for J4 (grep: "not measurable" only at line 213, the protocol).
- M1's tuning GLBs were deleted at 19:12 (r21 file line 300, "disk clean-up order"); 8 GLBs remain
  under `results/frame3d/m1/` (7 judging + the 17:38 tune T1). The tuning numbers stay v1 only, as
  r21 says.

## Round 3 (19:20 to 19:23; r21 file version of 19:19:55; my snapshot `work/monitor-a/r21_snap_1920.md`)

- J4 / unmarked lenses: r21 file lines 248-253 (ADDED 19:19) now state that a model whose lenses are
  not marked and fill the openings gets A, B, DBL "not measurable" (a fail), and name M2, M5 (J3, J4),
  M2b and M4. Done as the lead asked.
- m8 (M4 runs): r21 file lines 547-554 (ADDED 19:19) list every M4 run in order, including the
  19:00-19:01:09 printed T1 run by hand (overwritten), a 19:01-19:02 memory test (output deleted) and
  the 19:08-19:10 camera run (not measured). This matches the file times I found
  (`printed/clean/T1.glb` created 19:01:09; `camera/clean/T1_m4.json` 122.8 s). Small detail: line 549
  says the first T2 "stopped at 18:59:30 before any output", but `printed/clean/T2_m4_input.png` was
  created 18:59:15 (the input crop only; no 3D output). No effect.
- m9 (numbers with no file): `results/frame3d/m4/memory_and_time_readings.json` (19:18:53, 19:19:45)
  now holds every reading of lines 534-543, and says plainly that they were read live and copied by
  hand at about 19:19, "not from a script that saved them at the time". The label at line 544 is
  corrected in brackets. Values checked: 0.167 / 4.26 / 6.12 GB, 2.07 / 3.72 and 2.46 / 4.22 GB,
  29.54 of 32.39 GB, 25.62 GB, C: 1.89 to 2.16 GB, 62.74 s, 71.52 s, 122.82 s: all match the text.
  Remaining weakness (MINOR, disclosed): hand-copied numbers, not script-saved.
- Still open at 19:20: v2 floors (E.0b); re-measure of M2 J1 and J2 clean (measured with v1).

## Round 4 (19:28 to 19:31; r21 file version of 19:28:03)

- New P.8 line (r21 file lines 323-325): "Speed-only change 19:27 ... results are the same by
  construction". Checked: diff of `measure.py` (19:27:57) against v1 shows one more line,
  `icp()` line 284: `dst_tree.query(cur, distance_upper_bound=trim)`. The next line keeps only pairs
  with d < trim (5 mm) as before; pairs beyond the bound come back as inf and are dropped either way.
  So the rigid fit is the same. Correct. (The output tag still says "v2"; the speed change has no effect
  on numbers, so that is acceptable.) My copy for later diffs: `work/monitor-a/measure_snap_1928.py`.
- Status line updated: M1 numbers marked "v1, to be re-measured"; re-measure "after the judging chain
  ends". Correct description of the state.
- M2 judging (`logs/r21-judging-m2.log`): J1-J4 clean and J1 degraded exit 0, J2 degraded running at
  19:28. One run per frame and condition so far. M2 J1 and J2 clean measured with v1, J3 onward with v2.

## Round 5 (19:38 to 19:40; r21 file version of 19:38:04, new section R.2 for M2) [heading first written "to 19:42" and finding times "19:40" without reading the clock; clock read 19:40:04 after]

- R.2 numbers checked against `eval/m2_judging_<cond>_<ID>/summary.json` (v1: J1, J2 clean) and
  `summary_v2.json` (the other 6), `m2/judging/<cond>/<ID>_time.json`, with
  `work/monitor-a/check_m.py`: every number written for the 7 finished blocks matches (times, Chamfer,
  H95, max, F-scores, dimension errors, "not measurable" A/B/DBL, components, IoU and SSIM min and
  mean, bytes, triangles). "IoU up to 0.974" for J4 clean matches V1 = 0.974. J1 and J2 clean are
  marked "v1 only so far", correctly (their `geometry_dims_components.json` has no version tag = v1;
  J3 onward carry "v2"). One run per frame and condition (`logs/r21-judging-m2.log`: 8 x "exit 0").
- MINOR (wording, 19:40): R.2 "Usable file: every M2 file is one closed surface" (r21 file, R.2 last
  item). The summaries say the single part "hull" is watertight but in 3 to 16 separate pieces
  (J1 clean 16, J2 clean 8, J3 clean 4, J4 clean 15, J1 deg 3, J2 deg 16, J3 deg 4, J4 deg 16). The
  weakest true words: "one closed part, in 3 to 16 separate pieces".
- MINOR (to recheck, 19:40): the same item gives "0.9 to 14.3 MB and 38,120 to 593,814 triangles";
  J4 degraded (`summary_v2.json` 19:37:57) is 14,406,644 bytes and 600,220 triangles, so the ranges
  should end at 14.4 MB and 600,220. The block for J4 degraded says "measurement running at 19:38";
  its summary was in fact written at 19:37:57.
- M2 J4's rim thickness +50.63 mm (+49.98 degraded) is labelled by r21 as a measuring artifact
  (JUDGEMENT, not checked further). It is counted as a FAIL of rim thickness in the summaries; it does
  not make M2 look better.
- Good practice seen: r21 says SSIM (0.955) "says little here" for the thin J2 frame and points to IoU
  (0.108). Correct reading of the numbers.

## Round 6 (19:44 to 19:46; r21 file versions of 19:39:41 and 19:43:38: a section list and a draft S.1)

- S.1 checked: "Premium from CAD" is in desk-a (lines 139-144, Fittingbox's CAD page quotes); "about
  30 seconds" and "cannot ensure quality rendering for thin-framed or rimless glasses" are quotes found in
  `work/pages/fittingbox.com/fittingbox-3d-from-photo.*` (round 1); "to two decimal places" found
  (round 1). M1 A and DBL within ±0.5 mm "on some frames": true for J1 clean, J1 degraded, J3 clean
  (`m1_judging_summary.csv`); A and DBL do not depend on the 19:17 bug (dimensions use no rigid fit and
  no hidden mask). "3 to 10%" for M3 coverage: files give 2.95% to 10.1%. Correct.
- MINOR (19:45, clock read 19:43:58 before this round): S.1 puts "about 3 weeks per order" beside the
  turntable of Fittingbox's patent. The source says "usually requires 3 weeks after reception of the
  frames" for the Standard / Premium service (desk-a 1.1, 1.2); the patent gives no time. Weakest true
  words: "the studio service: usually 3 weeks after the frames arrive (COMPANY CLAIM)".
- S.1 cites "R.3" for the backlit turntable keeping thin rims; R.3 is not written yet (M2b judging
  running: J1, J2 backlit exit 0 at 19:39:25 and 19:43:06). To check when R.3 appears.

## Round 7 (19:54 to 19:56; r21 file version of 19:53:35)

r21's answers to my round-1 MINOR findings (checked against the files):
- m1 (17:38 run): r21 file lines 517-521 (ADDED 19:19). Its numbers (Chamfer 0.557, H95 1.59, F@1
  0.796, front depth +2.61, rim +1.2) match `eval/m1_tune_clean_T1/summary.json`. Lines 522-527 (MARKED
  19:53) say the six M1 tuning runs were measured with v1 and their GLBs deleted at 19:12, so they stay
  "not re-measured". Correct and plain.
- m2 (M2 tuning failures): lines 546-547 now list the 3 JSONDecodeError runs and the T2 "MEASURE FAILED".
- m3 (second J2-degraded run): P.8 "Extra run" (lines 349-352). Done.
- m4 (18:33 measure change): P.8 "Change 5" (lines 344-348), including that M3's eval uses its own
  exact search (true: `m3_eval.py` uses cKDTree directly). Done.
- m5, m10 (pictures before the rebuild; printed.json wording): E.0 NOTE 19:19 (lines 484-488). Done.
- New lines 360-365: a stale line in `memory/already-on-this-pc.md` and hand-added rows in
  `logs/fetch-log.csv` for pages fetched with curl.exe (not through `scripts/fetch_page.py`), marked as such.
  Disclosed; not checked further (outside numbers and leaks).
- Still open: m6 (M2b lens results in E.3), R.3 for M2b (judging J1-J4 backlit done 19:39-19:49), v2 floors,
  re-measure of M2 J1/J2 clean and of all M1 judging results.

## Round 8 (20:04 to 20:07; r21 file version of 20:03:41, new E.7b)

- E.7b (decision 20:03): M5 is judged ONLY on J1 and J2 clean; M5 on J3, J4 and on degraded pictures
  "NOT RUN (time)". Reason given: for tinted lenses M5 adds nothing to M2 by design. Checked in
  `m5_hull_lenses.py` lines 57-82: lenses are added only when the product-page lens type is "clear";
  otherwise the output is M2's hull with an unused lens material. So M5 on J3/J4 would equal M2's
  geometry. The reason holds for J3/J4; it does NOT cover M5 degraded on J1/J2, which is simply dropped.
- MINOR (20:05, clock read 20:03:59 at the start of this round): this is a change of P.4 ("J1 to J4
  ... once per method and condition") after M2's results were seen; it belongs in P.8 with the old text
  kept, and every later comparison of methods must say that M5 was judged on 2 of 8 runs (the two
  frames it was built for), so M5 cannot be ranked against M1/M2/M2b/M4 on equal terms.
- `scripts/frame3d/switch_to_chain2.ps1` stops chain 1 after "end m2b" and kills an M5 python process
  "it may just have started". To check: whether a partial M5 J1-clean run from chain 1 exists in
  `logs/r21-judging-m5.log` before chain 2's run (that would be a second run of a judging frame and
  must be listed). `run_chain2.ps1`: M5 J1, J2 clean; M4 all frames, both conditions; then
  `remeasure_all.ps1`. M4 runs `m4_triposr.py`, which still equals `m4_triposr_FROZEN_1910.py`
  (hash checked round 2; recheck when M4 runs).
- M2b judging: J1-J4 backlit and J1-J3 backlit_degraded exit 0 (19:39 to 20:03:31). R.3 not written yet.

## Round 9 (20:07 to 20:08; r21 file version of 20:07:12)

- P.8 Change 6 (r21 file, after Change 5): the M5 cut is now in P.8, marked "made AFTER M2's judging
  results were seen", with M5 degraded J1 and J2 added back at 20:06 (4 of 8 runs), and the promise that
  every comparison says so. E.7b keeps the old text with a dated change note. My round-8 MINOR is
  answered. To check later: that comparisons in S and W do say "4 of 8".

## Round 10 (20:11 to 20:14; r21 file version of 20:10:34, new section R.3 for M2b)

- R.3 numbers checked against the 7 `eval/m2b_judging_<cond>_<ID>/summary_v2.json` and the time files
  (`work/monitor-a/check_m.py m2b backlit,backlit_degraded`): every number written matches (times,
  Chamfer, H95, max, F-scores, all dimension errors incl. J4's A -38.96 / B -38.56 / DBL -24.36 and rim
  +51.18, components, IoU and SSIM min and mean, bytes, triangles). Usable-file ranges 7.1-16.1 MB,
  295,372-670,260 triangles, "up to 5.4 times" (16.09 / 3) match, and J3 degraded (7,177,136 bytes,
  298,924 triangles) falls inside them. All 8 are measured with v2 (tag checked).
- Lens tint: J3 (0.701, 0.593, 0.443) and the clear lenses' 0.818 match `m2b/judging/backlit/J3_m2b.json`
  and `J1_m2b.json`, `J2_m2b.json`. True J3 (0.682, 0.500, 0.319) matches `materials_m1.json`.
- Freeze: `m2b_backlit.py` = `m2b_backlit_FROZEN_1859.py` (hash C61A3D06...), params in every judging
  json = the frozen P. One run per frame and condition (`logs/r21-judging-m2b.log`).
- SEEN `sheets/visual_m2b_judging_backlit_J2.png` opened by me: arms and bridge clear; the rims are
  there but very faint in the render; lenses show as rippled discs in V4. r21's words fit, but "faint
  rims" would be the weaker true word than "the whole thin frame is there".
- MINOR (clock read 20:10:45 at the start of this round): J4's lens tint from M2b is (1.0, 1.0, 1.0),
  i.e. fully clear (`m2b/judging/backlit/J4_m2b.json`, also degraded), for dark sunglass lenses; the
  lens-tint item in R.3 names J3, J1 and J2 only. And J4 backlit's nose pads are "distorted" in the summary
  but not listed in the J4 block. Wording / completeness only.
- J3 and J4 backlit_degraded: their blocks say "pending"/"running at 20:10"; J3's summary_v2 already
  exists, J4's run ended 20:07:38 (exit 0), measurement not yet written at 20:13. To recheck.

## Round 11 (20:13 to 20:14; r21 file version of 20:12:42)

- The killed M5 run I asked to watch for (round 8) happened and r21 recorded it at once ("KILLED RUN
  (recorded 20:13)"). Checked: `logs/r21-chain.log` "20:12:19 start m5"; `logs/r21-judging-m5.log` two
  "start" lines (20:12:19 and 20:12:29) and two gate lines for J1 clean (20:12:21, 20:12:33);
  `logs/r21-switch.log` "stopped child 29736 python.exe", "stopped chain 1048 at 20:12:27";
  `results/frame3d/m5/judging/clean` created 20:12:19 and empty at 20:13. All as r21 wrote.

## Round 12 (20:13 to 20:17; r21 file version of 20:13:16: R.3 completed, new section W)

- R.3 J3 and J4 backlit_degraded blocks: every number matches their `summary_v2.json` (J4: Chamfer
  1.414, H95 3.54, F 0.327 / 0.449, A -33.10, B -36.68, DBL -25.24, IoU 0.965, SSIM 0.711, 15,406,540
  bytes, 641,818 triangles).
- W checked number by number against R.1-R.3 and the files: J2 Chamfer 0.60 vs 7.38; M2b J1 A -0.30,
  DBL +0.40; front too deep 2.4-2.6 mm (2.37, 2.58); M2b F@1 0.45-0.85 (0.449-0.850); files 7-16 MB;
  M1 J1/J2/J3 Chamfer 0.22 / 0.24 / 0.33 and F@1 0.97 / 0.97 / 0.96 (v1, marked); M1 A within ±0.5 on
  "4 of 7" runs (J1 clean, J3 clean, J1 deg, J3 deg: correct); M1 1-2 s; M1 J4 Chamfer 1.09, F@1 0.63;
  arm length up to +6 mm (6.14); M4 T1 3.29 mm, 4.2 GB. All correct. W is labelled JUDGEMENT and says
  "synthetic", "NOT TRIED" for the fitted model and the screen-as-backdrop idea, and "M5 judged on 4 of
  its 8 planned runs" (my round-8 point). Good.
- MINOR wording (clock read 20:13:32 at the start of this round):
  (a) W.1 "J2: silhouette IoU 0.953 to 0.984 against 0.108": 0.953-0.984 is M2b's range over the 4 views,
  0.108 is M2's MINIMUM (M2's range is 0.108-0.230). Like with like: "min 0.953 against min 0.108".
  The M2 J2 Chamfer 7.38 in W.1 is a v1 number and is not marked v1 there.
  (b) W.1 "64 to 108 s per frame": the files give 63.4 to 107.8 s.
  (c) W.2 "every part a separate watertight piece": every part is watertight, but M1's front part is in
  3 separate pieces in 4 of 7 judging runs (summaries: J1, J2, J3 clean and J3 degraded).
  (d) W's opening line "No method passed every limit on any judging frame" was written before M4's and
  M5's judging results; true for M1, M2, M2b (checked: passed_all false in all their summaries). To
  recheck at the end.

## Round 13 (20:17; r21 file version of 20:16:45)

- Round-12 MINOR (a), (b), (c) and round-10 J4 lens tint: all corrected in the r21 file (W.1 now
  "minimum ... 0.953 against 0.108", the 7.38 marked v1, "63.4 to 107.8 s"; W.2 says the front is in 3
  pieces in 4 of 7 runs; R.3 J4 says the lens material came out fully clear (1, 1, 1)). Matches the files.
  (d) stays to recheck at the end.

## Round 14 (20:23 to 20:27; r21 file version of 20:23:16, new section R.4 for M5)

- R.4 numbers for M5 J1 clean, J2 clean, J1 degraded match their `summary_v2.json` and time files
  (Chamfer 0.389 / 7.362 / 0.432, H95 0.97 / 31.4 / 1.03, F@1 0.956 / 0.336 / 0.944, all dimension errors,
  components, IoU 0.965 / 0.108 / 0.949, SSIM, 47,530,292 / 1,435,252 / 47,490,644 bytes, 1,980,310 and
  1,978,682 triangles; "16 times the 3 MB budget" = 47.5 / 3 = 15.8). J2 degraded "pending" (its run ended
  20:21:42, evaluation running).
- M5's hull is M2's: M5 J1's dimension errors equal M2 J1 clean's exactly (A -0.40, B -0.98, DBL +0.45,
  ...), as expected from the same frozen `m2_visual_hull.py` (hash still = FROZEN_1843).
- MINOR (clock read 20:23:27 at the start of this round): R.4 J1 compares M5 (v2) with "M2 alone ... (R.2,
  J1 clean, v1): Chamfer 1.83 -> 0.39 mm, F@1 0.73 -> 0.96". It is marked v1, but v1 and v2 are not the
  same measure: v1 counted surfaces near hidden true parts as wrong, which raises M2's v1 Chamfer and lowers
  its F. Like with like needs M2 J1 clean's v2 numbers (coming from `remeasure_all.ps1`). The IoU part
  (0.51 -> 0.97) is not affected (IoU does not use the measure).
- Freezes rechecked at 20:24: m1, m2, m5 scripts still equal their FROZEN copies; `m4_triposr.py` still
  equals `m4_triposr_FROZEN_1910.py` (889072A4...). New helper `compare_methods.py` (19:31) reads only
  `summary_v2.json` and time files and writes `methods_overview_v2.json` (a new file; nothing overwritten).

## Round 15 (20:24 to 20:30; r21 file version of 20:24:01: S.2 to S.6 drafted, R.4 completed)

Checked and correct: S.2 M1 Chamfer 0.22-0.34 and F@1 0.96-0.97 (v1, J1-J3 both conditions);
backlit IoU 0.95-0.98 (M2b minimum IoU 0.953-0.979); front +2.4 to +2.6 mm; M3 3-10%. S.3 M1 lens width
within ±0.5 on 4 of 7 and bridge on 5 of 7 (DBL: J1c, J3c, J4c, J1d, J4d); M2b J1 (-0.30, +0.40); M2b
lens parts 2.8-3.2 mm too wide on J2 both and J3 degraded (2.86, 3.22, 2.78). S.4 frame colours, J3 tints,
SSIM range 0.71-0.97 (per-view SSIM over all 108 judged views: 0.711 to 0.979). S.5 sizes for M1, M2b,
M5 (47.5 MB, 1.98 M triangles). R.4 M5 J2 degraded (Chamfer 7.801, F@1 0.300, temple -34.5, IoU 0.067,
917,092 bytes, 38,120 triangles) matches its summary_v2; the SEEN M5 J1 sheet exists.

MINOR (clock read 20:24:28 at the start of this round):
- (a) Round-5 points still open: R.2 lines 513-514 and S.5 lines 77-78 say "one closed surface" and
  "M2 0.9 to 14.3 MB", "38,120 to 593,814 triangles". The files: the single hull part is watertight but
  in 3 to 16 separate pieces; M2 J4 degraded is 14,406,644 bytes and 600,220 triangles (so 14.4 MB,
  600,220). R.2 line 512 still says J4 degraded "measurement running at 19:38" although its summary_v2
  was written 19:37:57 (Chamfer 1.588, H95 5.09, F@1 0.407, IoU min 0.916, SSIM min 0.786).
- (b) S.3's M2b sentence names only J1 (inside ±0.5) and the 2.8-3.2 mm misses; it leaves out J3 clean
  (A +0.89, DBL -0.61) and J4 (A -38.96 / -33.10, the lens split failed). Fair count from the files: M2b
  lens width within ±0.5 mm on 2 of 8 runs, bridge on 2 of 8.
- (c) S.3 "JUDGEMENT: real size is solved best by measuring it in the capture (calibration target or a
  caliper ...)": neither a calibration target nor a caliper was tried here (N says NOT TRIED), and the
  calibrated-camera method met ±0.5 mm on 2 of 8 runs. "Solved" is too strong; e.g. "likely best handled
  by ... (NOT TRIED here)".
- (d) S.6 lists under "Lessons MEASURED" that "an aviator's double bridge gave a false opening"; R.2
  called it "probably ... JUDGEMENT, not checked further". I checked the files: in every J4 output with the
  artifact (M2 clean/degraded, M2b both, and the v1 floor) the false "opening" box is centred on x = 0,
  about 36-37 mm wide, between y = 40 and 55.5 mm, i.e. between the aviator's upper bar and its bridge
  (`eval/*J4*/geometry_dims_components_v2.json`, dims_recon.lens_boxes). So the statement is supported,
  but r21 should cite that box, not upgrade an unchecked JUDGEMENT to MEASURED.
- (e) S.2 "M5 fixed the clear-lens case on J1 (F@1 0.73 -> 0.96)": same v1-vs-v2 mix as round 14.
- (f) S.6 "(1) ... that test found a bug in my own code": the floor test's FILE showed it, but the
  mismatch was found by this monitor (P.8 change 3 says "found by the lead's checker"). Small credit
  wording only; no effect on numbers.
- Still pending: M4's judging (started 20:23:30), R.5, the v2 re-measure (R.1b), and the "no method met
  every limit" claims (S.2, W), which were written before M4's results.

## Round 16 (20:27 to 20:29; r21 file version of 20:27:34)

- Round-15 (a) to (e) corrected in the r21 file, with a dated correction note where text was replaced
  (R.2 "Corrected 20:27"). New numbers checked: M2 J4 degraded block (Chamfer 1.588, H95 5.09, max 7.5,
  F 0.265 / 0.407, front width +1.15, temple +2.22, front depth +0.98, overall depth +1.05, rim +49.98,
  IoU 0.916 (0.940), SSIM 0.786 (0.852), 14,406,644 bytes, 600,220 triangles): all match its summary_v2.
  Pieces per run (16, 8, 4, 15; 3, 16, 4, 16) match my round-5 list. S.3 "2 of 8" and "0.9 to 3.2 mm"
  match. The false-opening box (x -18.3 to +18.3, y 40.3 to 55.5) matches the file. S.3 now says caliper and
  calibration target were not tried. All correct.
- M4 judging: J1 clean exit 0 at 20:26:07 (153.8 s). (The "NativeCommandError" lines in
  `logs/r21-judging-m4.log` are TripoSR's stderr memory prints, not failures.)

## Round 17 (20:48 to 20:49; no change of the r21 file for 20 minutes)

- M4 judging (clean): J1-J4 exit 0 (20:26:07, 20:32:43, 20:38:30, 20:46:04; 138-154 s wall). Every
  `m4/judging/clean/<ID>_m4.json` says scale_from "camera" and PRINTED_SCALE false, i.e. the frozen 19:10
  setting; one GLB per frame (creation time = last write time). Degraded runs follow. R.5 not written yet.

## Round 18 (20:53 to 20:55; r21 file version of 20:52:42, new section R.5 for M4)

- R.5 M4 J1, J2, J3 clean: every number matches `eval/m4_judging_clean_<ID>/summary_v2.json` and the time
  files (J1 Chamfer 4.626, H95 15.4, max 35.7, F 0.121 / 0.222, A +0.52, B -4.02, DBL +1.25, front width
  +8.36, temple -21.2, front depth +1.39, overall depth -28.6, IoU 0.252 (0.294), SSIM 0.750 (0.785);
  J2 Chamfer 23.9, H95 95.8, F@1 0.046, all components missing, front width -33.5, temple -80.4, IoU 0.048;
  J3 Chamfer 3.970, H95 17.1, F@1 0.152, front width -15.7, temple -109.7, overall depth -14.7, IoU 0.352;
  bytes and triangles). J4 clean (pending in the text) is in its file: Chamfer 8.592, F@1 0.064, front
  width +12.73, IoU min 0.248, all openings missing.
- M4 J1 degraded exit 0 at 20:52:14. Chain 2 continues.

## Round 19 (21:00 to 21:02; r21 file version of 20:59:55: new status, E.7c chain 3)

- E.7c: chain 2 stopped during the EVALUATION of M4 J2 degraded; chain 3 (`scripts/frame3d/run_chain3.ps1`)
  evaluates that file again (no new method run), then runs M4 J3 and J4 degraded once, then the v2 re-measure.
  Checked: `m4/judging/degraded/J2.glb` and `J2_time.json` written 20:58:36-38 (one each, creation = last
  write); `eval/m4_judging_degraded_J2/` was empty at 21:01 (the stopped measurement wrote nothing);
  `logs/r21-chain3.log` "20:59:47 evaluate m4 J2 degraded". The script does not run M4 again on J1 or J2
  degraded. Consistent with the text; no second judging run of a method.

## Round 20 (21:00 to 21:04; r21 file version of 21:00:31: R.5 extended, new R.6)

- R.5 M4 J4 clean and J1 degraded: all numbers match their summary_v2 (J4: 8.592, 18.2, 31.8, 0.032 /
  0.064, front width +12.7, temple -13.3, overall depth -22.5, IoU 0.248 (0.432), SSIM 0.744 (0.775),
  1,026,308 bytes, 42,716 triangles; J1 degraded: 5.140, 16.3, 43.6, 0.111 / 0.213, A/B/DBL not measurable
  with lens_opening_R missing, front width +9.59, temple -8.75, front depth +2.08, overall depth -23.5,
  IoU 0.282, SSIM 0.731, 627,132 bytes, 26,088 triangles). "Usable file": 0.18-1.03 MB, 7,292-42,716
  triangles, pieces 2 / 17 / 25 / 1 / 1: match.
- R.6 SEEN: `sheets/final_J1.png` to `final_J4.png` exist (21:00:18-19). I opened `final_J4.png`: M1 right
  outline with silver arms; M2 dark and lumpy; M2b blue all over and lumpy; M4 dark, lumpy, thick arms; true
  model silver front, black printed arms, coloured lenses. r21's description matches the picture.

## Round 21 (21:07 to 21:09; r21 file version of 21:06:55)

- R.5 M4 J2 degraded (Chamfer 20.47, H95 38.3, F@1 0.023, all components missing, front width -38.6,
  temple -109.0, overall depth -50.4, IoU 0.005 (0.038), SSIM 0.893, 130,036 bytes, 5,322 triangles) and J3
  degraded (3.260, 14.0, 0.122 / 0.246, front width +6.37, temple -75.5, overall depth -16.6, IoU 0.439
  (0.510), SSIM 0.868, 528,252 bytes, 21,932 triangles) match their summary_v2. M4 J3 / J4 degraded ran
  once each (21:02:26 and 21:05:53, exit 0, 67.0 and 66.8 s).
- Trivial: the time note says "the clean runs took 135 to 154 s"; the clean runs took 138.3 to 153.8 s
  (135.4 and 130.7 s were degraded J1, J2). No effect.
- Next: the v2 re-measure (chain 3) has started; this is where the lead's order is checked.

## Round 22 (21:09 to 21:11; r21 file version of 21:08:38)

- R.5 M4 J4 degraded (Chamfer 4.351, H95 14.8, F 0.124 / 0.234, every component missing, front width
  +15.6, temple -22.8, overall depth -18.7, IoU 0.347 (0.499), SSIM 0.752, 1,064,512 bytes, 44,308 triangles)
  matches its summary_v2. S.2 and W.4 ranges for M4 (Chamfer 3.26-23.9, F@1 at most 0.25 (0.246), IoU min
  0.005-0.44, 0.13-1.06 MB, 67-154 s) match the 8 M4 summaries.
- W "No method passed every limit ... checked at 21:08:43 by reading all 35 judging summaries ... passed_all
  true in 0": I re-read them (`work/monitor-a/check_all.py`): 35 summaries (M1 7, M2 8, M2b 8, M5 4, M4 8),
  passed_all true in none. Correct (my round-12 point (d) is closed, pending M1's v2).
- Lead's order, floors: `floor/<ID>_vs_itself_v2.json` written 21:08:22-21:08:50 with measure v2 and the TRUE
  labels on both sides (recon_labels "gt" / "j4"). J1 v2: Chamfer 0.057, H95 0.112, max 0.228, F-scores 1.0;
  J2 0.043; J3 0.041; J4 0.059 with A, B, DBL errors 0.0 and every component "present" (the round-1 S2
  failure is gone); T1 0.053. The old v1 floor files are kept (not overwritten). Done as ordered; E.0b in the
  r21 file still to be written.

## Round 23 (21:09 to 21:12; r21 file version of 21:09:32, new E.0b)

- E.0b checked against the 7 `floor/<ID>_vs_itself_v2.json`: Chamfer 0.041-0.059 mm, H95 0.079-0.115 mm,
  maximum 0.157-0.236 mm, F-scores 1.000, every component present (J4 included), dimension errors 0 except
  front depth (J4 -0.01, T2 +0.01 when rounded), hidden share 0.5% (J4) to 9.8% (T1). All correct.
- Note on my own S1: under v2, M1 J1 clean's maximum is 2.443 mm (`eval/m1_judging_clean_J1/summary_v2.json`)
  against a v2 floor of 0.228 mm, so M1's maximum IS now a real error of M1. My round-1 remark that "max 2.5 mm
  says nothing about M1" was true for the v1 number only; r21's E.0b sentence is right.
- First v2 judging number: M1 J1 clean v2 Chamfer 0.204 (v1 0.219), H95 0.772 (0.847), F@0.5 0.896 (0.877),
  F@1 0.974 (0.970); dimensions, components and visual unchanged (as expected: they do not use the bug).
  Re-measure running (`logs/r21-remeasure-all-v2.log`).

## Round 24 (21:13 to 21:15; r21 file version of 21:12:52, new R.1b)

- R.1b (M1 re-measured with v2) checked against the 7 `eval/m1_judging_<cond>_<ID>/summary_v2.json`: every
  number matches (J1 clean 0.204 / 0.77 / 2.4 / 0.896 / 0.974; J2 0.233 / 0.47 / 9.0 / 0.953 / 0.974; J3 0.333 /
  0.78 / 8.5 / 0.926 / 0.959; J4 1.085 / 3.26 / 6.2 / 0.363 / 0.625; J1 deg 0.231 / 0.80 / 3.0 / 0.889 / 0.970;
  J3 deg 0.339 / 0.81 / 0.924 / 0.958; J4 deg 1.089 / 3.25 / 6.1 / 0.358 / 0.622), and the v1 values in brackets
  match R.1. "Pass or fail of every limit is the same as in R.1": the failed-limit lists of v1 and v2 are
  identical for all 7 runs. S.2 "0.20 to 0.34" and W.2 "0.20 / 0.23 / 0.33" updated correctly. The v1 summary
  files are kept beside the v2 ones.
- Lead's order, re-measure: M1 (7 runs) done 21:09-21:12; M2b and other post-fix folders skipped as "already v2";
  M2 J1 clean v2 done 21:12:35; M2 J2 clean and the tuning files still running.

## Round 25 (21:13 to 21:16; r21 file version of 21:13:28)

- R.2 M2 J1 and J2 clean now give v1 AND v2 numbers; v2 checked against `summary_v2.json` (21:12:35, 21:13:12):
  J1 Chamfer 1.824, H95 10.98, max 19.5, F 0.566 / 0.735, dimension errors, components, IoU 0.509 (0.614), SSIM
  0.885 (0.900), bytes, triangles; J2 Chamfer 7.362, H95 31.42, max 42.9, F@1 0.336, components, front width
  +0.70, temple +0.94: all match. The v1 files (`summary.json`, `geometry_dims_components.json` of 19:12-19:17)
  are kept beside the v2 files.
- The v1-vs-v2 mixes I flagged (rounds 14, 15 (e)) are gone: R.4 and S.2 now compare M2 v2 (1.824 / 0.735 /
  0.509) with M5 v2 (0.389 / 0.956 / 0.965); W.1 uses 7.36 (v2).
- S.3 new: M2 lens width and bridge within ±0.5 mm on 1 of 8 runs (J1 clean -0.40, +0.45), not measurable on
  6 of 8: matches the 8 M2 summaries (J1 degraded -0.85 / +0.95 is the 8th).
- My round-2 gap (1) is closed: `logs/r21-remeasure-all-v2.log` "21:13:35 tuning \results\frame3d\m1\tune\clean\T1.glb
  v2 done" (the 17:38 run is re-measured too).

## Round 26 (21:23 to 21:26; r21 file version of 21:22:41: new R.0 and R.7)

- R.0 (re-measure finished 21:22): `logs/r21-remeasure-all-v2.log` ends "done 2026-12-12 21:22:25", no "NOT RUN";
  16 tuning files re-measured (`results/frame3d/tuning_v2_list.json`, 16 entries). I compared every v1 / v2 pair
  (`work/monitor-a/check_tuning_v2.py`): largest Chamfer change 0.027 mm, largest F-score change 0.017, so
  r21's "at most 0.03 mm Chamfer and 0.02 in F-score" is right; its examples (M2 T1 1.700 -> 1.688, M2b T1
  1.008 -> 0.998, M5 T1 0.355 -> 0.346 and F@1 0.971 -> 0.970, M4 printed 7.311 -> 7.305, M1 17:38 run 0.557 ->
  0.541 and F@1 0.796 -> 0.803, M4 base = camera 3.280 / 0.296) all match.
- R.7 (side by side, v2): every Chamfer / F@1 pair for M1, M2, M2b, M5, M4 on J1-J4 both conditions matches the
  35 `summary_v2.json` files; times (M1 1.0-1.6 s, M2 24-43, M2b 63-108, M5 25-47, M4 67-154) match;
  "Chamfer <= 0.25 and F@1 >= 0.95 together only by M1 on J1 clean, J2 clean, J1 degraded" is correct;
  "35 of 35 PASSED ALL: no" correct. `methods_overview_v2.json` (21:13:32) was written after the last M2 v2
  file (21:13:12), so it holds v2 numbers.
- Lead's order, final check: (1) text corrected with the old kept: yes (P.8 correction, E.0 SUPERSEDED, dated
  correction notes); (2) measure.py fixed as P.8 says: yes (diff, round 2); (3) every existing GLB re-measured,
  old files kept under their names, new ones `_v2`: yes (35 judging, 16 tuning, 7 floors; v1 files still there
  with their old times); (4) J4 floor with true labels both sides: yes (all present, dimension errors 0);
  (5) unmarked lenses -> A, B, DBL "not measurable" stated: yes (P.6 note 19:19); (6) no cited result file
  overwritten since: `m1_judging_summary.csv` 18:58:05, `materials_m1.json` 18:15:32, v1 floors 18:23-18:24,
  all unchanged; new numbers went into new `_v2` files.

## Round 27, last full round (21:24 to 21:26; r21 file version of 21:23:50, Status "FINISHED 21:24")

**S3. S.5 of the summary says no file met the web budget; 12 of 35 did (wrong count).**
- Severity: SERIOUS (a wrong number in the owner's summary). It does not favour any method.
- What r21 wrote: r21 file S.5, lines 79-81: "None met the Khronos mobile web budget of 3 MB and 150,000
  triangles: M1 5.9 to 13.6 MB, M2 0.9 to 14.4 MB, M2b 7.1 to 16.1 MB, M5 up to 47.5 MB".
- What the evidence shows (`work/monitor-a/check_render.py` over the 35 `eval/*_judging_*/summary_v2.json`):
  within 3 MB and 150,000 triangles: M4 8 of 8 (130,036-1,064,512 bytes, 5,322-44,308 triangles; R.5 itself says
  "inside the web budget"), M2 2 of 8 (J2 clean 1,434,872 bytes / 59,732; J2 degraded 916,712 / 38,120), M5 2 of 4
  (the same J2 runs), M1 0 of 7, M2b 0 of 8. The within-budget files are the ones whose shape failed.
- Clock: found 21:25, sent to the lead at once.

Checked in this last round:
- Freeze hashes at 21:26: all five method scripts still equal their FROZEN copies (m1 18:00:45, m2 18:42:50,
  m2b 18:41:15, m5 18:14:43, m4 19:10:47); no method script changed after its judging. New helper scripts after
  21:00 (`floors_table.py`, `tuning_v2_list.py`) only read result files.
- All 35 judging folders: render.log shows the 8 held-out images and "loads_in_threejs" pass (S.4 "every file made
  here loaded and rendered" is correct).
- Every failure line in the 26 r21 logs (exit not 0, FAILED, Traceback, NOT RUN): M1 J2 degraded (in R.1, R.1b),
  M2 smooth12 "T2 MEASURE FAILED" (in E.2 since 19:19), the M4 runs stopped for memory (in E.5), the killed M5
  run (in E.7b). One not in the file: the first `pip install` for TripoSR's helpers failed with a network error
  (`logs/r21-pip-install.log` line 28, "Could not install packages due to an OSError ... getaddrinfo failed"),
  then a retry succeeded ("Successfully installed antlr4-python3-runtime-4.9.3 einops-0.7.0 omegaconf-2.3.0").
  MINOR (an install step, not a method run).
- Paths cited in the r21 file (`work/monitor-a/check_paths.py`): 73 of 82 exist; the 9 missing ones are all
  described as deleted or never made in section C / P.8 (work/frame3d-tmp, pip-cache, pylib, chrome profile,
  renders_degraded, the never-written diag folder, the HF cache that was checked NOT to exist) except one stale
  sentence: line 738 says `results/frame3d/m1/tune/clean/T1.glb` "still exists"; it was deleted at 21:23 with the
  other 16 tuning 3D files (section C). MINOR.
- JUDGEMENT on the clean-up (section C): the ring, backlit-ring and degraded input pictures were deleted at 21:23,
  after measuring. So the exact pictures that M2, M2b, M3, M4, M5 and the degraded runs judged no longer exist;
  r21 says `render.js` and `degrade.py` remake them from the kept true models. A GPU re-render may not be
  bit-identical, so an exact re-run of those judging runs is not guaranteed. The 3D outputs, all result files,
  the true models, the product and held-out pictures are kept. Not a finding against the results.
- Six subtopics and five measures: S.1-S.6 all written; every judged method block in R gives time, geometry,
  dimensions, components and visual numbers (M3: points only, judged on precision and coverage, with the reason
  "no dense step without CUDA"); materials measured for M1 (`materials_m1.json`) and M2b (lens tint); M2, M4, M5
  give one colour (stated). Not done, with reasons, in N: real frames, LPIPS, mesh reduction, caliper /
  calibration target, the fitted parametric model, M5 on J3/J4.
- Still open at the end (MINOR): S.1 "about 3 weeks per order" placed beside the patent turntable (round 6);
  S.6 "that test found a bug" (credit wording, round 15 f); line 738 stale; pip failure not listed; the
  hand-copied memory numbers (disclosed, round 3); time note "135 to 154 s" (round 21, trivial).

### Lead's order at about 19:2x (checked done in round 26)

r21 was told to: correct the floor text keeping the old; fix measure.py so hidden points leave only
the recall side and coverage; re-measure every existing GLB keeping the old result files under new
names; re-run J4's floor with the true labels on both sides; state that unmarked lenses make A, B,
DBL "not measurable" for J4; never overwrite a cited result file again.
