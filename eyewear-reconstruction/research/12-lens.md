Status: LENS COMPLETE and RE-LOCKED 2026-12-15 12:39 after the Romy repair (section 10). First locked 2026-12-14.

# 12. Lens: input, output, how we judge it

Why the lens first: see `docs/05-ROOT-CAUSE-OF-FAILURE.md` and the chat of 2026-12-14. Its sizes are in
the seller data; its shape comes from the front photo (shape only, no mm); front, hinge, temple and nose
pads all connect to lens + bridge. Order after the lens: lens + bridge, front, hinge, temple, nose pads,
depth and curve, look.

Words: "spec" = one pair of glasses. Never a photo.

Rule (mistake 37): millimetres come from DATA, never from photo pixels. The photo gives shape and
ratios (no units) only. A missing value gets a labelled guess.

## 1. Minimum input (per spec)

1. One front photo, whole spec inside the picture, not cut at the edges. Gives the lens shape.
2. Lens width, mm, from the seller.
3. Bridge width, mm, from the seller. Gives the gap between the two lenses.

Used if present (not required):
1. Lens height, mm, from the seller. If missing: photo height-to-width ratio (no units) times lens width.
   If present: it checks that ratio.
2. Side or three-quarter photo: lens glass (clear, tinted, none).
3. Total width, mm, from the seller: used only for the conflict check, never as the scale.

Cannot be got from the minimum: lens thickness (labelled guess), lens curve (needs a top view).

## 2. Data we have (paths)

29 specs, one `sizes.json` and its photos per folder:
1. `eyewear-reconstruction/data/shop-frames/eyebuydirect/<spec>/` (11 specs)
2. `eyewear-reconstruction/data/shop-frames/zenni/<spec>/` (8 specs; numbers written as text, e.g. "125 mm / 4.9 in")
3. `eyewear-reconstruction/data/shop-frames-fresh/eyebuydirect/<spec>/` (10 specs)

All 29 have a front photo, lens width and bridge width (to be re-checked in step 1 below).
Known problem: some Zenni front photos are cut at the photo edge (item 10: zenni-125221, zenni-2018921,
zenni-220421, zenni-2025621 at the side edge; in the chat Claude said "3", the item 10 record says 4;
step 1 recounts). Internal R&D use only; no photo goes into any report.

## 3. Expected output (per spec)

1. Lens width, mm. Source: seller.
2. Lens height, mm. Source: seller, or photo ratio x lens width (labelled).
3. Lens shape: outline curve, from the front photo, fitted to the width and height above.
4. Lens position: gap between lenses = bridge width (seller).
5. Lens glass: clear / tinted / none (photo); thickness about 2 mm (GUESS, labelled).
6. Source label on every value: SELLER / PHOTO SHAPE / GUESS.
7. Conflict flag: do the seller numbers disagree (e.g. total width too small for lens + bridge + lens
   plus two rims)?

## 4. How we judge it

1. Lens width and bridge: seller numbers go in directly, so they are not tested.
2. The real test is the shape: the outline drawn back on the front photo must sit on the real lens edge.
   Measure: edge distance as a share of lens width (no mm from pixels), and overlap of the two areas.
   Limits to be fixed before any run.
3. Lens height ratio: where the seller lists lens height, compare the photo ratio x lens width with it.
   Earlier result to beat: within 1 mm on 10 of 13 (item 10, way C) and 6 of 10 (item 11).
4. Target = less error than before, step by step; not the final ±0.5 mm limit.

## 5. Steps (each only on the owner's word)

1. Data check BEFORE any build: for each of the 29 specs list what is present, missing, cut or
   conflicting; show it to the owner.
2. Fix the judging limits and the tuning / test split; freeze them.
3. Build the lens output on tuning specs; then run once on test specs.
4. Write the results here, with numbers, success or fail and why.

## 6. Results and patterns found (COMPLETE, locked 15:34:00)

