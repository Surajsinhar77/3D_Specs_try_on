# 22. Final check (part 10): output list, minimum input, data check, small test (plan, before any build)

Written 2026-12-17 after the clock read 12:43:07. Owner's word: "yes continue don't make any mistake, recall everything".
Order as the playbook: output list -> minimum input -> data check -> fixed rules -> run. Status: PLAN; nothing built.
The agreed wording (docs/06-SCALE-LESSONS.md E, item 10): "put all parts together into one spec and check the weight
against the seller's weight."
Scope, from the root-cause note (docs/05-ROOT-CAUSE-OF-FAILURE.md 2 point 7): "The 3D model is the output. Wrong: the
output is the list of numbers and labels per spec; 3D is drawn from it." So this part assembles records and checks
them; it does NOT build a GLB (the goal's GLB, docs/00-GOAL.md, is drawn from these records later, on the owner's word).
Before writing, each planned value was checked against the mistake rules (mistake 44): exact names; no mm from photo
pixels; "can" only after a test; nothing derived for one part from another part's number; priors only for their own
material; no "seen" claim without a record.

## 1. Output list (per frame)

1. spec: the 9 part records assembled into ONE record, every value and label COPIED from its part file (never
   recomputed, never relabelled): lens, front, hinge, temple (arm), temple tip, nose pads, depth and curve, look, small
   details.
2. consistency: the results of the cross-part checks for this frame (same frame and product id in all 9 files;
   references equal their source: the existing tests X01-X03, T02, P02, N02, D03, G05), passed / failed.
3. label_summary: how many values carry each label (SELLER, LENS ANCHOR / PHOTO SHAPE placed by LENS ANCHOR,
   PHOTO-DERIVED / PHOTO-BASED ESTIMATE, GUESS, NOT MEASURABLE, BY EYE, RENDER CHOICE, ...), so a reader sees how much
   of each frame is data and how much is guessed.
4. weight_check (a CHECK of the assembled guesses, not a measurement): seller weight; predicted weight with its range;
   result "inside range" / "outside range" / "not checkable" with the reason; frames off by more than 20 % flagged for
   review.
5. pending: every part's pending items for this frame, gathered (nothing dropped).

## 2. Minimum input

The 9 accepted part files (results/12-lens ... results/21-small-details), sizes.json (seller weight and material), the
saved seller pages (how the weight is defined), and sourced densities.

## 3. Data check (done 2026-12-17; scripts/22-final-check/data_check.py -> results/22-final-check/data_check.json;
weight_definition.py -> weight_definition.json)

- The 9 part files: 29 records each. What carries mm (counted by script): lens sizes SELLER; front outline / width /
  height LENS ANCHOR; front depth GUESS 5.0 (29); hinge pivot x SELLER SEPARATION 8 / GUESS 21, y and z GUESS 29;
  temple length SELLER, temple height GUESS 22 / PHOTO-BASED ESTIMATE 7 (8.8 mm GUESS includes the far-temple strip);
  tip single-arm height GUESS 22 / PHOTO-DERIVED ESTIMATE 7 (corrected, strip removed: 16-temple-tip.md 14-15), tip
  side-to-side thickness ACETATE SHEET PRIOR 4.0 on 17 (acetate only); nose pad setback and angles NOT MEASURABLE;
  depth and curve: five values NOT MEASURABLE; look and small details: no mm.
- Seller weight listed on 29 of 29: acetate 15-33 g, "Plastic" 10-23 g, "Acetate, Metal" 16 g (Jasmine).
  Frames by shop and material: EyeBuyDirect Acetate 15, Plastic 5, Acetate+Metal 1; Zenni Plastic 6, Acetate 2.
- Weight definition: all 21 saved EyeBuyDirect pages carry, in the page code, "All EBD frame weights displayed are
  without the lenses" (weight_definition.json; a first pattern matched an FAQ sentence "we do not offer frames without
  lenses" and was tightened before counting). Zenni: not stated on any of the 8 pages (search 2026-12-17 found no Zenni
  statement either). So Zenni weights may or may not include the demo lenses.
- Density (search 2026-12-17): cellulose acetate 1.27-1.34 g/cm3 (Dutch plastics identification database) and
  1.25-1.35 (CAMEO, MFA Boston); TR-90 about 1.10-1.15 (retailer pages only, no datasheet value read). The shops'
  "Plastic" does not say which plastic, so no density can be assigned to it (mistake 44: priors only for their own
  material).
