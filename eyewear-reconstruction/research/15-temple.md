Status: ACCEPTED BY THE OWNER AS A PROVISIONAL PROTOTYPE (2026-12-15; snapshot saved 22:52:18; section 12). 45 of 45 tests. Not a measured 3D temple.
Part 4 of the order in docs/06 section E (Temple (arm)). Starts from the accepted provisional hinge.

# 15. Temple (arm): input checks and output spec (draft)

## 1. Inputs (summary; details in the chat of 2026-12-15)
- From the hinge (results/14-hinge/hinge-29.json, PROVISIONAL): pivot x, y, z per side (x: Zenni SELLER separation
  + centring assumed, EyeBuyDirect GUESS; y, z GUESS); opening 90 degrees and pin vertical GUESS.
- Seller: temple length 29 of 29 = path length along the temple from the hinge/screw to the tip, bend included
  (EyeBuyDirect guide: screw to tip; Zenni and Warby Parker: hinge to bend + bend to tip; AllAboutVision: hinge to
  end tip).
- Photos: side 29 of 29 (EyeBuyDirect angled from behind, both temples visible, none cut; Zenni true side views,
  one temple, 7 of 8 touch an edge); folded view 21 EyeBuyDirect; front photo.
- No top view on any spec: temple spread outward, temple width (side to side) and true 3D curve are not seen.

## 2. Check 1: are the Zenni temple tips cut? (by eye; results/15-temple/checks/zenni_side_sheet.jpg)
- Tip CUT on all 3 left-edge Zenni: #125221, #2025621, #220421 (the tip runs into the left border). [WRONG, corrected in section 11: zoomed, all 3 tips are whole; they only graze the border by 5 to 10 px.]
- Tip whole on the other 5: #2010621, #2018921, #2030321, #4417721, #4444921.
- On the 3 cut ones the bend is visible but the path length to the tip is not measurable.

## 3. Check 2 (its ratios are NOT valid bend positions: wrong start and bend rule, see section 7): bend ratio from the side photos (scripts/15-temple/bend_ratio.py, bend_summary.py; overlays
results/15-temple/checks/bend/, all looked at)
Ratio r = straight part / whole temple, both measured along the temple centre line (pixels; no units).
- Zenni true side views, tip whole (5): r = 0.737, 0.738, 0.745, 0.747, 0.758 (median 0.745). Traces right by eye.
- EyeBuyDirect angled views: tracking FAILED by eye on 3 (Mandi: one temple found, trace jumps between temples;
  Pacific: near bend point placed too far back; Morla: trace jumps at the tips).
- EyeBuyDirect, 18 clean: the two temples (same shape) disagree by median 0.041, max 0.082 in r; the far temple
  gives the higher r on 16 of 18 = a systematic effect of the angled view, not noise. Mean of near and far:
  0.684 to 0.825, median 0.748 (close to the Zenni median 0.745).
Verdict: the angled EyeBuyDirect photos do NOT give a clean bend ratio (near/far differ up to 0.08 = about 11 mm
on a 140 mm temple, with a one-sided bias). The Zenni true side views do (5 specs).

## 4. Check 3: printed temple stamps (results/15-temple/checks/stamps_1..3.jpg; readings in
stamps_read_by_eye.json; compared by scripts/15-temple/stamp_compare.py)
- EyeBuyDirect: all 21 stamps readable; lens width, bridge and temple length are the SAME as the seller's listing on
  21 of 21 (e.g. "AURA 50-19-140 C6").