**6.4 Closed by the owner (2026-12-14).** No more groove tests: the seller's A and B in sizes.json are used as given for every spec (they are whole mm). Surrey's bad lens (image right, `left_lens_contour_uv`; 6.2 called it "right lens", wrong name, corrected) replaced by its clean lens mirrored (`scripts/12-lens/mirror_surrey.py`, old outline kept as `raw_left_lens_contour_uv`, labelled a symmetry estimate). All 29 specs now have 2 clean outlines in `results/12-lens/remove_arm.json`.

**6.1 Owner's own quick test (read by Claude 2026-12-14, clock read 15:14:09).** File:
`eyewear-reconstruction/results/lens-contours-29.json` (29 records; Claude opened it and counted 22 to 29
points per outline, 5 flagged). Method: bright lens openings found by a grey cutoff of 180; each lens
outline fitted to its own box (0 to 1, no mm); mm left to the seller numbers (matches the rule above).
Checks: left outline vs mirrored right outline; outline stability across cutoffs 140 to 230.

Findings (Claude's reading; numbers from the owner's run):
1. Outline found on 29 of 29 specs, the cut Zenni photos included (the cut is the outer front, the lens
   openings are inside the picture). So the lens step is not blocked by the Zenni crop.
2. Stable against the brightness cutoff on 27 of 29 (lowest overlap 0.98 or more). Sensitive: Hubris
   0.928, Zenni #2030321 0.809.
3. Left and right agree within 8% on 24 of 29. Over 8%: Effect 10.34%, Mandi 9.55%, Surrey 9.00%.
4. Main cause found: the temple arms show through the lens openings. Seen in all 5 flagged photos. This
   is the main lens problem (item 10 saw the same: the outline bends in around the arm).
5. The mirror check measures left-right agreement, not accuracy. If both arms dent both lenses in the
   same way, the check passes and the outline is still wrong. So the 24 unflagged specs are NOT proven.
6. The fix used on the 5 flagged (mirror-stitch: join left and mirrored right) is a guess based on
   symmetry; labelled as such in the file. Its 0% mirror error is true by construction, not a result.
7. The grey cutoff of 180 works because all 29 are dark frames on white. It will not work for clear or
   light frames (later scope).

