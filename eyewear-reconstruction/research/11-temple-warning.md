Status: FINISHED 01:19:31

# 11. Temple perspective and the self-check warning

Item 11 of the eyewear-reconstruction research. Owner's words: "go fix the temple perspective and add
the warning". Lead's clock read before the brief: 2026-12-14 00:03:16. My first clock read 00:04:10.
E: free at the start: 9,332,555,776 bytes (read 00:05:24). Free memory at 00:05:24: 4.29 GB.
Code: `scripts/11-temple-warning/`. Results: `results/11-temple-warning/`. Logs: `logs/11-*.log`.
Shop photos are INTERNAL R&D ONLY: no photo or crop of one goes into this file.

## S. Summary (simple, short)

Numbers first. Fresh test = 10 new EyeBuyDirect frames nobody had seen, code frozen 00:49:22, run once.
Limit: listed sizes are whole mm, ISO allows ±0.5 mm (±2 mm temple), and the shop's numbers disagree
with each other, so these numbers judge errors to about 1 mm only. Real shop photos, no real camera.

- **Temple: NOT fixed.** Perspective temple, median error 10.9 mm (scale F) and 6.8 mm (scale C);
  worst 41.1 and 23.3. Within 2 mm: 1 and 2 of 10. Within 4 mm: 3 and 4 of 10. Item 10 had 6.0 and
  9.2 (on its seen frames); the old orthographic way on the same fresh frames: 5.5 and 8.6. Six tries
  of two ideas (rule 25) did not explain the temple error.
- **Front sizes (as item 10):** F: lens width 4.6 mm too small (median), bridge 0.7, lens height 2.4.
  C: front width 11.6 mm too big, lens height 0.85.
- **The warning works, but only with the shop's other numbers as a cross-check.** All 20 outputs
  said LOW CONFIDENCE, with reasons (size conflict named, temple U95, poor camera fit, temples disagree).
  Failures flagged: 60 of 60 (100%, zero silent failures). Called RELIABLE: 0, so false confidence 0.
  But false alarms: 10 of 10 correct values were flagged too: it trusts nothing.
- **From the photos alone (no listed numbers), it misses most failures:** 24 of 60 flagged (40%);
  36 wrong values were called RELIABLE (the 3 to 5 mm lens errors and 3 temples off by 7 to 15 mm).
- Old 19 (seen, optimistic): temple median 11.6 / 10.5 mm; all rules flagged 114 of 115 failures.
- Time 48 to 57 s per frame, GLB 1.7 to 2.8 MB, under 150,000 triangles, 20 of 20 load in three.js.
- Set by eye: nothing in the runs. Judgement values: H0 6 mm, groove 0.5 mm, tip weight, 0.60 fit limit.

## P. Protocol (each part written before it is used; clock times given)

### P.1 Fresh test set (written 00:06, before any fresh page was opened)

Why: the 13 old test frames of item 10 have been seen, so they can no longer judge honestly. All 19 old
frames are now the DEVELOPMENT set (seen, optimistic).

Choice rule (same as item 6b, R2, EyeBuyDirect only):
- eyeglasses; full-rim; opaque solid colour (black first); plastic or acetate; rim about 2 mm or wider;
  not a brand frame (Ray-Ban, Oakley); not a model already in `data/shop-frames/` (another size or
  colour of an old model counts as the same model and is NOT taken: its shape has been seen);
- one size per model: the first one in listing order;
- order: the product records of item 6b's saved listing copies (`i6b-ebd-eyeglasses-r`,
  `i6b-ebd-list-acetate`, `i6b-ebd-list-round`, in that order), then, if fewer than 10 pass, new
  rendered listings `/eyeglasses/rectangle` and `/eyeglasses/square` (allowed by robots.txt as item 6b
  read it: only `/glasses/*`, `/api/*`, `/search?*` and others are disallowed), in page order;
- a frame is dropped only if, on looking at its photos, it breaks full-rim, opaque or "frame alone"
  (reason written in K), and the next in order is taken.
- Pages through the project fetcher in headless Chrome (`--render`; plain requests get HTTP 403),
  at least 4 s between requests, no login; photos by `scripts/06b-shop/dl_images.py` (robots per host,
  4 s); only `product_images.frame` (never the model photos of people). Every photo opened and looked at.
