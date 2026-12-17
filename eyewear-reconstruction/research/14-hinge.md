Status: ACCEPTED BY THE OWNER AS PROVISIONAL (2026-12-15; section 11). Not a measured hinge. Part 3 of the order
in docs/06 section E. Next part (Temple (arm)) only on the owner's word.

# 14. Hinge: input checks, output, build and reviews

## 0. Read this first (the final state and why; sections 1 to 11 are the dated record)

What the hinge part is: the joint between the front and the temple. The temple turns around the hinge pin, so the
pin position (pivot) is what the temple step needs (docs/06 section E, research 2026-12-15).
Output file: results/14-hinge/hinge-29.json (29 specs, right and left side each). Frame: the front's frame (mm;
origin = nose-rest point; x across, + = wearer's left; y up) plus z = backwards from the front face.

Each value, where it comes from, its proof, and the test that guards it:
1. Pivot x, Zenni (8 specs) = -W/2 and +W/2. W = seller frame width, which Zenni defines as hinge screw to hinge
   screw (web search, section 4 T1). The pair's SEPARATION is seller data; centring on the origin is ASSUMED
   (indirect support: outer-edge midpoint and bridge centre within 0.2 mm, section 4 T2). Tests H02, H10.
2. Pivot x, EyeBuyDirect (21) = front outer edge point (front-29.json) minus 4.21 mm. 4.21 = median of the hinge
   insets measured on the 4 Zenni frames whose sides are not cut (2.95, 1.54, 6.38, 5.48 mm = |outer edge x| -
   W/2). Borrowed from another seller, so a GUESS; 1.54 to 6.38 is a sample range, not an error bound. No fixed
   inset exists (section 4 T3); EyeBuyDirect's own W is not usable (T4). Tests H03, H10.
3. Pivot y (all 58 sides) = GUESS: the y of the front outer edge point; the 4 side-cut Zenni: lens box top - 4.97 mm
   (median of the 50 other sides). Three ways of measuring y from the photos failed (section 8.1), so no y is
   claimed measured. Seen on all 29 overlays: every point sits on the endpiece. Tests H04, H07, H08.
4. z = 5 mm, pin vertical, opening angle 90 degrees: GUESS. Hardware size: not measurable (section 8.1).
5. hinge_type: "spring" on 9 (seller tags; section 2), else "not listed". Test H05.
6. mounting_style: "rivet-like marks visible" on 9 (by eye; section 1), else "mounting style not determined". A mark
   is not proof of a rivet. Tests H06, H09.
7. temple_length: seller, 29 of 29, kept for the temple step (not a hinge size).
Physics checks that pass: every pivot is outside the real 2D lens outline by 1.59 mm or more (C7, test H08); left /
right differ by at most 1.48 mm across (EyeBuyDirect, C1) and 2 mm in height (H07); the 4 measurable Zenni pivots
sit inside the front outline (C2). Snapshot test S03 keeps the accepted values from changing silently.
What it is NOT: measured. There are no true hinge positions for these 29 specs; the only seller hinge number is
Zenni's hinge-to-hinge width.
Mistakes made and corrected here (do not repeat; memory mistakes 39, 40): the part order was changed 5 times blindly;
the front's outermost point was first called a "hinge anchor"; "rivets on 24" counted text lines, not specs (true
9); a fixed inset was assumed; 2 Zenni points were called "impossible" from an x-only box test (wrong: section 10);
build rules changed during the build without an amendment (now recorded in section 10).
Open (not dropped): EyeBuyDirect's own inset; a way to measure y; whether the 3 Zenni seller-width flags are a
definition mismatch or bad data (section 6); barrel count and screw size.
Code: scripts/14-hinge/ (build_hinge.py = the build; front_map.py = the front's mm mapping, validated 0.000 mm;
contour_check.py = 2D lens test; audit_numbers.py = recomputes every number quoted here; the rest = the failed y
attempts and the review tests, kept as evidence).

## 1. Check A: is the hinge visible in the photos (Claude looked at every crop, SEEN)

Sheets: results/14-hinge/sheets/side_1..4.jpg, inside_1..3.jpg, zenni_front_ends.jpg (code scripts/14-hinge/).
Photos: EyeBuyDirect 2400 x 1200 px; Zenni about 1200 x 400 px.