- Zenni: the side photos show the outer side only; no stamp visible on any of the 8.
- Meaning: the listing and the stamp agree (both are the maker's numbers). This confirms the numbers are this
  frame's own, not their accuracy.

## 5. Temple output spec v1 (SUPERSEDED by section 8; kept as the record)
Frame: the front frame (mm; origin nose-rest point; x across, + = wearer's left; y up; z backwards from the front
face). One record per spec, one per side. Labels: SELLER / PHOTO SHAPE / PHOTO-BASED ESTIMATE / GUESS / NOT
MEASURABLE; every value with its source and method.
1. Start point: the hinge pivot of that side (from hinge-29.json; its labels carried over: PROVISIONAL).
2. Total length L (along the temple) = seller temple length. SELLER (stamp-confirmed on 21 EyeBuyDirect).
3. Bend position along the temple: s_bend = r x L; straight part = r x L, drop part = (1 - r) x L.
   - Zenni, tip whole (5): r measured on the true side view. PHOTO SHAPE (ratio) x SELLER (length).
   - EyeBuyDirect, clean tracks (18): r = mean of near and far temples. PHOTO-BASED ESTIMATE, with the near/far
     difference written in the record (the angled view biases it).
   - Zenni tip cut (3) and EyeBuyDirect failed tracks (3): r = GUESS = median of the measured specs.
4. Drop angle (how far the tip part bends down from the straight part): measured only on the Zenni true side views
   (an angle is kept in a true side view); EyeBuyDirect: GUESS (median of Zenni). Not measured yet: to be measured in
   the build with the same traces.
5. Straight-part direction: straight back from the pivot (perpendicular to the front) in the top view: GUESS (no
   top view); its tilt in the side view: measured on the Zenni true side views relative to the front edge where the
   front edge is visible; else GUESS.
6. Temple height (the band's up-down size): Zenni true side views: band height in px x (L / temple path length in
   px) = PHOTO-BASED ESTIMATE (scale from the seller length, like the lens anchor); EyeBuyDirect: GUESS (Zenni
   median), because the angled view has no reliable scale.
7. Temple width (side to side) and spread outward: GUESS (no top view).
8. Checks: r between 0.6 and 0.9 (physics range, to be confirmed by source); EyeBuyDirect near/far difference
   reported (warning if > 0.05); the temple starts behind the front (z > 0); every value labelled; stamps = seller
   (21 of 21, info).
What it is NOT: a measured 3D temple. The angled photos give only biased shape ratios; there is no top view; only 5
Zenni true side views give clean shape.

## 6. Not answered
- The size of the angled-view bias on EyeBuyDirect r (no true side view of those frames).
- Temple spread and width: no top view on any spec.
- The physics range for r (0.6 to 0.9) is a judgement until a source is found.

## 7. Owner's review (pasted 2026-12-15) and Claude's tests (clock read 17:52:44)

Tests: scripts/15-temple/bend_iso.py, iso_summary.py, sheet_iso.py (overlays results/15-temple/checks/bend_iso/,
looked at by Claude); web searches; seller files.
1. "The ratio starts at the image's front edge, the seller length starts at the hinge: r is too large":
   CONFIRMED and measured. The temple root (temple/endpiece joint, found by a rule: first column after the tall
   front that is <= 1.6 temple heights; v1 of the rule stopped at the front sliver, e = 0, fixed) lies 94 to 134 px
   behind the front edge on the Zenni photos (1200 px wide).
2. Bend definition: the review asked for "an explicit, repeatable point". FOUND THE STANDARD: ISO 8624 defines
   length to bend l1 = from the hinge screw (dowel) axis, along the side, to where the tip axis meets the side axis;
   length of drop l2 = from there to the end; overall length = l1 + l2 with the drop straightened (ISO 8624:2002
   sample text, cdn.standards.iteh.ai; ISO 8624:2020 is the current edition, iso.org/standard/75385).
   Adopted: r_iso = l1 / (l1 + l2), bend = intersection of two fitted axes.
   Result on the 5 clean Zenni true side views: r_iso = 0.626, 0.627, 0.634, 0.653, 0.655 (median 0.634); the old
   value was 0.737 to 0.759: the old start + old bend rule overstated r by about 0.10 (about 14 mm on 140 mm).
   Outside check: woolet.co lists a 150 mm temple with a 52 mm tip drop: r = 0.653 (one example; supports, does not
   prove). In mm (scale = seller length / path px): l1 91 to 95 mm, l2 49 to 55 mm.
   Scale sanity (not proof): temple band height 6.8 to 11.6 mm mid-temple: plausible for plastic temples.
   Tip axis angle (side axis vs tip axis, true side view): 26.5 to 31.5 degrees, median 28.5.
   Broken fits flagged automatically (fit_sane): Morla near temple, Zenni #220421 (tip cut).
3. "(1 - r) x L is path length after the bend, not the vertical drop": CONFIRMED. Wording fixed; the tip angle is
   now measured separately (point 2).
4. "Averaging near and far EyeBuyDirect temples does not correct the camera angle": CONFIRMED. The angled views
   cannot locate the root through the overlapping rims; their ratios stay diagnostics only.
5. "Remove r between 0.6 and 0.9": CONFIRMED (no source). Kept only an automatic sanity flag for broken fits,
   written as such, not a physics limit.
6. "Material: Zenni has no material field": NOT CORRECT. Zenni records hold it under frame_design_as_written
   (2 acetate, 6 plastic); EyeBuyDirect 15 acetate, 5 plastic, 1 acetate + metal; totals 17 / 11 / 1 as stated.
7. "AllAboutVision does not establish the measuring method": AGREED in part: its 30 to 45 mm is fitting advice
   from the ear top, not the ISO measure; the method now rests on ISO 8624 and the seller guides.
8. Labels: "SELLER NOMINAL LENGTH"; stamps = PHOTO OBSERVATION; cut Zenni = PARTIAL PROFILE: AGREED.

Scalable rules added (for 3M+ specs):
- Classify every side photo automatically: one temple band = true side view (measurable); two bands = angled
  (projection, diagnostics only). No per-spec choice.
- Unmeasured specs get a GUESS from the measured population (median of true side views, with n and the sample
  range written); it is recomputed as more true side views come in.
- Stamp vs listing: an automatic data-quality check later (reading by eye here, 21 of 21 equal).
- Prefer sellers whose photos include true side views; store each seller's photo protocol.

## 8. Temple output spec v2 (DRAFT for the owner's approval; replaces section 5)

Frame: front frame (mm; origin nose-rest point; x across, + = wearer's left; y up; z backwards). One record per
spec and side. Labels: SELLER NOMINAL / PHOTO SHAPE / PHOTO-BASED ESTIMATE / PHOTO OBSERVATION / GUESS / NOT
MEASURABLE; every value with source and method.
1. Root = that side's hinge pivot (hinge-29.json), labels carried over: PROVISIONAL.
2. L = seller temple length = ISO overall length (l1 + l2, drop straightened): SELLER NOMINAL LENGTH. Stamp agrees
   on 21 EyeBuyDirect: PHOTO OBSERVATION.
3. Length to bend l1 = r_iso x L; length of drop l2 = L - l1 (ISO 8624).
   - Zenni true side view, tip whole (5: #2010621, #2018921, #2030321, #4417721, #4444921): r_iso measured:
     PHOTO SHAPE x SELLER NOMINAL.
   - All others (24: 21 EyeBuyDirect angled; Zenni #125221, #2025621, #220421 partial profiles): GUESS = median
     r_iso of the measured true side views (0.634, n = 5; sample range 0.626 to 0.655, not an error bound).
4. Tip angle (side axis to tip axis, side view): the 5 measured: PHOTO SHAPE; others GUESS = median 28.5 degrees.
5. Centre line: a sampled path s = 0..1 from the root: a straight side part of length l1, then the tip part of length
   l2 turned down by the tip angle (the ISO two-axis model; the rounded bend itself is not modelled: GUESS).
   Side-part direction: straight back (z) in the top view: GUESS (no top view); its tilt in the side view: GUESS
   (not measured yet).
6. Temple height (up-down size of the band): the 5 true side views: PHOTO-BASED ESTIMATE (scale = L / path px);
   others GUESS (median of the 5). Cross-section width (side to side) and spread: NOT MEASURABLE (GUESS value only
   if a model needs one, labelled).
7. Pose: temple opened 90 degrees, pin vertical: GUESS (from the hinge); the mechanical opening limit: NOT
   MEASURABLE.
8. Checks (no circular ones): root = hinge pivot exactly (cross-part); l1 + l2 = L (format only); fit_sane flag on
   measured fits (sanity, not physics); angled near/far projections stored as diagnostics, no pass/fail; stamp =
   listing (info).
What it is NOT: a measured 3D temple. Only 5 Zenni true side views give a clean side shape; no top view exists.

## 9. Build rules (fixed 2026-12-15, clock read 17:54:56, BEFORE the build; any change = dated amendment here)

Owner: "yes i approve ... verify once again with different scenario, check all the dependency".
Inputs and dependencies (each read from its file, never copied by hand):
- hinge-29.json (accepted PROVISIONAL, snapshot S03): pivot x, y, z per side and their labels.
- sizes.json (seller): L = temple length.
- results/15-temple/checks/bend_iso/bend_iso.json: r_iso, tip axis angle, l1/l2 px, band px of the true side views.
Rules:
1. Measured set M = specs whose side photo is a true side view (one temple band), tip not cut, fit_sane true.
   Expected: the 5 Zenni #2010621, #2018921, #2030321, #4417721, #4444921 (test checks it).
2. r: spec in M -> its r_iso, label PHOTO SHAPE (true side view; one temple seen; the other side INFERRED BY
   SYMMETRY). Else -> median r_iso over M, label GUESS (n and sample range written). Computed in the build.
3. l1 = r x L; l2 = L - l1 (ISO 8624 length to bend and length of drop), mm.
4. Tip angle a: spec in M -> measured; else median over M; same labels as r.
5. Temple height h (band, mid-temple): spec in M -> band_px x L / (l1_px + l2_px): PHOTO-BASED ESTIMATE; else median
   over M: GUESS.
6. Root = the hinge pivot of that side (x, y, z copied exactly; labels carried over, PROVISIONAL).
7. Centre line (2 straight parts, ISO two-axis model): straight part from the root along +z (straight back; spread
   0, side tilt 0: GUESS) for l1; tip part for l2 turned down by a: direction (0, -sin a, cos a). Sampled every
   5 mm along the path plus the bend and end points.
8. Cross-section width and outward spread: NOT MEASURABLE (spread 0 used for the path, labelled GUESS).
9. Pose 90 degrees, pin vertical: GUESS (from the hinge).
10. Output results/15-temple/temple-29.json (schema temple-v1) and a side-view drawing per spec.
Planned verification (scenarios): every overlay by eye; test file test_temple.py; broken-candidate rejection
(root moved 1 mm, l1 + l2 != L, a GUESS spec relabelled as measured, a hard-coded r); a changed hinge must move the
root (dependency); leave-one-out sensitivity of the GUESS median; a second build run must give identical output.

## 10. Build result and verification (2026-12-15, clock read 17:57:19)

Output: results/15-temple/temple-29.json (schema temple-v1), drawings results/15-temple/<spec>_temple.jpg and
temple_sheet.jpg (all 29 looked at: straight part from the hinge, then the tip turned down). Code:
scripts/15-temple/build_temple.py (rules section 9, followed without change; one unused empty function removed).
- Measured set (automatic rule): Zenni #2010621, #2018921, #2030321, #4417721, #4444921 (PHOTO SHAPE, the other side
  INFERRED BY SYMMETRY). Their r 0.653 / 0.626 / 0.634 / 0.627 / 0.655, tip angle 28.0 / 31.5 / 29.0 / 26.5 / 28.5,
  temple height 6.8 / 11.6 / 9.1 / 8.8 / 7.4 mm.
- The other 24: GUESS = medians r 0.634, tip angle 28.5 degrees, height 8.8 mm.
- l1 = r x L, l2 = L - l1 (e.g. Aura L 140: l1 88.76, l2 51.24 mm). Root = hinge pivot (PROVISIONAL).
Tests: test_temple.py T01 to T07 (cases.json entries); full suite 42 of 42 ACCEPTED (lens, front, hinge, temple,
cross, snapshot, meta).
Scenarios (scripts/15-temple/scenarios.py; temporary files deleted):
- A. Broken candidates rejected by the right test: root + 1 mm -> T02, T06; l2 + 0.5 -> T03; a GUESS spec
  relabelled measured -> T05; r 0.634 -> 0.700 -> T04 (each 40 or 41 of 42, REJECTED).
- B. Dependency: a hinge with every pivot x + 1.0 mm -> rebuilt temple roots moved by exactly +1.0 on all 58 sides;
  that temple is REJECTED by T02 against the real hinge (a stale temple is caught).
- C. Leave-one-out: median r 0.6305 to 0.6435 (l1 on 140 mm: 88.3 to 90.1 mm, all 5: 88.8); tip angle 28.25 to
  28.75. The GUESS moves about +-1 mm with any one spec left out.
- D. Repeatability: two builds identical and equal to temple-29.json; bend_iso.py rerun gives a byte-identical
  bend_iso.json (same hash).
Snapshot: NOT saved (only on the owner's acceptance; then a test S04 is added, as for the hinge).
Limits stay: 24 of 29 specs carry GUESS shape values; no top view (width, spread); one temple seen per true side
view; root inherits the hinge's guesses (y, z all specs, x on EyeBuyDirect).

## 11. Owner's second review (pasted 2026-12-15) and Claude's tests (clock read 18:18:22)

Tests: scripts/15-temple/review2_tests.py, tip_edge_count.py, zoom_tip.py, scenarios.py (A to E); web searches.
1. "ISO measures from the screw (dowel) axis; the photo root is the temple/endpiece joint": CONFIRMED (ISO 8624:2002
   and 2011 sample texts: from the intersection of the dowel screw axis and the median plane of the joint; 2020 is
   current and changes only the no-joint case). No source gives the screw-to-joint distance (searched). Measured
   effect instead: screw axis 3 mm behind to 6 mm in front of the joint -> r changes -0.008 to +0.014 (about -1 to
   +2 mm of l1 on 140 mm). Label now: PHOTO-DERIVED ESTIMATE, root = JOINT PROXY, perspective unverified; the
   sensitivity range is stored per measured record.
2. "A single band alone is not a safe true-side test; Mandi was excluded by a product-name rule": CONFIRMED. Tested
   evidence without names on all 29: single-band share Zenni 1.00 (8), EyeBuyDirect 0.00 (20), Mandi 0.82; front
   width and lens-hole counts did NOT separate Mandi (not used). New statuses: >= 0.95 true side, <= 0.05 angled,
   else VIEW AMBIGUOUS (Mandi) = abstain. startswith("Black") removed; test T08 scans the code for name rules and
   hand lists (proven: a planted name rule is caught).
3. FOUND BY CLAUDE while fixing 2: the "tip cut" list was also a by-eye hand list, and it was WRONG. Zoomed (4x):
   #125221, #2025621, #220421 tips are whole and only graze the border (10, 9, 5 px); #2018921 stops 2 px short.
   New evidence rule: cut = border px >= 0.5 x temple height (a real cut leaves a cross-section). Result: no tip cut;
   measured set 5 -> 7 (#125221, #2025621 added; #220421 stays out: its axis fit is broken, fit_sane false).
   Also: the build was first rerun without rerunning bend_iso.py after the tip-rule change (measured set came out
   4); caught by test T04, fixed by running in dependency order (bend_iso -> build -> tests).
4. "L is a seller nominal value, not ISO-verified": CONFIRMED; label now quotes the seller wording and says "matches
   the ISO definition in wording, not verified".
5. "l1, l2 are derived; centre line is a model": CONFIRMED; labels DERIVED and MODEL (ISO-axis-inspired two-segment
   approximation). Temple height: "scale unverified".
6. "Do not apply the median to other categories": CONFIRMED as a rule. All 29 are full-rim per the sellers (21
   "Full-Rim", 8 "Full Rim"); the build stops if a GUESS would cross into another category; test T09.
7. Arithmetic (Aura l1 88.76 / l2 51.24, vertical drop 24.45 mm; #2010621 22.81 mm): CONFIRMED by the reviewer.
Result after the fixes: measured set (photo evidence only) = Zenni #125221, #2010621, #2018921, #2025621, #2030321,
#4417721, #4444921; medians r 0.634, tip angle 29.0, height 8.8 mm; 22 specs GUESS. Tests 44 of 44 (T08, T09 new).
Scenarios: A broken candidates rejected by T02/T06, T03, T05, T04; B hinge +1 mm -> all 58 roots +1.0, stale temple
rejected by T02; C leave-one-out median r 0.6305 to 0.6435, angle 28.75 to 29.95; D two builds identical; E T08
catches a planted name rule. Temporary files deleted.
Status: a PROTOTYPE with internal consistency proven; not measurement accuracy (no true temple dimensions exist).

## 12. Final audit and acceptance (2026-12-15, clock read 22:52:31)

Owner: "yes accept as provisional and save the snapshot but before that check once again other dependency did not
break, logic and formula used correctly, not hardcoded ... when 3M+ data come ... valid reason and evidence".
1. Dependencies: the full suite (lens, front, hinge, temple, cross, snapshots S01 to S03, meta) passed before and
   after every change; scenario B (hinge +1 mm -> all 58 roots +1.0; a stale temple is rejected by T02).
2. Formulas: scripts/15-temple/audit_formulas.py recomputes every temple value from the raw inputs (sizes.json
   text, bend_iso.json, hinge-29.json), written separately from the build: 464 values, 0 mismatches; the
   screw-offset formula at d = 0 gives r_iso back.
3. Hard-coding scan of every build script (names, product ids, hand lists):
   - Temple: none (test T08 scans for them; a planted name rule is caught).
   - OPEN (not fixed here, recorded): lens/front per-spec repairs Surrey and Romy (known, exceptions.json, docs/06 C);
     hinge MOUNT_SEEN and LONG_HOUSING_SEEN are by-eye hand lists (on new data they would always read "not
     determined"; the automatic mark detector failed on shine, 14-hinge.md 8.1); seller branches
     shop.startswith("Zenni") for reading seller fields (a seller adapter; should become a seller table).
4. Scale (3M+): the build was changed so it cannot fail on unusual data:
   - one population PER frame category; GUESS only inside a category with at least N_MIN = 3 measured specs
     (N_MIN is a judgement: a median of 1 or 2 is not a population); otherwise the record ABSTAINS (NOT
     MEASURABLE, with the reason) instead of borrowing or crashing; a missing hinge record also abstains.
   - Proof (scenario F, temporary data): no true side views -> 29 abstain, build ok; only 2 measured -> 27
     abstain, build ok; one hinge record missing -> that spec abstains and T02 reports the broken dependency.
   - Tests updated to accept a correctly labelled abstain and still fail a wrong one.
   - On today's data the values are unchanged: 0 value differences before/after (compare_values.py).
5. Snapshot: test S04 added (status, r, tip angle, r label unchanged; l1 and height within 0.5 mm). Before
   accept 44 of 45 (S04: no snapshot yet); --accept at 22:52:18; then 45 of 45. Broken copies still rejected
   (A3 and A4 now also by S04).
Final: measured 7 (photo-derived, joint proxy), GUESS 22 (full-rim population n = 7: r 0.634, tip angle 29.0,
height 8.8 mm), abstain 0.

## 13. Known bias of the temple height (2026-12-15, clock read 23:11:41)
The temple height is a vertical run on the straight part. Its tilt in the photo (side_axis_tilt_deg, added to
bend_iso.json) is 0.54 to 7.41 degrees on the 7 measured specs, so the height overstates the across-band size by at
most 1/cos(7.41) = 0.8 % (about 0.07 mm). Negligible; kept as is and written here. Temple values unchanged.

## 14. OPEN dependency review: temple height may include the far temple (2026-12-15, clock read 23:35:36)
Found in the tip step (16-temple-tip.md 11 item 3): on all 7 measured true side views the straight band shows a thin
light line with a strip above it; on #125221 the strip is the far temple (its inner-face texture). If the strip is the
far temple on all 7, the accepted temple heights are overstated by 8 to 35 % and so is the GUESS median 8.8 mm. Bend
ratio, tip angle and lengths are path measurements and are barely affected. Values NOT changed (accepted, snapshot
S04); waiting for the owner's decision.