Not answered by this test: the real lens edge (no truth to compare); the visible opening vs the lens
in the groove (seller lens width is likely the groove size); the arm removal itself.
**6.2 Arm removal (owner's "go", run by Claude 2026-12-14, finished 15:19:21).** Code
`scripts/12-lens/remove_arm.py` (+ `sheet.py` for looking); results `results/12-lens/remove_arm.json`
(29 records, cleaned outlines with no units, 20 to 27 points) and 29 overlays (red = before, green = after).
Rules fixed before the run: openings = grey > 180 not touching the border; arm = dent on the OUTER
(temple) side of the hull, at least 0.5% of hull area, plus holes; nose-side shape kept. One rule added
after looking (join a piece the arm cut off): it changed nothing on any spec.
Results (MEASURED; SEEN = Claude looked at all 29 overlays):
1. Arm dent found and filled on both lenses of all 29 specs.
2. Left-right difference: median 4.04% to 0.56%; worst 10.57% to 4.48%; over 8%: 3 to 0.
3. SEEN: green line follows the real rim on 28 of 29. Surrey right lens wrong: the arm reaches the
   bottom rim and the strip beyond it is not bright, so the outer edge is cut straight (labelled in the
   json). Small straight cuts at some upper outer corners (e.g. Mandi), because the fill uses straight lines.
4. Emory proves finding 5 of 6.1: left-right was already 0.15% before, yet both lenses had arm dents.
5. Lens height check (seller A x outline height/width, against seller B): unchanged by arm removal
   (the dent does not change the outline's box). |error| median 1.04 mm, worst 2.59; within 1 mm 14 of
   29, within 0.5 mm 9 of 29. Pattern: predicted too big on 22 of 29. Likely reason (JUDGEMENT, not
   tested): the outline is the VISIBLE opening, the seller's sizes are the lens in the groove (about
   0.5 mm bigger each side), which changes the ratio when width > height. Seller numbers are whole mm.
Not answered: the true lens edge (no truth); accuracy of the straight-line fill; Surrey's right lens.

**6.3 Groove test (owner's "go", run 2026-12-14, finished 15:23:06).** Code `scripts/12-lens/groove_test.py`,
result `results/12-lens/groove_test.json`. Rule fixed before: g = 0.5 mm per side; predicted
B = (A - 2g) x outline ratio + 2g. MEASURED:
1. No groove: |error| median 1.04, worst 2.59, within 1 mm 14/29, within 0.5 mm 9/29, too big 22/29.
2. Groove 0.5: median 1.02, worst 2.36, within 1 mm 14/29, within 0.5 mm 7/29, too big 23/29. NOT better.
3. Pattern only (sweep 0 to 3 mm, not used): best g = 0.25 (median 0.93, 15/29 within 1 mm); every
   larger g makes it worse. So the groove does NOT explain the "too big" pattern: Claude's guess in
   6.2 was WRONG (adding a groove pushes the height up, not down).
4. Per shop (SEEN in the per-spec list): EyeBuyDirect mostly too big (18 of 21 positive); Zenni mixed
   (5 of 8 positive, 3 negative down to -2.25).
Cause of the remaining 1 mm: not found. Not tested candidates (JUDGEMENT): the camera seeing the front
slightly from above or below (changes height only); the seller measuring lens height another way;
whole-mm seller numbers (up to 0.5 mm alone).

(The "remove the arm" step proposed after 6.1 is done: see 6.2.) The groove test proposed here is done: see 6.3 (it did not fix the pattern). Next: on the owner's word only.

## 7. Not answered

1. Lens thickness and curve: guessed until a source exists.
2. Whether the seller's lens width is the boxed size in the groove: assumed yes (ISO 8624 convention).

## 8. Lens output complete (2026-12-14, clock read 15:43:51)

File: `results/12-lens/lens-29.json` (schema lens-v1, 29 records, one self-contained record per spec).
Code: `scripts/12-lens/finish_lens.py`. Every value is {value, unit, source}; sources SELLER / PHOTO
SHAPE / GUESS / ESTIMATE. Rules fixed before the run (see the code header).

The 7 output items, all 29 specs (MEASURED unless said):
1. Lens width: 29 of 29, SELLER.
2. Lens height: 29 of 29, SELLER.
3. Lens shape: 2 clean outlines (no units) on 29 of 29; Surrey's left lens = ESTIMATE (mirror).
4. Lens position: bridge, lens centre distance (A + DBL) and total front width, 29 of 29, SELLER.
5. Lens glass: 29 of 29 "clear or no lens (photo cannot tell)"; colour distance 0.0 to 1.6 (limit 5).
   Rule v1 (brightness) called all 29 tinted, wrong by eye; rule v2 (colour only) used, change labelled.
   Not tested on a tinted lens: none of the 29 has one. Thickness 2.0 mm = GUESS.
6. Source label on every value: yes.
7. Seller conflict (W - (2A + DBL) under 4 mm): 6 of 29 flagged: Firefly (2), Francisco (3), Surrey (1),
   Zenni #2025621 (1), #2018921 (-1), #2030321 (0). Their lens data stays usable (A, B, DBL agree with
   the photo); only their total width is doubtful.
Missing seller numbers: none.

Limits that stay: true lens edge never checked (no truth); seller numbers are whole mm; outlines are the
visible opening with straight-line fills where the arm was; lens curve not known (no top view).
## 9. Formulas, logic and learnings (written 2026-12-14 for reuse on other data)

Formulas and logic:
1. Lens width A, lens height B, bridge DBL, total width W: copied from the seller. No formula.
2. Lens opening: pixels with grey > 180 that do not touch the photo border; the largest one on each side
   of the frame centre (frame centre = middle of the dark pixels).
3. Arm removal: hull = convex hull of the opening. Gap = hull minus opening. A gap piece is the arm if
   its area >= 0.5% of the hull AND its centre is on the temple side of the opening centre. Arm pieces
   and holes are filled; nose-side gaps are kept.
4. Shape without units: u = (x - xmin) / (xmax - xmin), v = (y - ymin) / (ymax - ymin), simplified to
   about 20 to 27 points. Shape in mm = (u x A, v x B).
5. Lens centre distance = A + DBL.
6. Left-right check = 100 x (1 - overlap / union) of the left lens and the mirrored right lens.
7. Lens height check (info) = A x (outline height / outline width) - B.
8. Glass: Lab colour; distance of the opening's mean (a*, b*) to the background's (a*, b*); <= 5 -> clear
   or no lens, else tinted. Thickness 2 mm = guess.
9. Seller conflict: W - (2A + DBL) < 4 mm -> conflict (two rims of at least 2 mm).

Learnings (what may behave differently on other data):
1. Grey > 180 works only for dark frames on a white background. Light, clear, metal or coloured frames,
   or a grey or patterned background, will break it.
2. The arm rule assumes the arm shows as a dent on the outer side. If the arm crosses the whole opening
   (Surrey), the far strip is lost; if the opening has a real outer concave curve, it gets filled wrongly.
3. Straight-line fills cut curved corners a little (Mandi).
4. The left-right check cannot see faults that are the same on both lenses (Emory).
5. Brightness cannot tell tint (rule v1 failed); colour can tell tint but not clear vs no lens, and it is
   untested on a real tinted lens; grey/neutral tint would read as clear.
6. Seller numbers are whole mm and sometimes conflict (6 of 29 here); sellers may measure differently.
7. The outline height/width ratio predicts the seller's B within 1 mm on only 14 of 29; the groove did not
   explain it; the cause is not found. So the photo ratio is not a safe replacement when B is missing.
8. Photo cut at the edge did not hurt the lens (only the outer front was cut).
9. A front photo taken at an angle (not straight on) will change the ratio and the left-right check.

Update 2026-12-15 (clock read 14:20:10), after the Romy repair, the front step and the test suite:
- Formula 3 has a per-spec override now: Romy's right lens uses `romy_candidate.candidate_mask` (left lens
  mirrored into the lower nose-side quarter only; join smoothed with sigma 3 px); the old outline is kept as
  `raw_right_lens_outline_uv_before_repair`. Surrey's left lens = mirror of its right (ESTIMATE).