- Saved to `data/shop-frames-fresh/eyebuydirect/<frame-id>/` with `sizes.json` (item 6b's
  `finalize.py`, pointed at the fresh folder) and new lines in `data/SOURCES.md`.
- Before any fix code: folder names and SHA-256 of every photo into
  `results/11-temple-warning/fresh_test_set.json` with the clock time. No build and no result on these
  frames until the code is frozen (step 3).

What happened (written 00:25, clock read 00:25:16):
- Listing records: item 6b's 3 saved listings had only 5 new black models that pass (Botanist,
  Suze, Pacific, Mandi; Alchemist had no plastic/acetate attribute, so not taken). "Little Bristol"
  was NOT taken: it is a smaller Bristol, an old model (JUDGEMENT). So the two new listings were
  rendered (00:05:50 and 00:06:24, HTTP 200, `i11-ebd-list-rectangle`, `i11-ebd-list-square`).
- Taken in order: Botanist Black 19655, Suze Matte Black 24858, Pacific Black 17061, Mandi Black 12743
  (saved listings), Francisco Black 23466, Emory Black 12579 (rectangle listing), Kenneth Black 21986,
  Finn Black 21730, Absolutely Black 19175, Gaston Black 21992 (square listing). Pages rendered
  00:07:18 to 00:12:18.
- Dropped after looking (K2): Absolutely (black front over a clear inner layer), then the next black
  in order, Blizzard 13481 (same, clear inner layer), then Intense 15789 (thin metal lower rim).
  No black model was left in order, so the first opaque solid colour in order was taken: Firefly
  Matte Navy 16015 (saved acetate listing). Its photos are opaque matte navy (SEEN).
- The 10 fresh frames: ebd-botanist-black-19655, ebd-emory-black-12579, ebd-finn-black-21730,
  ebd-firefly-matte-navy-16015, ebd-francisco-black-23466, ebd-gaston-black-21992,
  ebd-kenneth-black-21986, ebd-mandi-black-12743, ebd-pacific-black-17061, ebd-suze-matte-black-24858.
  Shapes: 6 rectangle, 4 square (the listing order gave no round or cat-eye: a limit of this set).
- 40 photos kept (each 2400 x 1200 JPEG; views _0 front, _1 three-quarter, _2 side, _3 inside, SEEN on
  contact sheets 00:16 to 00:23; no person in any photo). `sizes.json` and 40 new lines in
  `data/SOURCES.md` written 00:23:16 (`scripts/11-temple-warning/finalize_fresh.py`, a copy of item 6b's
  finalize.py with only the date changed).
- `results/11-temple-warning/fresh_test_set.json` recorded at 2026-12-14 00:23:25 (10 frames, 50 files:
  40 photos + 10 sizes.json, SHA-256 each).
- DEVIATION, stated honestly: two development scripts (`sidecam.py`, `diag_dev.py`, `diag_holes.py`)
  were written and run on OLD frames between about 00:12 and 00:18, before the fresh hashes were
  recorded at 00:23:25. The fresh photos were not yet downloaded then (download 00:15:30 to 00:18:12;
  the scripts read only `data/shop-frames/`), so nothing of the fresh set could shape them. I looked at
  the fresh photos only on the contact sheets, for the choice rule; nothing was built or measured on them.

### P.2 Temple length with a perspective side camera (written 00:31, before any fix was judged on the fresh set)

Why: item 10 assumed a flat (orthographic) side camera. SEEN on old frames (dev): the far temple looks
shorter and higher than the near one, the near and far lens rims look different in size, and the far
rim sits to the right of the near one: the side camera is a close pinhole camera, somewhat behind
and above the frame. Development numbers (`work`, old frames, 00:13 to 00:18) showed that item 10's
scale carry (frame height in a 6% band) and a simple near/far temple-height ratio do NOT explain the
error (needed corrections scatter from 1% to 13% with no relation to the ratio), so a fuller camera
model is used.

Method (try 1 of idea "fit the side camera to the front outline"):
1. The 3D front comes from the FRONT photo only (as item 10): its outer outline and both opening
   outlines in mm (X right = wearer's left, Y up), flat, at the front surface Z = +2.5 mm (depth 5 mm,
   INFERRED, as item 10).