Side view (shows the FAR hinge from inside, through the frame; the near hinge is hidden by the endpiece):
- EyeBuyDirect: hinge clearly visible on 19 of 21. Not visible: November (no metal seen), Jasmine (metal temple,
  hinge not separable). A long hinge housing (spring type look) on Bristol, Effect, Morla, Tower, Emory, Finn, Mandi.
- Zenni: the side photo is a close-up of the near side, top cut. Hinge clearly visible on 1 of 8 (#4444921, gold,
  outside); partly on 3 (#2010621 silver strip; #125221 and #2018921 a glimpse at the cut top edge); not on 4.
"Inside" view (EyeBuyDirect only; really the folded frame seen from the front and above):
- temple-side hinge plate seen through the lens on 13 of 21 (Aura, Bristol, Effect, Morla, Spencer, Surrey, Tower,
  Emory, Finn, Firefly, Francisco, Mandi, Suze); hinge ends seen end-on on 1 (Jasmine); not seen on 7 (Hubris,
  November, Romy, Botanist, Gaston, Kenneth, Pacific).
Front-face metal marks (rivets that hold the hinge, or decoration): 9 of 29 by eye: Aura, Hubris, Morla, Romy,
Mandi, Pacific, Zenni #125221, #220421, #4444921.
CORRECTION: the earlier chat figure "rivets visible on 24" was wrong: it counted text lines (one spec has several
photos with the same note), not specs. True count by eye: 9 of 29.

## 2. Check B: spring hinges from the seller

- EyeBuyDirect: "Spring Hinges" feature tag on 8 of 21 (Bristol, Effect, Jasmine, Morla, Tower, Emory, Finn, Mandi);
  seen on Bristol's saved page (tag icon + "Spring hinge" link + description "Flexible spring hinges").
- Zenni: the word appears on every saved page, but in site text (menus, tips). The product's own featureList says
  "Spring Hinges" on 1 of 8 (#2010621; its description: "Built-in spring hinges"). The other 7 list features without it.
- Photo cross-check: 7 of the 8 EyeBuyDirect spring specs show a long housing in the side view; Jasmine cannot be seen.
  No untagged spec shows a clearly long housing (Firefly unclear).
- No tag does not prove a plain hinge: label "not listed" (v1 said "not listed (probably plain)"; changed after the
  owner's review: "probably plain" has no evidence).

## 3. Check C: how hinges are mounted, by material (web search)

- Riveted: the hinge sits in a slot at the back of the front and metal rivets pass through the front; used on
  thick acetate or plastic (lens.com "hinge rivet", "double rivet endpiece"; eyewearbeyond.com).
- Heat-inserted / embedded: the hinge plate is pressed in with heat, deep inside the plastic, not visible outside
  (eyewearbeyond.com; lens.com "hinge plate").
- TR90 / Ultem: inserted and ultrasonically bonded or heat-sealed, or no separate hinge (one-piece mould).
- Our data: front marks on 6 of 18 acetate and 3 of 11 plastic. So MATERIAL DOES NOT DECIDE the mounting here;
  the visible front mark does. No mark = mounting style not determined (the photo cannot tell). A mark alone does
  not prove a rivet: it may be decoration (owner's review).
- Sources were retail and blog pages, not manufacturing standards: indicative only.

## 4. The owner's review (pasted 2026-12-15) and Claude's tests of it

The owner pasted a separate review of output draft v1 (section 4a). Claude tested each claim (code
scripts/14-hinge/review_tests.py, read-only on front-29.json and lens-29.json; web search).
- T1 Zenni width definition: CONFIRMED by web search. Zenni help page and blog: frame width = left hinge screw to
  right hinge screw (zennioptical.com/help/frames-fitting/size-tools-measurements; zennioptical.com/blog/measure-
  eyeglass-frame). zennioptical.com does not resolve from this PC (DNS), so this rests on the search engine's reading.
- T2 Is the hinge pair centred on the nose-rest origin (offset c)? Midpoint of the two front outer edge points on
  the 4 Zenni not side-cut: 0.00, -0.01, 0.00, -0.05 mm -> c = 0 SUPPORTED there. The 4 side-cut Zenni: only the
  bridge-centre offset is known (|offset| <= 0.2 mm) -> c = 0 ASSUMED there.
- T3 Is there one fixed inset from the outer edge to the hinge screw? (front width - W) / 2 on the 4 measurable
  Zenni: #2010621 3.14, #4444921 2.19, #2030321 6.76, #4417721 5.73 mm. Range 2.2 to 6.8 mm -> NO fixed inset.
- T4 Is EyeBuyDirect W hinge-to-hinge? (front width - W) / 2 on the 21: -2.0 (Suze, W larger than the measured
  front) to +6.5 mm. Not one consistent definition -> EyeBuyDirect W is NOT used for the hinge.
- T5 Is the pivot always inside the front outline? #4444921: gold hinge hardware sticks out beyond the front in the
  front photo, but its pivot screw is 2.19 mm inside (T3). Hardware can pass the outline; the pivot was inside on all
  4 measurable Zenni. -> a WARNING, not a pass/fail.
Verdict on the review: correct on the Zenni formula with c, no fixed inset, EyeBuyDirect W not usable, y needs the
front height located in the same side image, outer edge point is not the hinge, #220421 stars not proven fasteners,
z 5 mm not established, circular checks (mirrored values; Zenni pivots vs W / 2), "not listed" and "not determined"
labels. Partly right on the outline check (T5).
Missed by the review: (a) see section 6 (lens-step Zenni conflict flags); (b) the side-photo y method is untested
(no true hinge positions exist to test it).

## 5. Hinge output spec v2 (2026-12-15, clock read 16:04:59; replaces v1 in section 4a; PARTLY SUPERSEDED by 8.2 and 10: final state in section 0)

Frame: the front's frame (mm; origin = nose-rest point; x across, + = wearer's left = image right; y up) plus
z = backwards from the front face. One record per spec; one record per side (right, left).
Labels, one per value: SELLER / PHOTO OBSERVATION / PHOTO-BASED ESTIMATE / GUESS / NOT MEASURABLE. Every value also
records its source image (file name) and method. A value made by mirroring the other side is labelled
"inferred by symmetry" and is never counted as a second measurement.

1. Pivot x (across)
   - Zenni (8): x_right = c - W/2, x_left = c + W/2, W = seller frame width (hinge screw to hinge screw). x: SELLER.
     c = 0: tested on 4 (T2), ASSUMED on the 4 side-cut ones (labelled). The 3 Zenni W conflict flags stay as flags.
   - EyeBuyDirect (21): front outer edge point minus an inset. PHOTO-BASED ESTIMATE with its range written. The only
     measured inset range is Zenni's 2.2 to 6.8 mm (T3): another seller, labelled so. No fixed inset is claimed.
     EyeBuyDirect W is not used (T4).
2. Pivot y (height)
   - Where the side photo shows BOTH the hinge centre and the front's top and bottom near the endpiece: hinge height as
     a ratio of that front height in the same image, x the front height in mm from front-29.json. PHOTO-BASED ESTIMATE
     (perspective not corrected). Candidates: the 19 EyeBuyDirect with a visible hinge; each is confirmed by eye first.
   - Zenni: the side photo is edge-on and top-cut, so lens height cannot be the scale (checked on #4444921). A front
     mark is used only where it is credibly a hinge fastener; #220421's stars are not proven. Otherwise y = NOT
     MEASURABLE.
   - November, Jasmine (hinge not separable in the side photo): NOT MEASURABLE. The front outer edge point is not used
     as the hinge.
   - Where a temple must be placed and y is not measurable: a GUESS value, labelled, written before the build.
3. Pivot z (back from the front face): GUESS with an explicit placeholder value, or NOT MEASURABLE. Not described as
   a measured back-face position.
4. Hinge hardware size (barrel or plate length and height): PHOTO-BASED ESTIMATE only where the photo resolves the
   hardware; else NOT MEASURABLE. Kept apart from the temple length.
5. Temple length: SELLER, for the whole temple (all 29). Not a hinge size and not the 3D temple curve.
6. Pin direction: GUESS (vertical) unless a product photo shows otherwise. Opening angle: GUESS (about 90 degrees,
   patents US 5980039, US 4050785 describe designs, not these 29 products). The temple pose in a photo is kept apart
   from the hinge's mechanical opening limit.
7. hinge_type (owner's decision 2026-12-15: in the hinge output): "spring" = SELLER tag (EyeBuyDirect 8: Bristol,
   Effect, Jasmine, Morla, Tower, Emory, Finn, Mandi; Zenni 1: #2010621); else "not listed". A long housing seen in the
   side photo is a separate PHOTO OBSERVATION.
8. mounting_style (owner's decision 2026-12-15: in the hinge output): "rivet-like marks visible" = PHOTO OBSERVATION
   (9: Aura, Hubris, Morla, Romy, Mandi, Pacific, #125221, #220421, #4444921); else "mounting style not determined".
9. Checks (no circular checks)
   - Zenni pivot spacing: a photo-derived screw-centre distance vs seller W, only where both screws are visible.
     Not run against x values that came from W / 2 (circular).
   - Left / right difference: only where both sides were measured independently.
   - Pivot vs front outline: pivot must sit in the observed hinge / endpiece region; beyond the outline = WARNING.
   - Side-photo y vs a front mark: only where the mark is credibly a fastener and the side photo resolves the same
     hinge; a cross-view consistency check, not accuracy.
   - Not measurable (photo cut) kept wherever a photo is cut.
What this output is NOT: a measured or ground-truth-checked hinge. There are no true hinge positions for these 29.
The only seller hinge number is the Zenni hinge-to-hinge width.

## 6. Finding for the lens step (noted, nothing changed)

The lens step flags a seller conflict when W - (2A + DBL) < 4 mm, assuming W is the outer width. Zenni's W is
hinge screw to hinge screw (T1), which is narrower than the outer front by 2.2 to 6.8 mm per side (T3). So the 3
Zenni flags (#2025621, #2018921, #2030321) may be a definition mismatch, not bad data. Any change to the lens flags
needs the owner's word and the test suite (L06 expects exactly the known 6).

## 8. Build attempts for y, and the build rules (written 2026-12-15, clock read 16:24:37, BEFORE the build)

### 8.1 Trying to measure y (pivot height): all failed, so y is a GUESS
Code: scripts/14-hinge/explore_side.py, side_measure.py, front_marks.py; overlays in results/14-hinge/explore,
side, marks. Every overlay was looked at by Claude (SEEN).
1. Side photo, background-coloured lens holes + grey-metal test: holes missed on most specs (shine breaks the dark
   ring); metal test caught shine and lens edges. FAILED.
2. Side photo, near temple centre line (fitted, right on 21 of 21 by eye) against the near front's top and bottom,
   scaled by the front height: the near front's top could not be found reliably:
   a) first 0.5% of columns: caught only a corner (ratios above 1 on Spencer, Emory, Mandi, Pacific). FAILED.
   b) first 6% of columns: right on 19, wrong on Pacific (far rim's arch). FAILED as a general rule.
   c) trace the top edge until it jumps: near and far rims join smoothly, the trace ran into the far rim (wrong on
      Pacific, Botanist, Emory, Tower, probably Morla). FAILED.
   Three failures of one idea: stopped (rule 25), not tuned further.
3. Front photo, automatic rivet-like marks: shine on glossy frames is found as "marks" on specs with none (Gaston,
   Kenneth, Effect, Zenni #2025621); symmetric pairs also appear from symmetric studio light. FAILED as a measurement.
By-product (observation, not used as output): on the 16 specs where the far hinge box was right by eye, the far
hinge centre sat within -0.12 to +0.24 temple widths of the far temple's centre line (hinge plate on the temple).

### 8.2 Build rules (fixed before the build; AMENDED during and after it: inset, y fallback wording, labels, C6, C7, see section 10)
Frame: front frame (mm; origin nose-rest point; x across, + = wearer's left; y up); z backwards from the front face.
1. x, Zenni (8): x_right = -W/2, x_left = +W/2 (c = 0: tested on 4, ASSUMED on the 4 side-cut). SELLER.
2. x, EyeBuyDirect (21): x_right = outer_right_x + 4.44, x_left = outer_left_x - 4.44, where 4.44 mm = median of
   the 4 measured Zenni insets (2.19, 3.14, 5.73, 6.76). Range written from 2.19 to 6.76. PHOTO-BASED ESTIMATE
   (inset borrowed from another seller, said in the record).
3. y, all 29: GUESS = the y of the front outer edge point on that side (front-29.json). On the 4 side-cut Zenni
   (no outer edge point): GUESS = lens box top (lens centre y + B/2) + the median of (outer edge y - lens box top)
   over the other 25 specs. Labelled GUESS, never "measured".
4. z, all: 5 mm GUESS (= the front depth guess; hinge assumed at the back face).
5. Pin direction (0, 1, 0) = vertical: GUESS. Opening angle 90 degrees: GUESS (design value; not the photo pose).
6. Hinge hardware size: NOT MEASURABLE (no reliable scale in the side photos, 8.1).
7. hinge_type: "spring" where the seller tag exists (EyeBuyDirect 8, Zenni #2010621), else "not listed". SELLER.
   Photo note: long housing seen (Bristol, Effect, Morla, Tower, Emory, Finn, Mandi) = PHOTO OBSERVATION.
8. mounting_style: "rivet-like marks visible" on the 9 seen by eye (section 1), else "mounting style not
   determined". PHOTO OBSERVATION.
9. Checks (none circular):
   C1 EyeBuyDirect: |x_left| - |x_right| (each side from its own outer edge point): warning if > 2 mm.
   C2 Zenni with an outer edge point (4): pivot |x| <= outer edge |x| (pivot inside the outline), else warning.
   C3 y left - right (from independent outer edge points): info.
   C4 On the 9 mark specs: symmetric mark pairs (|dy| <= 1 mm, |x_r + x_l| <= 2 mm) from front_marks.py, mean
      height vs the y GUESS: info only (marks are not proven fasteners).
   C5 Every value has value, unit, source; "not measurable (photo cut)" kept.
10. Output: results/14-hinge/hinge-29.json (schema hinge-v1) + one overlay per spec on the front photo.

## 9. Build result (2026-12-15, clock read 16:29:43)

Output: results/14-hinge/hinge-29.json (schema hinge-v1, 29 records), overlays results/14-hinge/<spec>_hinge.jpg,
sheets hinge_sheet_1..3.jpg. Code: scripts/14-hinge/build_hinge.py (rules 8.2), front_map.py (front mapping,
validated: 0.000 mm against front-29.json on all 29).
- Pivot x: Zenni 8 from seller W/2 (SELLER); EyeBuyDirect 21 = outer edge point minus 4.21 mm (range 1.54 to
  6.38), ESTIMATE. Inset = median of the 4 Zenni insets computed in the build from the same edge points (2.95,
  1.54, 6.38, 5.48). Fix during the build: v1 hard-coded T3's values (measured to the outermost pixel, not the
  edge point): about 0.2 mm mismatch; now computed from data (test H03 guards it).
- Pivot y: GUESS on all 58 sides (outer edge point y; the 4 side-cut Zenni: lens box top - 4.97 mm, the median of
  50 sides). By eye on all 29 overlays: every pivot sits on the endpiece where the temple attaches; on the 8 specs
  with symmetric mark pairs, the guess is within -0.80 to +1.16 mm of the mark height (C4, info only).
  Effect y = -8.56 mm is right: its origin (nose-rest point) is on the aviator top bar (checked on the overlay).
- z 5 mm, pin vertical, opening 90 degrees: GUESS. Hardware size: not measurable.
- hinge_type: spring 9 (seller), not listed 20. mounting_style: marks visible 9 (by eye), not determined 20.
- Checks: C1 EyeBuyDirect left/right |x| difference at most 1.48 mm (Romy), no warning. C2 Zenni pivots inside the
  outline on all 4 measurable. C6 pivot beyond the lens edge: 1.44 to 8.46 mm on 26 specs; WARNING on Zenni
  #2018921 (-0.47 / -0.53 mm) and #2030321 (+0.03 / -0.03 mm): seller W/2 lands over or on the lens box, which
  is impossible for a full rim. Zenni #2025621: only 0.44 / 0.56 mm (thinner than any rim seen): suspicious.
  [WRONG, corrected in section 10: the box test was x only; against the real lens outline these points are
  outside the lens by 1.59 to 1.96 mm. "Impossible" is withdrawn.]
- These 3 are exactly the 3 Zenni seller-conflict flags of the lens step. So section 6's idea ("the flags may only
  be a definition mismatch") is REFUTED for #2018921 and #2030321: even read as hinge-to-hinge, their W does not
  fit A and DBL. Listed in tests/exceptions.json (key hinge_x_over_lens) with evidence.
  [WRONG, corrected in section 10: not refuted; the exceptions were removed.]
- Tests: test_hinge.py H01 to H09 added (cases.json with reason, evidence, challenge, history). First run 32 of 33
  (H08 failed on the 2 specs above; test kept strict, exceptions listed). Final: 33 of 33 passed. Snapshot not
  updated (only on the owner's acceptance).

## 10. Owner's second review (pasted 2026-12-15) and Claude's tests (clock read 16:46:42)

Each point tested, not accepted blindly:
1. "The 'impossible' conclusion for 2 Zenni is not supported": CONFIRMED. scripts/14-hinge/contour_check.py puts
   every pivot against the real 2D lens outline (seller A x B, and the visible opening): 0 of 58 inside; smallest
   distance outside the seller-size outline 1.59 mm (#2018921), #2030321 1.72 to 1.86 mm, #2025621 1.96 mm; against
   the visible opening 2.5 mm or more. The x-only box rule (old H08) ignored that the lens corner curves in at the
   pivot height. Claude's "impossible" and "section 6 refuted" were wrong (section 9, marked). Section 6 stands as
   written: the Zenni flags MAY be a definition mismatch; not proven either way.
   Fix: H08 is now a 2D outline test; exceptions hinge_x_over_lens removed; C6 renamed "x beyond lens BOX edge"
   (width arithmetic only, says so); C7 added = 2D distance outside the lens outline (all 58 > 0).
   Strength proven: a broken copy (Aura's right pivot put on its lens centre; a Zenni label without "ASSUMED") is
   REJECTED, 30 of 34 (H08, H10, also H03, H07 fail); the copy was deleted.
2. "Zenni x = seller separation + a centring assumption": CONFIRMED. The centring evidence is the outer-edge midpoint
   and bridge centre (T2), not the screw midpoint. Label now: "SELLER SEPARATION ... + centring on the origin
   ASSUMED (indirectly supported ...)". Test H10 guards it.
3. "EyeBuyDirect x = cross-seller heuristic": CONFIRMED (4 Zenni frames, no evidence of transfer). Label now
   "GUESS (cross-seller heuristic ...)"; the range field renamed "zenni_sample_range_not_an_error_bound".
4. "y stays a guess; mark closeness is a weak check": CONFIRMED. C4 uses mark positions from the automatic detector
   (which confuses shine) on the 9 by-eye specs, and marks may be decoration: C4 is information only, never a
   measurement of the pivot height.
5. "Written rules (8.2) differ from the build": CONFIRMED. Differences, now recorded as amendments (8.2 kept as
   written before the build, as the record):
   - Inset: 8.2 said 4.44 mm (T3 values, measured to the outermost pixel); built 4.21 mm = median of the 4 Zenni
     insets measured to the same outer edge POINT the EyeBuyDirect x uses (2.95, 1.54, 6.38, 5.48). Sample range
     1.54 to 6.38 (8.2 said 2.19 to 6.76).
   - y fallback: 8.2 said "median over the other 25 specs"; built = median over the 50 sides of those 25 specs
     (-4.97 mm). Same data, stated per side.
   - x labels changed (points 2, 3). Checks C6 (reworded) and C7 (new) added after the build; old H08 replaced.
Tests after the fixes: 34 of 34 pass (H10 new). Snapshot NOT updated.
Status after this review: a PROVISIONAL placement for drawing the temples, not a measured hinge:
x Zenni = seller separation + centring assumed; x EyeBuyDirect = cross-seller GUESS; y, z, pin, angle = GUESS;
hardware size not measurable; temple length and spring tags = SELLER; marks = observations only.

## 11. Accepted as PROVISIONAL (owner's word 2026-12-15; snapshot saved 16:52:09; written 16:52:19)

Owner: "yes accept as provisional and save the snapshot but before that check once again". Final audit before
saving (Claude):
- Every number quoted in sections 0, 9 and 10 recomputed from hinge-29.json by scripts/14-hinge/audit_numbers.py:
  all match (inset 4.21, y offset -4.97, spring 9, marks 9, C1 max 1.48 Romy, C2 insets, C7 min 1.59 / 1.72 / 1.96,
  C6 box warnings only #2018921 and #2030321, y labels all GUESS).
- GAP FOUND: the snapshot covered only the lens and the front, so saving it would not have protected the hinge.
  Fixed: snapshot_values() now includes the hinge (x, y per side, x/y labels, type, mounting); new test S03.
- Records made readable: section 0 (final state, each value's source, proof and test); old sections marked
  superseded or amended; section 7 updated; README (eyewear-reconstruction and tests) and docs/06 (B9 to B11, C, D)
  updated.
Runs: before accept 34 of 35 (S03: no hinge snapshot yet, expected); --accept at 16:52:09; then 35 of 35 ACCEPTED.
Rejection test repeated with the snapshot in place: the broken copy fails H03, H07, H08, H10 and S03 (30 of 35,
REJECTED); the copy was deleted.

## 12. Formulas, logic and learnings (written 2026-12-15, clock read 17:03:56; for reuse, like 12-lens.md section 9)

Formulas (front frame: mm, origin nose-rest point, x across + = wearer's left, y up, z backwards):
1. Zenni pivot x = -W/2 (right), +W/2 (left). W = seller frame width = hinge screw to hinge screw. Centring
   (c = 0) assumed; support: outer-edge midpoint and bridge centre within 0.2 mm.
2. Zenni inset per side = (|x_outer_edge_right| + |x_outer_edge_left|) / 2 - W/2, on the Zenni specs with both
   outer edge points (4): 2.95, 1.54, 6.38, 5.48 mm. Inset = median = 4.21 mm.
3. EyeBuyDirect pivot x = x_outer_edge -+ 4.21 (right: + 4.21, left: - 4.21). GUESS (cross-seller).
4. Pivot y = y_outer_edge (GUESS). No outer edge point (photo cut): y = (lens centre y + B/2) + median over the
   other sides of (y_outer_edge - (lens centre y + B/2)) = lens box top - 4.97 mm.
5. z = 5 mm; pin direction (0, 1, 0); opening angle 90 degrees: GUESS.
6. Outer edge point (from the front step) = mean of the outer outline points within 1 mm of the outermost x.
7. Lens outline in mm (for checks): x = cx - A/2 + u*A, y = cy + B/2 - v*B (u, v from lens-29; cx, cy lens centre).
8. Check C7 = signed distance from the pivot to that outline; must be > 0 (outside the lens). Min 1.59 mm.
9. Check C1 = |x_left| - |x_right| (EyeBuyDirect), limit 2 mm; H07 y left - right, limit 2 mm.

Learnings (what may behave differently on other data):
1. Part order = physical dependency (the temple turns around the hinge pin), never how much data a part has.
2. A point computed in another part is only an input: the front's outermost point is not the hinge.
3. A seller number means what that seller's definition says: Zenni W = hinge to hinge; EyeBuyDirect W fits no single
   definition (front width - W = -2.0 to +6.5 mm per side). Store each seller's definition.
   [Update 2026-12-15 23:03:04: EyeBuyDirect's FAQ states screw to screw too (section 13); its listed numbers still
   conflict with that on some specs (Suze). Stated definition and numeric consistency are two separate checks.]
4. No fixed hinge inset exists (Zenni 1.54 to 6.38 mm). A value borrowed from another seller is a GUESS; a small
   sample's range is not an error bound.
5. Hinge height could not be measured from these photos: side photos are angled (near and far rims join; shine
   breaks edges); automatic rivet detection mistakes shine for marks. After 3 failures of one idea: stop, label GUESS.
6. Test in the real geometry: an x-only lens-box test wrongly called 2 points "impossible"; the 2D outline test
   showed all 58 outside the lens. Strong words need a test that can decide them.
7. Labels must say exactly what a value is: "seller separation + centring assumed", "GUESS (cross-seller)",
   "not listed" (not "plain"), "mounting not determined" (not "hidden"); a mark is not proof of a rivet.
8. Material did not decide the mounting (marks on 6 of 18 acetate, 3 of 11 plastic).
9. Counting: count specs, not text lines ("24 rivets" was lines; true 9).
10. Checks must not be circular: a mirrored value or x from W/2 cannot test itself against W.
11. Rules changed during a build are written as dated amendments at once; the tests check the code, so the
    written rules must be compared with the build by hand (done in section 10).
12. Every new part: add its tests AND add it to the snapshot (the hinge was first missing from the snapshot).
13. Works only for: full-rim frames with a visible outer edge in a straight front photo; Zenni-style hinge-to-hinge
    width. Not tested on metal, rimless, wrap-around frames, or sellers with other definitions.

## 4a. Output draft v1 (SUPERSEDED 2026-12-15 16:04:59 by section 5; kept as the record)


Frame: the front's frame (mm; origin nose-rest point; x across, + = wearer's left; y up) plus z = backwards from
the front face. One record per spec, each side (right, left):
1. Pin position x, y, z (mm).
   - x: front outer edge point (front-29.json) moved inward by the hinge inset: GUESS until measured. Zenni: also
     seller W / 2, because Zenni measures W hinge screw to hinge screw (comparison; 3 of 8 Zenni have a W conflict).
   - y: from the side view, hinge height as a ratio of the front height (PHOTO SHAPE) x front height (front step).
     Cross-check on the 9 specs with front marks: mark height from the front photo (already in mm via the lens anchor).
   - z: endpiece thickness from the side view joint line, as a ratio, x front height: ESTIMATE; else 5 mm GUESS.
2. Hinge size (length along the temple, height): side-view ratio x scale from the seller temple length:
   ESTIMATE, only where the hinge is visible (19 EyeBuyDirect, 1 Zenni); else GUESS. Risk: the visible hinge is on
   the far temple, further from the camera than the near temple used for scale (perspective).
3. Pin axis: vertical in the front frame (front assumed flat, no tilt): GUESS.
4. Opening angle: about 90 degrees to the front (patents US 5980039, US 4050785): GUESS for all.
5. Checks: left and right pins same height within 2 mm; mirror in x within 1 mm; pin inside the front outer edge;
   side-view height vs front-mark height (9 specs); Zenni pin distance vs seller W (comparison only).
6. Labels on every value: SELLER / PHOTO SHAPE / LENS ANCHOR / ESTIMATE / GUESS; "not measurable (photo cut)" kept.

Point for the owner (difference with the agreed order): the order puts "hinge type (plain or spring)" under part 9
(small details). The data for type and mounting is collected above (seller tags, front marks) but NOT put in the
hinge output until the owner decides whether it stays in part 9 or moves here.

Why superseded: owner's review + tests in section 4 (fixed inset wrong; outer edge point used as hinge; "probably
plain" and "hidden" unsupported; circular checks; temple-length scale wrong because the temple is foreshortened).

## 7. Not answered (updated after the build, 2026-12-15)
- EyeBuyDirect hinge inset: no measurement on that seller; only Zenni's sample range.
- Pivot y: no working way to measure it from these photos (section 8.1: three methods failed); and no true hinge
  positions exist to test any method.
- Whether the 3 Zenni seller-width flags are a definition mismatch or bad data (section 6; section 10 point 1).
- Barrel count, screw size: visible on a few sharp side views only.
- Whether #220421's stars or other front marks are hinge fasteners.

## 13. New seller-definition evidence: EyeBuyDirect width (2026-12-15, clock read 23:03:04; owner's word)

Found while preparing the temple tip. EyeBuyDirect's own FAQ, saved on its product pages, says: "when measuring
frame width, you need to measure from temple screw to temple screw" (work/pages/www.eyebuydirect.com/
i6b-ebd-p-aura-jet-black-18089.html; the same sentence is on 12 of 12 saved EyeBuyDirect product pages).
What this changes: the EyeBuyDirect width DEFINITION is no longer "unknown": it is stated as screw to screw, like
Zenni's.
What it does NOT change: the numerical conflict stays unresolved. Measured front width minus seller W is -2.0 to
+6.5 mm per side on EyeBuyDirect (section 4 T4), and Suze's W (143) is wider than its measured front (139.0); a
screw-to-screw width cannot be wider than the front. So the listed numbers are not all consistent with the stated
method. Hinge positions are NOT changed (the accepted provisional hinge and its snapshot S03 stay). Any use of
EyeBuyDirect W for the hinge needs the owner's word and a test of each spec's consistency first.
Also still to update with the owner's word: scripts/13-front/data_check.py records EyeBuyDirect W as "unknown
(not found)" (front step, accepted); the text there is now out of date.
Update (2026-12-15, clock read 23:11:41, owner's word): scripts/13-front/data_check.py now records, per seller, the
measuring instruction, "published width follows it: not established" and "numeric consistency: checked separately
(apparent conflict on Suze)". Front rebuilt: 0 value differences outside that text; 45 of 45 tests.