- Earlier weight use: the tip part already used the seller weight in a sensitivity test of the temple thickness
  (16-temple-tip.md 14 rule 6: implied front thickness 3-8 mm, metal 1.5 / 2.25 / 3.0 g assumed). Not repeated here.
- Existing cross-part tests (run_all.py --list): X01-X03 (lens-front), T02 (temple root = hinge pivot), P02 (tip =
  temple references), N02 (nose = front references), D03 (depth = front), G05 (details marks vs hinge). Missing: one
  check that all 9 files hold the same 29 frames with the same product ids.

## 4. Small test before any "can" (scripts/22-final-check/exp_weight.py -> exp/exp_weight.json; rules in its docstring,
fixed before the run)

T1 weight from the assembled records vs the seller weight, on EyeBuyDirect "Acetate" frames only (weight known to
exclude lenses; density sourced): mass = 1.30 g/cm3 x [ (front outer outline area - both lens openings) x front depth
5.0 GUESS + 2 x seller temple length x single-arm height x 4.0 mm ACETATE PRIOR ] + metal 2.25 g (the tip part's assumed
range 1.5-3.0 g). No fitted parameter. Baseline: the set's median seller weight. PASS: smaller mean absolute error than
the baseline AND Spearman >= 0.5.
- Checked on 3 frames by hand BEFORE the run (mistake 45 i): lens uv spans 0-1; Aura outer area 4386 mm2 = 71 % of its
  134.8 x 46 mm box, lens 81 % of 50 x 41; temple 2 x 140 x 6.24 x 4 = 6989 mm3; 1.30 x 12.22 + 2.25 = 18.1 g.
- AMENDMENT before the full run: the first example used the temple part's temple_height (8.8 mm GUESS, which includes
  the far-temple strip); changed to the tip part's corrected single-arm height (the physically right size); metal
  2.25 g added (the tip part's own assumption). Written in the script docstring.
- Result (n = 15): mean absolute error 2.17 g vs baseline 3.40 g (median 20 g); Spearman 0.838; mean signed error
  -0.94 g. PASS.
- Counter test (exp_weight_counter.py, written AFTER the run, a diagnostic): front area replaced by the set median ->
  3.41 g (= the baseline): the agreement comes from the per-frame front shape placed in mm by the lens anchor, not
  from the constants. Metal 0 -> 3.25 g, 3.18 g too light on average: some mass is not modelled (metal and / or a
  thicker front; the two cannot be separated here).
- Over 20 %: Morla only (seller 33 g, predicted 23.9 g, -27.6 %). Likely cause (a HYPOTHESIS, not tested, mistake 42):
  a front thicker than the 5.0 mm GUESS; the seller page calls it "chunky black acetate". Next largest: Botanist +18 %,
  Romy -15.5 %, Pacific -13.2 %.
- Limits: 15 frames, one shop, no held-out set (no other frame has built parts); the 4.0 mm thickness default was set
  in the tip part from a source (Mazzucchelli) after a test that also looked at seller weights, so a mild circularity
  cannot be excluded; a PASS here means "the assembled sizes are not contradicted by the seller weight", NOT "the sizes
  are measured".

## 5. What this part can and cannot give (honest scope)

- CAN (tested): a weight check for EyeBuyDirect acetate frames (15), with a predicted range and a review flag.
- CANNOT now: a weight check for Zenni (weight definition not stated; "Plastic" kind unknown), EyeBuyDirect "Plastic"
  (5: kind unknown, no density), Jasmine (metal mass unknown). These get "not checkable" with the reason.
- The weight check does not correct any size (it would be deriving a part's number from another, and the depth vs
  metal split is not decidable): a mismatch is a review flag only.
- No GLB here (docs/05 2 point 7).

## 6. Proposed rules (to fix with the owner before the build)

1. The assembled spec copies every value and label exactly from the 9 accepted files; a test recomputes nothing but
   checks equality with the sources.
2. A new cross test: all 9 files hold the same 29 frames with the same product ids (the one missing check).
3. label_summary counted by script from the copied labels (first word of the source, as the parts write them).
4. weight_check only where the weight definition and the density are both known (EyeBuyDirect acetate); range from
   density 1.27-1.34 and metal 1.5-3.0 g; "outside range" and |error| > 20 % flagged for review, never "fixed".
5. pending lists gathered from every part file's header and records.
6. Tests in tests/test_final.py (id letter checked unused first); no names or hand lists in code; snapshot only with
   the owner's word.