2. The side camera is a pinhole with 7 unknowns: yaw, pitch, roll, distance D, focal length f (px),
   image centre (cx, cy). They are fitted so that the projected front outline lies on the edges of
   the side photo's frame mask: cost = mean of min(distance to the nearest mask edge pixel, 15 px)
   over about 600 outline points. Start: a coarse grid (yaw -40 to +40 deg, pitch -10 to +25,
   D 250 to 3000 mm; image shift set by matching the front's box to the front end of the side mask),
   then Nelder-Mead on all 7. Uses only the photos and the one scale number (through the front mm).
3. Temples: the near temple trace (item 10's tracer, unchanged) is back-projected onto the plane
   X = +xT, the far temple trace (new tracer, `sidecam.trace_far`) onto X = -xT, with xT = half the
   model's front width - 1.5 mm (as item 10). Temples are assumed parallel (opening angle not measured).
4. ISO length: the 3D arc length from the hinge plane Z = 2.5 - H0 (H0 = 6.0 mm, item 10's JUDGEMENT
   value, unchanged) to the tip end; if the trace starts behind the hinge plane, a straight piece in
   that plane joins it to the hinge plane (as item 10's straight piece, but in 3D).
5. Reported temple = near temple. The far temple is the consistency check (P.3 rule iii).
6. Uncertainty: the fit is repeated on 12 bootstrap resamples of the outline points (seeded); temple
   U95 = 1.96 x the standard deviation of the near temple over the resamples. NOT included (stated):
   H0 and the parallel-temple assumption (model-form, JUDGEMENT).
- Rule 25: at most 3 tries of this idea on the old frames; then another idea or stop.

### P.3 The warning (self-check), written 00:31, thresholds fixed before the fresh run

Every output carries, per judged dimension, a status RELIABLE / LOW CONFIDENCE / NOT RELIABLE with
reasons, and a frame class = the worst status over its judged dimensions. Rules use ONLY what the
system has at run time: the photos, the one scale number, and (rule i only) the other listed FRONT
numbers as a cross-check. The listed temple is never used by any rule (it is the judged answer).
- (i) Size conflict. Each listed front number NOT used as the scale (variant F: A, DBL, B; variant C:
  W, B) is compared with the model (boxed values). Tolerance = 0.5 mm (ISO) + 0.5 mm (whole-mm
  listing) + the model's U95 for that number. Beyond it: "size conflict: listed X = a, model b"; the
  scale is then in doubt, so EVERY judged dimension of that variant is at best LOW CONFIDENCE.
- (ii) Photo edge. Front photo cut at the side edge: W not measurable (variant F cannot be built,
  item 10 rule) -> NOT RELIABLE; front cut at top or bottom: temple NOT RELIABLE (scale carry and fit
  incomplete); side photo's front end cut: temple NOT RELIABLE. "Touches" = within 3 px (item 10).
- (iii) Temples disagree. |near temple - far temple| > 3.0 mm -> temple LOW CONFIDENCE. Far temple
  not found -> temple LOW CONFIDENCE ("not cross-checked").
- (iv) Not found / not measurable: a missing part or a dimension that measure.py or the tracer cannot
  give -> that dimension NOT RELIABLE.
- (v) U95 above the item 1 limit (A, DBL, B, W: 0.5 mm; temple: 2.0 mm) -> LOW CONFIDENCE.
  Front-dimension U95 (written now): 2 x sqrt((1 px x sqrt 2 x mm-per-px)^2 + (value x 0.5/sqrt3 /
  scale number)^2): 1 px edge error per edge (JUDGEMENT) and the whole-mm rounding of the one scale
  number. NOT included (stated): the groove allowance (JUDGEMENT constant), retouching, wrap.
- (vi) Side camera fit poor: mean robust edge distance of the fit above 6 px -> temple LOW CONFIDENCE.
  (6 px is a JUDGEMENT value written before any fit was run; it may be changed only from old-frame
  results, before the freeze, and the change is written in D.)

### P.4 Safer scale choice (written 00:31)

Both scalings (F: listed front width; C: listed A + DBL) are built for every frame. If rule (i) fires
in a variant, the output says which listed numbers conflict and gives each dimension in BOTH
scalings (as a range), and never calls that variant RELIABLE. No "best" scaling is picked by the
system (which listed number is right cannot be told from photos; item 10, N).

### P.5 Judging (written 00:31)

- Error = model - listed (boxed for A, B, DBL with item 10's groove allowance 0.5 mm per side).
- FAIL (strict) = |error| > item 1 limit (A, DBL, B, W 0.5 mm; temple 2.0 mm). FAIL (honest reading) =
  |error| > limit + 0.5 mm (listed sizes are whole mm and ISO allows +-0.5 mm, so errors below about
  1 mm cannot be judged with these numbers). Both are reported; strict is the headline.
- Honesty numbers, per (frame, variant, judged dimension) and per frame: share of FAILs flagged (status
  not RELIABLE; target 100%), false confidence (RELIABLE but FAIL), false alarms (flagged but pass).
  Computed twice: all rules, and photo-only rules (ii) to (vi) without the listed cross-check (i).
- Judged dimensions: variant F: A, DBL, B, temple; variant C: W, B, temple (as item 10).

## D. Development work (old 19 frames only; times from clock reads in the same commands)

All numbers in D are on OLD frames (development set, seen, optimistic) and are listed against the
shop's sizes only to steer development. Scratch outputs in `work/11-tmp/` (deleted at the end).

**D0. Diagnostics (00:13 to 00:18), item 10's camera, variant C, 11 EyeBuyDirect frames.** Both temples
were traced (`diag_dev.py`): the far temple was found on 10 of 11 (Aura: lost after 49 columns). Far /
near temple height ratio 0.72 to 0.89. The correction the listed temples would need on item 10's side
scale (0.87 to 0.99) does NOT follow that ratio (for example Hubris ratio 0.72 needs 0.91, November 0.88
needs 0.99). Lens-opening holes in the side photo are cut into pieces by the near temple
(`diag_holes.py`), so they cannot carry the scale simply. Conclusion: a single distance from the
temple-height ratio cannot fix item 10's temple; the camera's direction must be fitted too.

**D1. Idea 1 "fit the side camera to the front outline", try 1 (00:27): chamfer to mask edges.**
Bristol: fit cost 9.5 px, yaw -5 deg, D 1,090 mm, near temple 159.2 (listed 140), far 165.9.
SEEN (overlay): the projected front was squeezed onto the near rim's edges; a wrong minimum (edges are
everywhere in the side photo). Also found: my 3D arc used every column point and came out about 7 mm
longer than item 10's GLB path (which keeps every n-th point): per-column jitter adds length.

**D2. Idea 1, try 2 (00:29): silhouette IoU of the front zone, both temples removed.** Bristol:
1 - IoU 0.80, yaw -20 deg, near 146.6, far 104.1. SEEN: the near rim now fits; the far rim is drawn
too far right and too low: a flat front cannot place the far rim.

**D3. Idea 1, try 3 (00:31 to 00:33): + front wrap (shear) parameter + item 10's path subsampling.**
Bristol 131.3 (-8.7), Effect 137.5 (-7.5), Romy 97.3 (-52.7); near/far differ by 21 to 47 mm.
SEEN on Romy: the far rim fits, the near rim is drawn far too big (D = 242 mm). Idea 1 stopped after
3 tries (rule 25).

**D4. Idea 2 "front ring + mirror-twin temple tips", try 1 (00:35 to 00:37).** The fit cost adds
0.01 per mm of mismatch between the two temple tips back-projected onto their planes (twins must
meet at the same height and the same distance behind the front; weight 0.01 per mm is a JUDGEMENT
value, written in `posefit.py` before the run). Only core frame pixels (no soft shadows) in the zone.
The far trace gets item 10's tip-end extension. Bristol 128.8 (-11.2), Effect 107.3 (-37.7),
Romy 123.6 (-26.4); near/far now agree (1 to 10 mm) but both are short.

**D5. Idea 2, try 2 (00:38 to 00:40): the front ring drawn as a point cloud (0.8 mm grid, splatted),**
because a filled outline minus the openings erases the near rim where it covers the far opening.
Bristol 102.6 (-37.4), Effect 124.7 (-20.3), Romy 146.7 (-3.3); 1 - IoU 0.52 to 0.72. SEEN on
Bristol: the front cloud now covers both rims, but the hinge planes sit 20 to 35 mm behind the front:
the fitted wrap moves the end-pieces back, which a real frame does not do.

**D6. Idea 2, try 3 (00:41 to 00:44): the hinge plane is not moved by the fitted wrap** (wrap only
places the far rim). Bristol 127.8 (-12.2), Effect 134.5 (-10.5), Romy 146.7 (-3.3), Spencer
115.7 (-32.3); near minus far -8.0, +1.6, -2.0, -2.7 mm; 1 - IoU 0.58, 0.72, 0.52, 0.67. Item 10's
orthographic temples on the same 4 frames: +7.2, +21.4, +16.8, +3.5. So on these 4 old frames the
perspective temple is NOT better (median |error| about 11 mm against about 12 mm), and it moved
from too long to too short. Idea 2 stopped after 3 tries (rule 25). No third idea: not enough time
before the 02:40 limit for runs.

**D7. What is frozen, and why (written 00:50, before the freeze).**
- Frozen temple method: D6 (idea 2, try 3). It is the perspective model the owner asked for, and it
  is judged once on the fresh 10 as it is. Item 10's orthographic temple is computed in the same run
  and reported beside it (same input), so both can be compared on frames nobody has seen.
- Rule (vi) is now about the IoU fit, not a chamfer: "1 - IoU > 0.60 -> temple LOW CONFIDENCE".
  0.60 is a JUDGEMENT value set from the 7 fits of D5 and D6 (0.52 to 0.72), before the freeze.
- The far temple is used inside the fit (tips) AND in rule (iii) (whole lengths). So rule (iii) is a
  weaker check than planned: it can catch a bad trace or a bad camera along the temple, but not an
  error both temples share (D6 showed such shared errors).
- Rule slip, stated: at about 00:28 I ran one `python -c` with several statements (to print a JSON
  file), against the brief's rule; replaced at once by `show_build.py`.
- Code check before the freeze (00:45 to 00:47): `run11.py` + `judge11.py` + `summarize11.py` on two old
  frames (zenni-2010621, Romy), both variants, ran end to end (scratch, not reported).

**D8. Freeze and the one run.** Code frozen at 00:49:22 (`results/11-temple-warning/freeze_sha256.txt`:
every item 11 script plus the imported item 10 and r21 scripts). Fresh run started 00:49:38 in a
visible window (`logs/11-run-fresh.log`), free memory 3.98 GB, E: free 9,262,280,704 bytes. Written
after the freeze, only a launcher and only aggregating code (not in the hash list, stated): 
`run_window.ps1` (starts run11.py in the window).

## R. Results

Limit of every number here: the listed sizes are whole mm, ISO allows ±0.5 mm (±2 mm on the temple),
and the shops' own numbers disagree (W against 2A + DBL), so these numbers judge errors down to about
1 mm, NOT ±0.5 mm. Real studio photos of real frames; cameras unknown; no caliper. Error = model -
listed (boxed A, B, DBL with the 0.5 mm per side groove allowance of item 10).

### R1. FRESH 10 (frozen code, one run, 00:49:38 to 01:06:03; never seen before; 10 EyeBuyDirect frames)

Sources: `results/11-temple-warning/fresh/set_fresh.json`, `summary_fresh.json`, `blocks.txt`,
`load_check.json`. Written out by `summarize11.py`, `blocks11.py`, `print_summary.py`. MEASURED.
10 of 10 built in both variants (0 build failures). Automatic: nothing set by eye on any frame.

**R1.1 Temple (judged = the perspective near temple, D6).** Counts out of 10.
- Variant F (scale from listed W): median |error| 10.93 mm, worst 41.12. Within 2 mm: 1. Within 4 mm: 3.
- Variant C (scale from listed A + DBL): median 6.81, worst 23.33. Within 2 mm: 2. Within 4 mm: 4.
- Item 10's orthographic temple, same run, same input (for comparison): F median 5.51, worst 19.31,
  within 2 / 4 mm: 2 / 3; C median 8.57, worst 11.27, within 2 / 4 mm: 0 / 1.
- Item 10's numbers on its own (seen) test frames were 6.01 (F) and 9.20 (C) medians.
- Far temple (the check): F median 11.13, C median 7.40 (measured on 9 of 10; Mandi: far temple not
  found).
- So: the perspective temple did NOT fix the temple. In variant C it is a little better than the
  orthographic one in median (6.81 against 8.57) but has a far worse tail (worst 23.33 against
  11.27); in variant F it is worse (10.93 against 5.51). Its errors have both signs (-41 to +23).
- Per frame (listed, then near temple F / C): Botanist 145: 148.96 / 151.36; Emory 140: 139.78 /
  147.31; Finn 148: 138.92 / 147.41; Firefly 146: 104.88 / 169.33; Francisco 145: 132.21 / 141.42;
  Gaston 150: 153.55 / 169.83; Kenneth 148: 113.85 / 151.10; Mandi 140: 135.47 / 141.13; Pacific 145:
  119.16 / 137.74; Suze 145: 130.45 / 129.93. Within 2 mm: Emory F (-0.22), Finn C (-0.59),
  Mandi C (+1.13).

**R1.2 Front sizes.**
- F: A boxed median 4.61, worst 5.45, within 0.5 / 1 / 2 mm: 1 / 1 / 1 (always too small except Suze,
  +0.43); DBL boxed median 0.70, worst 1.65, 3 / 7 / 10; B boxed median 2.44, worst 3.70, 0 / 0 / 3.
- C: W median 11.56, worst 13.69, within 0.5 / 1 / 2: 0 / 0 / 0 (too big on 9 of 10; Suze -3.76);
  B boxed median 0.85, worst 2.15, 3 / 6 / 9. (A boxed median 0.77 and DBL 0.68 are not independent
  in C: A + DBL was the input.)
- The same pattern as item 10 on frames nobody had seen: the listed W does not fit A + DBL and B. The
  listed W minus (2A + DBL) is +2 to +18 mm on these 10 (SOURCE, `sizes.json`).

**R1.3 The warning (P.3), per frame.** Every one of the 20 outputs (10 frames x 2 variants) was
classed LOW CONFIDENCE. None was RELIABLE, none NOT RELIABLE. Reasons (from `blocks.txt`):
- Rule (i) size conflict fired on 20 of 20: in F it named listed A (9 frames), B (9) and DBL
  (Botanist, Suze); in C it named listed W (10) and B (Gaston, Suze). Example (Botanist, F): "size
  conflict: listed A = 52 mm, model 47.53 mm (tolerance 1.27); listed DBL = 18 mm, model 16.60 mm;
  listed B = 38 mm, model 34.30 mm. The scale number is in doubt: see both scalings (F and C)."
- Rule (v) U95 above the limit: W in C on 10 of 10 (U95 1.13 to 1.19 mm, mostly from the whole-mm
  rounding of A + DBL carried to a 2x longer size); temple on 16 of 20 (temple U95 over all 20: 0.65 to 53.8 mm).
- Rule (vi) side-camera fit poor (1 - IoU > 0.60): temple on 11 of 20.
- Rule (iii) near/far temples disagree by more than 3 mm: 4 of 20 (Botanist F +4.0, Finn C -5.1,
  Francisco C -3.3, Gaston F -4.0) and far temple not found: 2 of 20 (Mandi F and C).
- Rule (ii) photo edge and (iv) not measurable: 0 of 20 (no EyeBuyDirect fresh photo was cut).

**R1.4 The two honesty numbers (fresh 10).** Unit = one judged dimension of one frame in one variant
(F: A, DBL, B, temple; C: W, B, temple): 70 units.
- All rules (with the listed cross-check, rule i): strict FAIL 60 of 70; flagged 60 of 60 = 100%
  (zero silent failures). Called RELIABLE: 0, so false confidence 0. False alarms: 10 of the 10 units
  that pass were flagged too. Honest reading (limit + 0.5 mm): FAIL 53, flagged 53 (100%), false
  alarms 17 of 17.
- Photo-only rules (ii to vi, no listed number used): strict FAIL 60; flagged only 24 (40%); called
  RELIABLE 43, of which 36 FAIL (false confidence 84%); false alarms 3 of 10. The 36 silent failures
  are the front sizes in F (A 3.1 to 5.5 mm, B 1.2 to 3.7 mm, DBL 0.6 to 1.7 mm), B in C (0.7 to
  2.2 mm) and the temple in C on Emory (+7.31), Pacific (-7.26) and Suze (-15.07).
- Temple alone (20 units): 17 FAIL (strict); all rules flagged 17 of 17, false alarms 3 of 3
  (Emory F, Finn C, Mandi C passed but were flagged); photo-only flagged 14 of 17 (3 silent, above).
- Per frame (20 frame-variants): 20 FAIL, 20 flagged, 0 RELIABLE, by all rules and by photo-only rules
  (photo-only reaches 100% per frame only because every frame has at least one flagged dimension, for
  example W's U95 in C or the temple).
- Plain meaning: zero silent failures is reached ONLY with the listed cross-check, and only because
  the system calls nothing RELIABLE (every output is LOW CONFIDENCE). From the photos alone, the
  system cannot see that the front sizes are 2 to 5 mm off: the scale error comes from the one
  listed number, which the photos cannot check.

**R1.5 Time, files, three.js.**
- Time per frame and variant (build + judge + overlay): median 54.3 s (F), 51.5 s (C); max 57.3 s;
  limit 10 min: 20 of 20 pass. (Item 10 took 0.3 to 6.1 s: the camera fit and its 12 bootstrap
  refits cost about 45 s.)
- GLB 1,679,720 to 2,838,224 bytes; 69,120 to 117,368 triangles; limits 3 MB and 150,000: 20 of 20 pass.
- three.js r160 (GLTFLoader in Node, `load_check11.mjs`): 20 of 20 load; each 11 meshes, all 11
  labelled, 9 anchors, asset extras kept (units metres); 0.126 to 0.157 m wide. The confidence class,
  per-dimension status, reasons and U95 are in each GLB's asset extras (`judge11.set_asset_extras`).

**R1.6 Pictures looked at (SEEN, 01:10, the 10 C-variant side overlays `fresh/*_C_side11.jpg`).**
- The fitted camera's front cloud lies on the near rim in all 10. It covers the far rim on Botanist,
  Emory, Finn, Gaston, Kenneth and Suze. On Firefly and Francisco it is squeezed onto the near end
  (yaw about -4 deg). On Mandi it is drawn too big and too low (and no far temple was found).
- Near temple trace (red): along the near temple on 9 of 10; on Pacific it was found only at the tip
  end, so most of that temple is the straight piece. Far temple trace (green): along the far temple
  from about its hinge on 9 of 10 (Pacific only at the tip; Mandi none).
- These SEEN failures match the warnings: Firefly, Francisco, Mandi and Pacific (F) got rule (vi).
  But Pacific C (1 - IoU 0.59, just under 0.60) and Suze C (0.59) were not flagged on the temple
  and were wrong by -7.3 and -15.1 mm: the 0.60 threshold is too loose.

### R2. OLD 19 (development set, SEEN, OPTIMISTIC; same frozen code, 01:06:35 to 01:18:03)

Sources: `results/11-temple-warning/dev/set_dev.json`, `summary_dev.json`, `load_check.json`. MEASURED.
(`blocks11.py` failed on this set: it cannot print a frame whose F build failed; not fixed, the
summary is complete.) F: 15 of 19 built (4 Zenni fronts cut by the photo edge: FAIL, flagged NOT
RELIABLE); C: 19 of 19.
- Temple, perspective: F median 11.57, worst 32.95, within 2 / 4 mm 2 / 3 of 19 (measured on 11);
  C median 10.47, worst 32.35, within 2 / 4 mm 3 / 4. Item 10's orthographic, same run: F median
  2.21 (within 2 / 4: 6 / 10), C 13.65 (2 / 3). On the old frames too, the perspective temple is not
  better.
- Front: F A boxed median 4.10 (within 0.5 mm: 0), DBL 0.94, B 2.28; C W median 10.11, B 0.75
  (within 1 mm: 13 of 19). Same pattern as item 10.
- Classes: EyeBuyDirect 11 frames LOW CONFIDENCE in both variants; Zenni 8 frames NOT RELIABLE in both
  (photo edge, rule ii, or F build failed).
- Honesty, all rules: strict FAIL 115 of 133 units, flagged 114 (99.1%); called RELIABLE 3, of which 1
  FAIL (zenni-220421 C, B boxed -0.60 mm: just over 0.5; honest reading: 0 silent); false alarms 16 of 18.
- Photo-only: flagged 63 of 115 (55%), RELIABLE 64 of which 52 FAIL; false alarms 6 of 18.
- Time median 15.5 s (F), 14.2 s (C), max 57.3 s; GLB 1,687,000 to 2,511,844 bytes; 69,424 to
  103,736 triangles; three.js r160: 34 of 34 load.

## N. Not answered

- **±0.5 mm (item 1) is still not judged.** Listed sizes are whole mm, ISO allows ±0.5 mm (±2 mm on
  the temple), and the shops' own numbers disagree (W against 2A + DBL). A caliper is needed (item 7).
- **Which listed number is right** (front width or A + DBL): still not answered.
- **The temple's real error sources were not separated.** D0 to D6 show that neither a distance from
  the temple heights nor a fitted pinhole camera (with a flat or sheared front) explains the temple
  error on old frames. Not measured: the real hinge position (H0 = 6 mm is a JUDGEMENT value), the
  temples' opening angle (assumed parallel), the real front wrap. Each can move the temple by
  several mm. The side photos' cameras are unknown and the photos retouched.
- **The far temple check is weaker than planned** (D7): the frozen fit uses the far tip, so rule (iii)
  cannot catch an error both temples share.
- **U95 does not include the judgement values** (H0, groove allowance, parallel temples, flat front
  in the front photo), so it is a lower bound of the real uncertainty (stated in P.2 and P.3).
- **Zenni temples**: still 0 measured where the photos cut the front (rule ii flags them).
- **Real-camera input**: none. Shop studio photos only; not the item 2 capture mode, not a live camera.
- **Appearance, 3D shape (Chamfer), held-out views (gate 4)**: not done in this item.

## K. Skipped and why

(for the lead to copy to `try-ON/docs/research/skipped-and-why.md`)

- **K1. robots.txt of www.eyebuydirect.com unreadable by the fetcher** (HTTP 403 on every page fetch,
  00:05:50 to 00:22:04); the fetcher then treats pages as allowed. Kept to item 6b's own reading of
  that robots.txt by hand (6b K2): only `/eyeglasses/...` listings and `/eyeglasses/frames/...` product
  pages were fetched, none of the disallowed paths. Image host `img.ebdcdn.com`: robots.txt HTTP 404
  (no rules), read by `dl_images.py`.
- **K2. Three fresh frames dropped after looking, photos deleted (1,106,424 bytes, 00:23), never in
  SOURCES.md:** Absolutely Black 19175 (black front over a clear inner layer, seen in the side,
  three-quarter and inside views: rule "opaque, one solid colour"); Blizzard Black 13481 (same, clear
  inner layer; also its front, three-quarter and side photos are only 1200 x 600); Intense Matte Black
  15789 (thin metal lower rim: rule "rim about 2 mm or wider, not thin metal").
- **K3. "Little Bristol" Black 19667 not taken**: a smaller version of the old Bristol (same model family,
  JUDGEMENT), so its shape has been seen.
- **K4. No round or cat-eye frame in the fresh set**: the listing order with the rule gave only
  rectangle and square black frames (EyeBuyDirect's round black acetate frames were all old models).
- **K5. The temple fix: idea 1 (3 tries) and idea 2 (3 tries) stopped by rule 25**; no third idea in the
  time (D3, D6).

## C. Clean-up

- E: free at the start 9,332,555,776 bytes (00:05:24); at the end 9,171,697,664 bytes (01:19:10):
  about 161 MB used, mostly kept results.
- Downloaded: 52 photos, 4,203,366 bytes in all (40 kept = 3,916,941 bytes with sizes.json; 12 of the
  3 dropped frames deleted, 1,106,424 bytes); 14 page renders (copies in `try-ON/work/pages/`, `i11-*`).
- Kept: `data/shop-frames-fresh/` (10 frames), 40 lines in `data/SOURCES.md`, `results/11-temple-warning/`
  (138,184,854 bytes: fresh/ and dev/ GLBs, overlays, JSON; fresh_test_set.json; freeze_sha256.txt),
  scripts, logs `logs/11-*.log`.
- Deleted (mine only): `work/11-tmp/` (50,369,478 bytes: dev tries D1 to D7, contact sheets, three.js
  copy, drafts) and the then-empty `work/`; `scripts/11-temple-warning/__pycache__` (65,850 bytes) and
  `scripts/10-shop-build/__pycache__` (53,079 bytes, made by my imports). Freed about 51.6 MB.
- Programs: none of mine running at 01:19 (no process with "11-temple" or "11-tmp" in its command line;
  the fetcher's headless Chrome closes after each page). Every window I opened ended by itself.
- Slips stated: one `python -c` with several statements (00:28, D7) and one stray `python -` with no
  input (about 01:08, waited on stdin; stopped by its task id at once, nothing written).
- No shop photo or crop is in this file. Nothing written to C: or D:.

Status: FINISHED 01:19:31