- Formula 5 (A + DBL) is now the SCALE for the front: s = (A + DBL) / photo lens-centre distance, the same
  across and up-down. A symmetric groove does not move the lens centres, so this anchor is safe.
- Why pixels at all: pixels give only the SHAPE (0..1) and the centre positions in the photo; every mm comes
  from the seller. Never pixels -> mm by themselves.
Learnings added:
10. The arm can also sit on the NOSE side (Romy: the far temple arm showed inside the right opening; rim
    0.11 mm). Learning 2 is not only "outer side". Found only in the front step, not in the lens step.
11. The lens checks (left-right difference, B check) did not catch Romy or Emory. A later part (front rims)
    caught Romy. So: every part's output must be checked again by the next part, and by the test suite.
12. Per-spec exceptions: 2 of 29 (7%; Surrey, Romy). At 3M+ specs this is too many to fix by hand; a general
    rule for "arm anywhere in the opening" is still open (docs/06 section C).
13. The front step shows a groove inset of 0.43 to 1.55 mm across on all 29 (visible opening narrower than
    A), so the visible opening is not exactly the seller's lens; the shape (0..1) is used, not its size.
14. Every change to lens code or data must pass `tests/run_all.py` (all parts), as in docs/06 section D.

## 10. Romy repair merged, re-locked (2026-12-15, owner's word)

Found in the front step (13-front sections 9, 10): Romy's right lens kept the far temple arm on the NOSE side
(rim 0.11 mm). Repair: `scripts/12-lens/romy_candidate.py`, lower nose-side quarter only, left lens mirrored,
join smoothed (sigma 3 px; a small step stays visible, SEEN, kept as allowed by the owner); 3,186 pixels added
(about 0.9% of the lens). Written into lens-29.json with `lens_override`, old outline kept as
`raw_right_lens_outline_uv_before_repair`; full backup `results/12-lens/lens-29-before-romy-repair.json`.
After the front rebuild, Romy's smallest rim is 3.53 mm. Per-spec exception, counted in docs/06 section C.
