Status: BUILT v4 (section 15, clock read 23:57:52): tip-29.json, 52 of 52 tests, scenarios passed. Waiting for the owner's acceptance (snapshot not saved). Not a measured tip.
Nothing built. Part 5 of the order in docs/06 section E (Temple tip).

# 16. Temple tip: scope, inputs, checks, output spec (draft)

## 1. Scope (owner's review, 2026-12-15)
- The temple step already gives, by ISO 8624, the whole angled part after the bend: length of drop l2, tip angle,
  bend point, end point (results/15-temple/temple-29.json, accepted PROVISIONAL, snapshot S04).
- The temple-tip step does NOT recompute any of those; it stores references to them.
- "Tip" here means only the TERMINAL END REGION: the end shape, the visible band height along the drop, and whether
  a separate sleeve is visible. (ISO's "drop" = the whole part after the bend; the tip = its end.)

## 2. Inputs
1. Temple step (references only): bend point, end point, l2, tip angle, temple height; status per spec (7 measured,
   22 GUESS, 0 abstain); the temple's photo evidence (view status, tip border px, fit_sane).
2. Seller: no tip information on any of the 29 (sizes.json and saved pages searched: no tip length, shape or
   sleeve; the pages hold only the shop's general FAQ text). Material (acetate 17, plastic 11, acetate + metal 1)
   does NOT establish whether a sleeve exists (owner's review).
3. Photos: side photos of all 29 (true side 8 Zenni; angled 20 EyeBuyDirect; ambiguous 1, Mandi); folded inside
   views 21 EyeBuyDirect (tip inner side; shape only).
4. Not available: inward curve toward the head and side-to-side thickness (no top view).

## 3. Checks done (results/16-temple-tip/checks/tips_1..2.jpg; scripts/16-temple-tip/tip_sheet.py; by eye)
- v1 of the sheet cut tall crops at 450 px and hid the tip end on several specs (Bristol, Hubris, Romy, Tower,
  #125221, ...): found by looking, fixed (whole crop fitted); all verdicts below are from v2.
- Separate sleeve (a seam, or a material or colour change near the end): NOT VISIBLE on 29 of 29 (the same colour
  and pattern run to the end, e.g. Botanist multicolour, Hubris wood). "Not visible" is not proof of none.
- End shapes seen: mostly rounded; flat or squared ends on Morla, Zenni #2010621, Finn; paddle-like widening near
  the end on Bristol, Spencer, Firefly, Pacific, Zenni #220421.
- These are BY-EYE observations on 29 specs: for 3M+ specs they must come from data rules; the eye results are only
  the check of those rules (no hand lists in code: test T08 style).

## 4. Output spec v1 (SUPERSEDED by section 7; kept as the record)
Frame and labels as in the temple step; every value with source and method.
1. References (not recomputed): temple record's bend point, end point, l2, tip angle, temple height, status.
2. Visible band height profile along the drop: band height (up-down size in the side photo) every 2 mm of path from
   the bend to the end, in mm (scale = the temple step's L / path px).
   - Specs whose temple is measured (true side view, tip whole, fit_sane: 7 Zenni): PHOTO-DERIVED ESTIMATE
     (joint-proxy scale, perspective unverified).
   - Others: GUESS = constant = the temple's height value, or NOT MEASURABLE if the temple abstained.
   Never called cross-section thickness (no view shows side to side).
3. End cap: the last part of the drop, defined by geometry: the final length equal to the local band height (where
   the end rounds off). Stored as its outline (normalised 0..1, PHOTO SHAPE) and one number, end roundness =
   end-cap area / area of a half-disc of the same band height (about 1 = round end; lower = flat or pointed;
   rule and threshold fixed before the build). Measured on the 7; others NOT MEASURABLE (angled views distort the
   end; no GUESS for a shape class).
4. Sleeve: per photo "visible / not visible / unclear" from a data rule (colour difference between the end cap and
   the mid-drop beyond a threshold fixed before the build); the by-eye result (not visible on 29) is the check.
5. Inward curve toward the head, side-to-side thickness: NOT MEASURABLE (no top view).
6. Checks: references equal the temple values exactly (cross-part, like T02); profile length = l2 within tolerance;
   band heights > 0; end roundness inside 0..1.5 (sanity only); no names or hand lists in the code; a
   snapshot test only at the owner's acceptance.
What it is NOT: a measured tip; only 7 true side views give the end shape; no top view.

## 5. Not answered
- Whether a sleeve exists where none is visible.
- The inward curve and side-to-side thickness.
- The end-roundness threshold for "round" vs "flat" (to be fixed from the data before the build, written first).

## 6. Owner's review of the draft (pasted 2026-12-15) and Claude's tests (clock read 23:11:41)
1. "The roundness number does not work": CONFIRMED by calculation. With band height h and the end cap = the last
   stretch of length h: a round end = half-disc + half-length rectangle = pi h^2/8 + h^2/2 = 0.89 h^2 -> ratio to a
   half-disc 2.27; a square end = h^2 -> 2.55. So a flat end scores HIGHER than a round one; the number is removed.
2. "Measure band height across the band, not up-down": CONFIRMED. On the drop (tip angle about 29 degrees) a
   vertical run overstates the across-band size by 1/cos(29) = 1.14 (14 %). Checked the temple step too: its height
   is a vertical run on the straight part, whose tilt in the photo is 0.54 to 7.41 degrees (new field
   side_axis_tilt_deg in bend_iso.json) -> overstatement at most 1/cos(7.41) = 0.8 % (about 0.07 mm on 8.8 mm):
   negligible, recorded in 15-temple.md 13. Temple values unchanged (0 differences), 45 of 45 tests.
3. "2 mm is sampling, not accuracy; give normalised position and uncertainty": AGREED.
4. "#220421 stays GUESS (fit invalid)": AGREED (it is already a GUESS in the temple step).
5. "Sleeve not visible is not no sleeve; colour continuity can miss a similar-material sleeve": AGREED.
6. data_check.py: UPDATED with the qualified wording (measuring instruction / published width follows it: not
   established / numeric consistency checked separately, apparent conflict on Suze). Front rebuilt: 0 value
   differences outside the definition text (scripts/13-front/compare_front.py); 45 of 45 tests.

## 7. Output spec v2 (DRAFT for the owner's approval), one record per spec and side
1. References only (not recomputed): the temple record's bend point, end point, l2, tip angle, temple height, status.
2. Band thickness profile along the drop: the silhouette's thickness PERPENDICULAR to the local direction of the
   traced centre line, sampled every 2 mm of path from the bend to the end (sampling spacing, not an accuracy
   claim); each sample stores s (mm from the bend) and s / l2 (0..1); mm by the temple's scale (L / path px).
   - Specs whose temple is measured (7): PHOTO-DERIVED ESTIMATE; uncertainty written per value: pixel step (1 px =
     about 0.13 mm at these scales), scale from the joint-proxy path (unverified), perspective unverified.
   - Others: GUESS = constant = the temple's height (labelled), or NOT MEASURABLE if the temple abstained.
3. Drop outline (no "end cap" region and no numeric shape score): the whole drop's silhouette outline in
   normalised coordinates (along the centre line: s / l2; across: offset / median thickness), PHOTO SHAPE, on the 7
   only; others NOT MEASURABLE. A by-eye shape note (rounded / flat or squared / paddle) is stored in a separate
   observation file, labelled "by eye, these 29 only", never used as a rule in code. A numeric shape score is
   deferred until its region and behaviour are defined and checked against these examples.
4. Sleeve: "visible / not visible / unclear" from a data rule (colour or texture change between the last part of the
   drop and the mid-drop, threshold fixed before the build); "not visible" is not "no sleeve"; a sleeve of similar
   material can be missed. The by-eye result (not visible on 29) is only the check of the rule.
5. Inward curve toward the head, side-to-side thickness: NOT MEASURABLE (no top view).
6. Checks: references equal the temple's values exactly; profile spans the drop (first s near 0, last s near l2);
   thicknesses > 0; no names or hand lists in code; abstain (not crash) on degenerate data; snapshot test only at
   the owner's acceptance.

## 8. Build rules (fixed 2026-12-15, clock read 23:14:44, BEFORE the build; any change = dated amendment)
Inputs read from files (never copied by hand): temple-29.json (references, status), bend_iso.json (centre line,
bend and end px, flipped, photo path; added fields only, temple values unchanged), the side photos.
1. Who is measured: specs whose temple status is "measured" (7). Others: thickness GUESS = constant = the temple's
   height; outline NOT MEASURABLE; abstained temple -> everything NOT MEASURABLE.
2. Scale: mm per px = L / (l1_px + l2_px) of that spec (the temple step's scale; joint-proxy, unverified).
3. Samples: along the stored centre line, from the bend (bend_px) to the end (end_px), every 2 mm of path.
4. Thickness at a sample: local direction = line through the centre points 5 before and 5 after; step from the
   centre along +normal and -normal in 0.5 px steps until the photo leaves the object for more than 1 px; thickness =
   the two distances added; mm by rule 2. Each sample stores s (mm from the bend), s / l2, thickness, and the
   uncertainty note (1 px step = scale mm; scale and perspective unverified).
5. Overlap with the other temple (true side views show both tips close together): a sample thicker than 1.6 x the
   median thickness of the first 30 % of the drop is labelled "merged with the other temple" and gets no value.
6. Outline: the two edge offsets (upper, lower) per sample, divided by the median thickness: PHOTO SHAPE.
7. Sleeve (every spec with a tracked temple whose fit is sane; else "unclear"): median Lab colour of the pixels
   within 0.3 x thickness of the centre line in the last 10 % of the drop vs in 40 % to 60 % of the drop;
   colour difference (CIE76) > 15 -> "visible change (possible sleeve)", else "not visible". 15 is a judgement
   (clearly above the variation of one material); it is checked against the by-eye result (not visible on 29): any
   disagreement is looked at and recorded, not tuned away.
8. By-eye end-shape notes: a separate observation file, never read by the build's rules.
9. Output: results/16-temple-tip/tip-29.json (schema tip-v1) + an overlay per measured spec; tests test_tip.py;
   scenarios: references changed -> rejected; degenerate data -> abstain, no crash; repeat build identical.

### 8a. Amendments after the first build run (2026-12-15, clock read 23:16:34), with the observed cause
Run 1 results looked at (results/16-temple-tip/tip_sheet.jpg, zoom_*.jpg; scripts/16-temple-tip/sheet_tip.py):
- Perpendicular sampling is correct (zoom on #2025621: lines across the band).
- FAULT 1: in true side views the far temple's tip lies beside the near one along part of the drop. Rule 5 used the
  median of the first 30 % of the drop as the reference; on #125221 that part is already overlapped, so the whole
  profile measured both temples (max 16.83 mm). AMENDED rule 5: the reference = the temple's own straight-part
  band (band_px in bend_iso.json, one temple only); a drop sample thicker than 1.6 x that reference is labelled
  "merged with the other temple" and gets no value.
- FAULT 2: the sleeve rule flagged 9 specs where no sleeve is seen by eye (colour differences 17.9 to 81.2). Causes:
  on angled views the near-temple trace is not trustworthy (it jumped on Mandi, Morla, Pacific in the temple step),
  and on #4444921 the end of the drop is overlapped by the other temple. AMENDED rule 7: the sleeve rule runs only
  on measured temples and only on samples not labelled "merged"; with no clean sample in the end 10 % or in the
  40-60 % region -> "unclear". The threshold 15 is NOT changed.

## 9. Build run 2 and why the build is stopped (2026-12-15, clock read 23:17:36)
- With amended rule 5 (reference = straight-part band), NO sample was labelled merged and #125221 reached 20.76 mm.
  Zoom on #4444921 (results/16-temple-tip/zoom_Black_Round_Glasses_4444921.jpg) shows why: every perpendicular
  line crosses BOTH temples; the far temple's inner side (with its white "Made in China" print) lies against the
  near temple along the whole drop. In a true side view the silhouette is the union of the two temples, on the
  straight part too, so neither reference isolates one temple.
- Two overlap rules failed (first-30 % median; straight-part band). Per rule 25, not tuned further.
- The one remaining sleeve flag (#4444921, CIE76 17.9) is false: the white print of the far temple is inside the
  mid-drop colour region. The sleeve rule cannot be trusted on these photos either.
- Conclusion: from silhouettes of these photos, the drop thickness of ONE temple and the sleeve status are not
  measurable. What stays valid: the references to the temple, the by-eye observations (sleeve not visible on 29;
  end shapes), NOT MEASURABLE inward curve and side-to-side thickness.
- tip-29.json from this run (renamed tip-29-INVALID-run2.json) is NOT valid output: its thickness labels say "photo-derived estimate" but the values
  are of two temples together. Not used, no snapshot, no tests added yet.

## 10. Deeper research after the stop (owner: "first understand why, look around the solution, test variety")
Clock read 23:25:12. Code: scripts/16-temple-tip/q3_near_temple.py, q3_medial.py, validate_q3.py, sleeve_q3.py,
view_sheet.py, sheet_e2.py; overlays results/16-temple-tip/e1, e2, checks/q3_*.jpg (all looked at).
Web research:
- Tip types: drop-end ("hockey end", bends down behind the ear) and paddle (straight, flattened end)
  (lens.com "paddle temple", "temple tip"; bantonframeworks.co.uk "drop end vs paddle temples").
- Plastic/acetate temples usually have the tip integrated; metal temples use a separate soft cover (lens.com
  "temple tip"; eyewearbeyond.com) -> background knowledge for "no sleeve visible", not proof.
- Splitting overlapping shapes in silhouettes: ellipse fitting and distance-transform watershed methods exist
  (IEEE TIP 2015 doi 10.1109/TIP.2015.2492828; Talbot and Appleton, core.ac.uk) but assume blob-like objects; medial
  axis gives local width but is sensitive to boundary noise (Macrini et al., CVIU 2011). None splits two thin
  overlapping arms directly.
Why it happened (root cause): in a true side view the far temple lies right behind the near one; the silhouette is
their UNION. Two rules to detect the overlap failed (section 8a, 9).
Experiments:
- E1 three-quarter view, column tracing: the two temples are fully SEPARATE in all 29 three-quarter photos (SEEN), the
  near temple whole with its outer side. Column tracing failed (stopped after about 30 columns: the drop near the tip
  is steep in this view).
- E2 medial axis (skeleton + distance transform = width across the band in any direction):
  front cut v1 by column height: cut on the steep drop (Hubris, Pacific, #2010621); v2 "first tall block from the
  left": kept the whole front (SEEN); v3 by SHAPE: walk the skeleton from the tip, stop at the first junction with a
  long side branch -> the near temple isolated from endpiece to tip on most specs (SEEN on Aura, Pacific, Spencer,
  Firefly, #2010621, #220421); still wrong on Hubris (only the tip), #4444921 (stops before the drop), #2030321 (no
  skeleton).
- E3 validation of the drop thickness: end-region thickness from the three-quarter view (ratio x temple height) vs
  from the true side view (last 10 %): ratio 0.55 to 1.40 on 6 Zenni -> the two views DISAGREE; neither is ground
  truth (true side may still include both temples; three-quarter has an uncorrected perspective change along the
  temple). Also seen: #4444921's true-side end thickness 8.0 mm > its temple height 7.4 mm.
- NEW CONCERN for the accepted temple step: #125221's temple height is 14.3 mm (others 6.8 to 11.6): its straight
  part may also be a union of both temples in the true side view. Not changed; open.
- E4 sleeve on the isolated three-quarter temple, chroma only (a*, b*; ignores white logos, black print, shine),
  end 10 % vs 40-60 %, threshold 15 + a pattern guard (chroma spread in the mid region > 15 = patterned): 27 not
  visible (agrees with the eye), Botanist "unclear (patterned)" (spread 31.4 vs at most 4.5 elsewhere), #2030321
  unclear (no isolated temple). Untested on a real sleeve (none in the 29).
Status: sleeve -> a working data rule (E4). Drop thickness and end shape -> NOT solved with the current photos and
methods; waiting for the owner's solution (his instruction: try variety first, then ask).

## 11. Owner's review 3 (pasted 2026-12-15) and Claude's tests (clock read 23:35:36)
1. "E3 (0.55 to 1.40) is not a valid comparison: it read tip-29-INVALID-run2.json": CONFIRMED. validate_q3.py reads the
   invalid run-2 file. E3 is downgraded: it only shows the estimates cannot be trusted; it does not size any error.
2. "The scale L / (l1_px + l2_px) is not a sound calibration (joint proxy vs screw axis; perspective)": CONFIRMED in
   principle. The endpoint part was bounded earlier (screw offset -3..+6 mm changes r by -0.008..+0.014, i.e. a few %
   on the scale); perspective is not bounded. The bigger fault is item 3.
3. "#125221's side band holds two temples": CONFIRMED and EXTENDED (scripts/16-temple-tip/straight_zoom.py,
   strip_measure.py; results/16-temple-tip/checks/straight_zoom.jpg, looked at):
   - On ALL 7 measured temples the straight-part band has a thin light line inside it, with a strip above it.
   - #125221: the strip carries the hatched texture that its three-quarter photo shows on the temple's INNER face ->
     it is the far temple. For the other 6 the strip is plain; the geometry agrees (the camera is slightly above, so
     the far temple projects higher and its top edge shows above the near one), but a highlight is not excluded.
   - Strip share of the band (median over 169 to 180 columns): #125221 0.26, #2010621 0.08, #2018921 0.23, #2025621
     0.24, #2030321 0.35, #4417721 0.25, #4444921 0.23. IF the strip is the far temple, the accepted temple heights
     are overstated by these shares (e.g. #125221 14.3 -> 10.6 mm; #2030321 9.1 -> 5.9 mm), and so is the GUESS
     median 8.8 mm used for 22 specs.
   - NOT changed (accepted temple step, snapshot S04). A dependency review is opened: see the open item in
     15-temple.md 14; the owner decides.
4. "Keep the separated three-quarter outline as a 2D projected outline only; physical h(s), d(s) and end shape NOT
   MEASURABLE without calibrated multi-view evidence": AGREED (sections 9 and 10 found the same).
5. "Call it surface-change detection, not sleeve detection; no positive example": AGREED.
6. "Next method for metric tips: per-product multi-view reconstruction with camera pose estimation, temples
   allowed to rotate at the hinges, seller length only as a scale after reconstruction, abstain on weak checks,
   validate on a held-out set of physical frames": AGREED as the method to investigate later; not started.

## 12. Temple-tip output spec v3 (DRAFT for the owner's approval)
Per spec and side:
1. References to the temple (not recomputed), as before.
2. Projected outline: the near temple's 2D outline from the three-quarter photo (skeleton junction cut, section 10
   E2 v3), as normalised image coordinates, labelled "PROJECTED OUTLINE (2D photo observation; no mm; not a 3D
   tip)". Where the isolation fails (Hubris, #4444921, #2030321 so far; by automatic checks to be fixed before the
   build): NOT MEASURABLE.
3. Side-profile band height h(s), out-of-plane thickness d(s), 3D end shape: NOT MEASURABLE (no calibrated views).
   If a full model needs values: a GUESS with its population and spread shown (only after the temple-height
   dependency in section 11 item 3 is decided).
4. Surface change near the tip: "no colour change detected / possible surface change / unclear (patterned or not
   isolated)" from the chroma rule of section 10 E4; never "sleeve present / absent".
5. Inward curve: NOT MEASURABLE.
6. Checks: references equal the temple's; outline points inside 0..1; labels as above; no names or hand lists; abstain
   on degenerate data; snapshot test only at acceptance.

## 13. Owner: "why still pixels? go indirectly, understand the physics" (clock read 23:49:47)
Web facts (sources):
- EyeBuyDirect weights are frame only, without lenses ("All EBD frame weights displayed are without the lenses",
  eyebuydirect.com product pages). So the seller weight is a physical measurement of each frame.
- Density: cellulose acetate 1.28-1.34 g/cm3 (Guidechem frame-materials guide; Eastman datasheet); TR-90/PA/PC
  family 1.01-1.20 (same guide, grouped).
- Manufacturing: acetate is sliced into sheets of a set thickness; Mazzucchelli MIDO 2024 product sheets list fronts
  6.0-8.0 mm (some 5.0-6.0) and temples about 4.0 mm (some 3.0 mm) (cdn.shopify.com Mazzucchelli1849 Mido2024 pdf;
  eyewearbeyond.com). Acetate temples carry a metal wire core (lens.com "wire core temple").
Experiments (scripts/16-temple-tip/mass_model.py, mass_fit.py; no new pixel-to-mm: areas come from the front and
lens outlines already in mm through the lens anchor):
- P1 forward model mass = rho x (front solid area x t_front + 2 x temple side area x d) + metal, with the source
  ranges: predicts TOO HEAVY on all 21 EyeBuyDirect specs (median predicted / seller 1.45; seller inside the range on
  8 of 21). Same sign on all = the model is wrong (rule A4): a real front is not a solid slab of sheet thickness
  (bevels, rounded rims), temples taper, and the temple height may include the far temple.
- P2 fit on the 15 acetate specs: seller weight vs front solid area correlation 0.90 (the physics holds for the whole
  frame); but W = a x rho x A_front + c gives a = 10.5 mm and c = 1.5 g for temples + metal: physically impossible.
  Cause: bigger fronts come with bigger temples and the temple side areas barely vary (about 1190-1320 mm2), so the
  weight cannot be split between front and temples (not identifiable). Fit error: median 1.6 g, leave-one-out 1.8 g.
What the physics route gives:
- The temple's side-to-side thickness d (never visible in any photo): a SOURCED DEFAULT of about 4 mm (3 mm in some
  lines) from the manufacturing standard, no pixels. Labelled "SOURCE DEFAULT (industry sheet thickness), not
  measured for this spec".
- A whole-frame mass check (front area predicts weight, r = 0.90) usable later as a consistency test of any 3D model.
What it does not give: the tip's up-down size or end shape in mm, and any per-spec split of weight into parts.

## 14. Build rules v4 (owner's approval 2026-12-15, clock read 23:53:36; fixed BEFORE the build)
Owner: use the 4 mm sheet standard as a sourced default and TEST OTHER VALUES; run the local tip-to-pre-bend taper
ratio in the three-quarter view; apply it with the corrected single-arm height; finish build and tests.
1. Corrected single-arm height (scripts/16-temple-tip/corrected_height.py -> corrected_height.json): for each spec
   whose temple is measured, band height x (1 - strip share), the strip = band part above the thin light line on the
   straight part (strip_measure method, section 11). Label "PHOTO-DERIVED ESTIMATE (far-temple strip removed; strip =
   far temple confirmed on #125221, assumed on the others)". Other specs: GUESS = median of these. The accepted temple
   record is NOT changed; the tip step stores this as its own input.
2. Three-quarter isolation (q3_medial.py v3) gets automatic quality checks: path length >= 0.25 x photo width AND the
   path's tip end within 2 % of the photo width of the object's rightmost pixel; else "isolation failed".
3. Bend in the three-quarter path: the first point after 30 % of the path where the local direction (over 5 % of the
   path) turns more than 20 degrees from the straight-part direction (fitted on 15-45 % of the path).
4. Taper ratio = median width in the last 10 % of the path / median width in the 15 % of the path just before the bend
   (medial-axis width, px / px: no scale). Depth: the tip lies about l2 x cos(tip angle) further back than the
   pre-bend part; the remaining scale error = that depth / camera distance; camera distance is unknown, so the
   output states the error for 300 to 600 mm camera distances (JUDGEMENT range for studio product photos).
5. Tip height (mm) = taper ratio x corrected single-arm height (assumption: the straight part's height near the bend
   equals its height mid-temple: labelled). ESTIMATE where the isolation passed; else GUESS = median ratio x height.
6. Side-to-side thickness d: SOURCE DEFAULT 4.0 mm (Mazzucchelli: temples about 4, some 3). Sensitivity test
   (d_sensitivity.py): for d in 2.5, 3.0, 3.5, 4.0, 4.5, 5.0 mm, the front's effective thickness implied by the seller
   weight, t_front = (W - metal - 2 rho A_temple d) / (rho A_front), must lie between 3 and 8 mm (sheet maximum 8;
   bevels make it smaller); count the specs where it does, for metal 1.5 / 2.25 / 3.0 g. Stored with the default.
7. Surface change: section 10 E4 rule (chroma, pattern guard) on the isolated arm; labels from section 12.
8. Output results/16-temple-tip/tip-29.json (schema tip-v2); tests test_tip.py; scenarios; snapshot only at the
   owner's acceptance.

## 15. Build v4 result (2026-12-15, clock read 23:57:52)
Taper-ratio test (rules 2-4; scripts/16-temple-tip/taper.py, taper_overlay.py; results/16-temple-tip/taper_check.jpg
looked at): isolation passed on 27 (failed: Hubris path too short, #2030321 no skeleton); ratios 0.35 to 1.52.
NOT VALID: in the three-quarter view the arm turns relative to the camera, so the pre-bend window shows the arm's
SIDE FACE (up-down height) while the tip window often shows its EDGE (side-to-side thickness) (#2010621, #220421
seen); the ratio divides two different physical sizes. Depth does cancel, the cross-section direction does not. The
bend detector was also wrong on #220421 (mid-arm). Not used; tip height = GUESS.
Corrected single-arm height (rule 1): 5.68 to 10.62 mm on the 7 measured (#125221 14.3 -> 10.62); GUESS median 6.24 mm
(the temple step's GUESS median was 8.8 mm with the far-temple strip).
Side-to-side thickness (rule 6, d_sensitivity.json): specs with a plausible implied front thickness (3-8 mm), of 15
acetate, for metal 1.5 / 2.25 / 3.0 g: d 2.5 -> 9/14/14; 3.0 -> 14/14/14; 3.5 -> 14/14/13; 4.0 -> 13/13/12;
4.5 -> 13/11/9; 5.0 -> 10/8/8. Weight-consistent range (>= 12 of 15 for every metal mass) = 3.0 to 4.0 mm. Default 4.0
mm kept (source), range stored. Support, not proof (front bevel unknown).
Output results/16-temple-tip/tip-29.json (tip-v2): references to the temple (exact); single-arm height; tip height
GUESS; side-to-side 4.0 mm SOURCE DEFAULT with range 3.0-4.0; projected 2D outline on 27 (NOT MEASURABLE on Hubris,
#2030321); surface change: no colour change 26, unclear patterned 1 (Botanist), unclear not isolated 2; 3D end shape
and inward curve NOT MEASURABLE.
Known limitation: #4444921 passes the isolation check although its trace stops before the end of the drop (the check
only tests the right-most reach); recorded, not hidden.
Tests: test_tip.py P01-P07 (cases.json); full suite 52 of 52. Scenarios (scenarios_tip.py): broken copies rejected by
P02, P03, P04, P05; a planted name rule caught by P06; empty three-quarter data -> no crash, 29 of 29 outlines NOT
MEASURABLE; two builds identical. Temporary files deleted. The run-1 invalid file stays renamed
(tip-29-INVALID-run2.json); the side-view overlays *_tip.jpg are kept only as evidence of the merged-arm problem.

## 16. Owner: "check the input and assumptions with logic and maths before any change" (clock read 10:24:39)
No existing code or result was changed. New check scripts only: scripts/16-temple-tip/projection_math.py,
endcap_check.py, shadow_check.py.
Assumptions of the taper method (taper.py, q3_medial.py read line by line): (1) width = 2 x distance transform at the
skeleton; (2) bend = first turn > 20 degrees after 30 % of the path; (3) windows = 15 % before the bend and the last
10 %; (4) scale cancels (same depth); (5) HIDDEN: image width is proportional to the arm's up-down height in both
windows; (6) not noticed before: the rounded end may bias the last 10 % low.
- Assumption 5 tested with geometry (projection_math.py): for a rectangle cross-section the image width is
  w = h |n_h . u| + d |n_d . u|. A NO-TAPER arm (h 6, d 4, tip angle 29) seen from yaw 20-70 and elevation 0-30 gives
  w_tip / w_pre = 0.85 to 1.20. So the view direction can explain at most about +-20 %, NOT the measured extremes
  (0.35 to 1.52). The claim in section 15 ("the ratio divides two different physical sizes") was WRONG as the
  explanation; corrected here.
- Assumption 6 tested (endcap_check.py): no general end bias (median of last 10 % / previous 10 % = 1.05); the low
  extremes come from a collapse in the last 10 % on 5 specs (Effect 0.49, Morla 0.38, #220421 0.53, #4417721 0.79,
  Jasmine 0.79).
- Contact shadow / shine in the tip window (shadow_check.py): share of tip skeleton points lighter than the arm by
  > 40 grey levels: Morla 0.61, #4417721 0.68, Effect 0.42, #2018921 0.47 (supports) but #220421 0.03 (not shadow:
  its bend was misplaced) and Firefly 0.80 with a HIGH ratio (likely shine). Mixed causes, all in the single-photo
  measurement (mask, windows), not one geometric reason.
Status: tip height stays GUESS (accepted logic) but the reason recorded in section 15 is corrected: the taper ratio is
unreliable because of measurement-window and mask problems (shadow/shine, bend placement), and the view direction adds
up to about +-20 %.
Owner's direction (2026-12-16): build the guess from a LARGE set and find the pattern ("less incorrect", usable in
production), looking in several directions. Plan proposed in the chat, waiting for his go.

## 17. Review 4 (owner's paste, 2026-12-16) checked point by point (written after the clock read 14:18:09)

Each point checked against the files or the source, not accepted on its word. Nothing in the code or results changed;
the corrections below wait for the owner's go.
1. "6.24 mm is the corrected single-arm body median from 7 side photos, not tip evidence": CORRECT. tip-29.json
   tip_height source reads "GUESS (= single-arm height ...)".
2. "4.6 mm is a photo-derived estimate from Zenni true-side photos only, with two unverified assumptions; its range
   is a spread, not an error range; the 0.6 mm leave-one-out is against photo values": CORRECT. All 30 frames are
   Zenni (set ebd45 had 0 true side views; the 29's 7 measured are Zenni). 17-study.md said "photo-derived" and
   "not on truth" but did not say "Zenni only": wording fixed there (5e, 5f).
3. "Mazzucchelli: 4.0 mm for a specific collection in 2024; 4.5-4.6 mm for another in 2025": PARTLY RIGHT. Both PDFs
   downloaded (www.m1849.com, robots.txt 404 = no rules; SHA-256 mido2024 5bfe5a67..., mido2025 875611c2...; read with
   pypdf, scripts/17-study/read_sheet_pdf.py; PDFs then deleted, 31 MB). 4.0 mm is the MOST COMMON temple sheet in BOTH
   years (2024: 15 page lines 4.0, 6 with a 3.0 option, 2 at 4.5; 2025: 11 at 4.0, 5 with a 3.0 option, 2 at 4.6 Italy
   / 4.5 Asia), not one collection. Fronts 5.0 to 8.0 mm. The review's main conclusion stands: these are one acetate
   maker's SHEET thicknesses; a finished temple tip is cut and polished from the sheet, so tip thickness can be less
   (judgement; not measured). Our own record (section 13: "temples about 4.0 mm, some 3.0") MISSED the 4.5 and 4.6 mm
   sheets: corrected here; the maker's temple sheets span 3.0 to 4.6 mm.
4. "The weight test does not establish 3-4 mm; it is a sensitivity filter (2.5 mm also fits 14 of 15 under two metal
   masses)": CORRECT. d_sensitivity: 2.5 -> 9/14/14, 4.0 -> 13/13/12; the 3.0-4.0 interval comes from the rule
   "at least 12 for every metal mass". It also ran on the 15 ACETATE frames only. Label to use: "range compatible with
   the chosen assumptions", never a measured or confidence range.
5. "4 mm is assigned to all 29 records, plastic included": CORRECT and checked: tip-29.json gives 4.0 mm on 17 acetate,
   11 plastic, 1 acetate+metal, all with the acetate-maker source. No source supports it on plastic.
6. "P04 checks consistency with the chosen rule, not physical accuracy": CORRECT (tests/test_tip.py P04 recomputes the
   range from d_sensitivity.json and checks 4.0 lies inside).
7. "#4444921 passes the tip-reached check but its trace stops before the end of the drop, so 27 complete outlines is
   overstated": CORRECT. tip-29.json exports a projected outline on 27 of 29, #4444921 included; section 15 already
   named this limitation, yet the output still exports it. Should be withheld until an endpoint-completeness check.
8. Not in the review, found while checking: tip-29.json's tip_height source still gives the reason "the view shows
   the arm's side face before the bend and its edge at the tip", the explanation section 16 proved wrong (mistake 42).
   The text must say the study's reason: shop-dependent ratio (EyeBuyDirect about 0.95-1.02, Zenni about 0.69-0.71)
   and correlation 0.23 with the side route (17-study.md 5e).
Proposed build_tip v5 (NOT applied; waits for the owner): (a) single-arm body height and tip height as separate
fields; (b) tip height = GUESS; 4.6 mm offered only as a "Zenni true-side photo cohort estimate (n 30, two
assumptions)" where the owner chooses it; (c) side-to-side 4.0 mm only for acetate, as "acetate sheet prior
(Mazzucchelli 2024/2025 sheets 3.0-4.6 mm, mostly 4.0)"; plastic and mixed: NOT MEASURABLE (renderer placeholder only
if labelled); (d) weight interval labelled "compatible with the chosen assumptions"; (e) projected outline withheld on
#4444921 until an endpoint check exists; (f) the corrected taper-rejection reason; P04 and the P tests updated to match.

## 18. Build v5 (owner: "yes build temple tip v5"; written after the clock read 14:27:46)

Code scripts/16-temple-tip/build_tip.py v5; output results/16-temple-tip/tip-29.json (schema tip-v3); the v4 output is
kept as results/16-temple-tip/tip-29-v4-superseded.json. Tests 53 of 53 (P01, P03, P04, P05 changed with history entries
in tests/cases.json; P08 new). Planted errors (scripts/16-temple-tip/scenarios_v5.py): plastic given 4 mm -> P04,
disproved reason back -> P08, outline without a valid check -> P05, candidate used as the value -> P03: all 4 caught,
each by its own test only. Baseline (17-study S0): only tip-29.json and tests/cases.json changed of the 410 files.
What v5 gives per spec:
- material: the seller's text (EyeBuyDirect page text = page attrs on 21 of 21; Zenni design field): 17 acetate,
  11 plastic, 1 "acetate, metal".
- side-to-side thickness: acetate 4.0 mm "ACETATE SHEET PRIOR" (Mazzucchelli 2024/2025 sheets 3.0-4.6 mm, mostly 4.0;
  a sheet, a finished tip may be thinner), interval 3.0-4.0 "compatible with the chosen assumptions"; the other 12:
  NOT MEASURABLE.
- tip height: GUESS = the single-arm BODY height (borrowed, not tip evidence), with the corrected reason for not using
  the three-quarter ratio; candidate "zenni_true_side_photo_cohort_median" 4.6 mm stored, labelled NOT APPLIED with its
  n 30, assumptions and Zenni-only scope.
- projected outline: NOT EXPORTED on all 29 (see below); the 2D traces stay in e2/e2.json for research.
- unchanged: references from the temple, surface-change label, 3D end shape and inward curve NOT MEASURABLE.
Endpoint completeness, tried and failed (no threshold tuned to one frame):
- Rule 1 (fixed before the run): untraced object area near the trace end > 2 x local width^2. Did not separate:
  #4444921 passed (1013 px), #4417721 failed (1038 px), #220421 passed with more (1204 px).
- Looking at all 27 crops: the SAME miss on #2018921, #220421, #4417721, #4444921 (trace stops at the bend corner, the
  drop hanging down untraced). So the review's "at least this record" was right: 4 of 27, not 1.
- Rule 2 (set after looking at all 27): largest untraced piece widest point >= 0.8 x arm width (on the 29: missed drops
  0.97-1.00, others <= 0.62). HOLD-OUT on the 67 study frames, by eye: 3 clear misses (2032417 0.59, 2046021 0.66,
  4413621 0.69: drop untraced, below threshold) and 2 false flags (2041321 shadow sliver 0.81; 24978 white frame 1.39).
  Rule 2 FAILS the hold-out; by rule 25 no third threshold was tried.
- Cause, seen: q3_medial.py takes the tip end as the RIGHTMOST skeleton pixel; in angle photos where the drop hangs
  downward the rightmost point is the bend corner, so the trace ends there. Many Zenni traces also stop a little short
  of the very end (untraced end caps 0.4-0.8 of the arm width in the hold-out crops).
- Decision in v5: no outline exported until a check passes a hold-out; the ratio is recorded per record as a
  diagnostic ("outline_endpoint_check", value "no valid check").
Open, for the owner: fixing the trace itself means changing q3_medial.py's tip-end choice (e.g. the skeleton end farthest
from the root along the skeleton instead of the rightmost pixel). That changes the existing three-quarter measurement
(e2.json, taper.json) and is outside the v5 list: proposed, not done.

## 19. Owner's decision (2026-12-16; snapshot saved 14:36:03): PROVISIONAL, pending items, move forward

Owner (verbatim): "if it fixable then i can go with that if if it is unpredicatable then it is not good idea to go with
that same direction, insitead mark this pending as need to work on it and we can move forward because we are not making
100% acuuray correct working , we are just wanted less incorrect".
Temple tip v5 is accepted as PROVISIONAL (like the hinge and the temple). Snapshot saved (tests/snapshots/accepted.json,
14:36:03; lens, front, hinge, temple sections identical to the 2026-12-15 22:52:18 snapshot); new test S05 protects it;
tests 54 of 54.
PENDING (need work; not dropped):
1. Projected outline: the three-quarter trace stops at the bend corner when the drop hangs downward (4 of 27; more in
   the study frames). Fixable in principle (q3_medial.py: choose the tip end as the skeleton end farthest from the root,
   not the rightmost pixel), then an endpoint check that passes a hold-out. Until then no outline is exported.
2. Tip height: GUESS (borrowed body height); the Zenni photo-cohort 4.6 mm is a stored candidate, not applied.
3. Side-to-side thickness for plastic and mixed frames: no source; NOT MEASURABLE.
4. Temple-height dependency (15-temple.md 14) and the EyeBuyDirect W numeric conflict: still open.
