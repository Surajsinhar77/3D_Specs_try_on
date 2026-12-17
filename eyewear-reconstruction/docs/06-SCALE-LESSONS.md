# 06. Lessons for scale (3 million+ specs): findings and mistakes from lens and front, with evidence

Written 2026-12-15 at the owner's word: "when 3M+ data will come, for each spec individual logic and math
predicting becomes hard to manage, and already working also got broken, so work according to that."
Read this before any new component (Hinge done as provisional 2026-12-15; Temple (arm) next, only on the owner's word; order in section E) and before any new data set. Gold references for formulas: research/14-hinge.md section 12 (hinge) and
`research/12-lens.md` section 9. Root cause of the first failures: `docs/05-ROOT-CAUSE-OF-FAILURE.md`.

## A. The rules for scale

1. No per-spec fixes as the normal way. A fix must be a general rule that runs the same on every spec. A per-spec
   exception is allowed only when a general rule is not possible yet; it must be written in the data record
   (field `lens_override` style), counted, and listed here. At 3 million specs, every hand-made exception is a
   maintenance cost and a place where things break.
2. Every number must be checkable by physics or logic on every spec automatically (inset >= 0, rim > 0, symmetry,
   halves mirror). A check that needs a human eye per spec does not scale; the eye is only for samples.
3. Compare like with like. Before a check, write what each side measures (visible opening vs lens in the
   groove; hinge-to-hinge vs outer width). A wrong comparison fails on 100% of specs and looks like bad data.
4. A systematic result (the same sign on almost every spec) is a method error until proven otherwise, not bad data.
5. After any change, re-run every earlier check on every spec (regression), and keep the previous output file.
6. Rules must not depend on one data source's look (dark frame, white background, grey > 180). Record which data
   a rule was tested on; a new source means re-testing every rule.
7. Seller numbers are inputs with their own definitions and errors (whole mm; sellers measure total width in
   different ways). Store the definition with the number.

## B. Findings and mistakes, with evidence

1. MISTAKE: front v1 scaled each visible opening to the seller lens width A, then compared the visible gap with
   the seller bridge DBL (a boxed size). Result: check 12 failed 0 of 29, always +1.18 to +4.19 mm (median
   +2.34). Evidence: model centre distance - (A + DBL) equals the gap difference on 29/29 within 0.010 mm
   (`scripts/13-front/verify_review.py`). Found by the owner's pasted review; confirmed by Claude's test.
   FIX (general rule): one uniform scale from the lens centre distance A + DBL (a symmetric groove does not
   move the centres). After it: horizontal inset 0.43 to 1.55 mm per side on 29/29, all positive.
   Lesson: rules A3 and A4.
2. FINDING: up-down does not agree with that scale on 6 of 29 (visible opening taller than seller B: inset
   down to -0.51 mm). Not resolved; kept as a warning (check 12b). Lesson: rule A7.
3. MISTAKE: lens rule "nose-side dents are real shape" kept the far temple arm showing on the nose side
   (Romy: front rim 0.11 mm on the 350 deg ray; lens edge moves about 1.4 mm at threshold 140 because the arm
   is grey, about 149). Fixed only for Romy as a written exception (`lens_override`), not as a general rule;
   a general rule (detect a grey arm anywhere in the opening) is still to be made. Lesson: rules A1 and A6.
4. MISTAKE: the first rim rays stopped at bright gaps (lens-edge highlight, shine) and ran through the bridge
   into the other lens (false 0.03 mm and 40 to 54 mm rims). Fixed by two general rules (bright gaps up to
   1 mm ignored; nose-side rays stop at the bridge centre). Found only by looking at outputs and ranges.
   Lesson: rule A2 (automatic range checks catch these on every spec).
5. MISTAKE (front plan, before the owner's review): "side rim thickness = (W - 2A - DBL) / 2" ignored the
   endpiece; "two numbers for top and bottom rim" ignored rims that change all around; no hinge anchors.
   Sources: endpiece definition lens.com and USPTO 6598969; total width definitions Zenni (hinge to hinge),
   Warby Parker (endpiece to endpiece). Lesson: rule A7.
6. FINDING: seller W is not the outer front width for most specs: our front width minus W = -4.0 to +13.52 mm,
   median +9.96 (n = 25, front v2). Lesson: rule A7.
7. FINDING: cut photos. All 8 Zenni front photos touch the top edge, 4 also the sides; found by the data check
   BEFORE the build, which saved broken outlines. Lesson: data check first, automatic, on every spec.
8. MISTAKE (lens step): glass rule v1 by brightness called all 29 "tinted"; by eye all clear. Rule v2 by
   colour (Lab a*b*) gave 0.0 to 1.6 (limit 5). Untested on any tinted lens. Lesson: rule A6.
9. MISTAKE (hinge, 2026-12-15): 2 Zenni pivots called "impossible" from an x-only test against the lens BOX; a 2D
   test against the real lens outline shows all 58 pivots outside the lens by >= 1.59 mm (research/14-hinge.md 10).
   Lesson: a strong word needs a test that can decide it, in the real geometry, not a simplified box.
10. FINDING (hinge): a per-seller definition decides what a seller number means (Zenni W = hinge screw to hinge
   screw; EyeBuyDirect W fits no single definition). A value borrowed across sellers (Zenni inset -> EyeBuyDirect)
   is a GUESS, and a small sample's range is not an error bound. Lesson: rule A7; label exactly.
   Update 2026-12-15: EyeBuyDirect's FAQ also says screw to screw (research/14-hinge.md 13), yet some listings do
   not fit it (Suze W wider than its front). Lesson: a seller's STATED definition and its NUMERIC consistency are
   checked separately, per spec, automatically.
11. FINDING (hinge): when no method measures a value (pivot y: 3 methods failed), write it as a GUESS with the
   failed methods recorded; do not keep tuning one method (rule 25). Part ORDER comes from physical dependency
   (the temple turns around the hinge pin), never from how much data a part has (mistake 39).
12. MISTAKE (small details, found by the owner on 2026-12-17 when he compared the Bristol 3D model with the shop
   photos): part 9 cut a strip of the top 22 % of each side photo to look at the far arm's print, then recorded
   "decoration: none" for the whole side view. On Bristol the two silver dots sit lower, on the NEAR arm's outer side
   (about row 470; the strip ended at row 446), so a saved record said "none" for something it never looked at.
   Lesson for 3M+: a crop made for ONE purpose must not be used to say "none seen" about anything outside it; every
   by-eye or automatic "none" carries the area actually inspected (crop rows / columns), and a test checks that the
   inspected area covers the whole object the claim is about. Second lesson: drawing the record in 3D and putting it
   next to the shop photo found a gap that 87 tests did not: a visual comparison with the source photo is part of the
   check for every part that has a look.
13. MISTAKE (data labels, found 2026-12-17 while drawing the Bristol print): the EyeBuyDirect photo named "inside (from
   behind, slightly above)" at collection is a front-top view with the arms folded (the arm print is cut by the
   front's rim; only this reading agrees with the non-mirrored side photo). Claims built on the label (part 6: back
   of the bridge seen on 21 frames; part 9: marks "seen from behind" on 6 frames; part 9: left / right temple = image
   sides) are unsupported until corrected (owner's word). Lesson for 3M+: a view label from collection is DATA that
   can be wrong; check it on the picture (occlusion: what hides what; mirroring: does text read normally) before a
   claim uses it, and store sides as the wearer's sides with how they were derived.

## C. Per-spec exceptions in the data (count must stay small)

1. Surrey left lens: mirrored from the right lens (arm crossed the whole opening). Lens step 6.4.
2. Romy right lens: lower nose-side quarter repaired from the mirrored left lens (`lens_override`). 2026-12-15.
Total: 2 of 29 specs (7%). At 3 million specs this rate would be 200,000 hand fixes: not acceptable. Both must
become general rules. Also hand lists found by the 2026-12-15 audit (research/15-temple.md 12): hinge MOUNT_SEEN and
LONG_HOUSING_SEEN (by-eye; on new data they read "not determined") and seller branches shop.startswith("Zenni")
(should become a seller table). The temple step has none (test T08) and abstains instead of borrowing when a
frame category has fewer than 3 measured specs. The hinge step added none (2 hinge exceptions were added then removed the same day when the
2D test replaced the box test, research/14-hinge.md 10).

## D. Test suite (owner's idea, 2026-12-15: like LeetCode test cases)

`tests/run_all.py`: every build, change, assumption or new data set must pass ALL tests of ALL parts before it is
accepted. 22 tests at the start (lens 8, front 9, cross 3, snapshot 2). Proof it works: the current results pass
22/22; the old wrong front v1 is rejected (16/22: fails the inset, centre-distance, override and snapshot tests).
Every new failure becomes a new test (date, why, evidence). See `tests/README.md`.
Hinge (2026-12-15): H01 to H10 and snapshot S03 added; a deliberately broken hinge copy is rejected (30 of 34).

## E. Component order (restored 2026-12-15, clock read 14:53:33, owner's "yes")

The order, one part at a time (the old order of 2026-12-14, exact wording; only "Front: next" is now "Front: done"):

1. **Lens:** done.
2. **Front:** done. It covers the rims, the bridge shape and the outer outline, and it is built on the lens.
3. **Hinge:** it sits at the outer edge of the front. Includes hinge type (plain or spring) and mounting style
   (owner's decision 2026-12-15; output spec in research/14-hinge.md section 5).
4. **Temple (arm):** it starts at the hinge; its length comes from the seller.
5. **Temple tip:** the part behind the ear, at the end of the temple.
6. **Nose pads:** under the bridge, on the inner side of the lens.
7. **Depth and curve:** front-to-back thickness, front curve and tilt. These are mostly guesses, because there's no top view.
8. **Look:** material, colour, shiny or matte.
9. **Small details:** logos, screws. (Hinge type moved to part 3, Hinge: owner's decision 2026-12-15, clock read
   16:13:11.)
10. **Final check:** put all parts together into one spec and check the weight against the seller's weight.

Each part uses what the parts before it give. We do one part, finish it, and then I wait for your word before the next.

Why hinge comes before the temple (research, 2026-12-15):
- A hinge has two halves: one sits in the back of the endpiece (often riveted), the other on the temple; a pin or
  screw joins them and the temple turns around it. Sources: AAO "learn nine essential parts of eyeglasses"
  (aao.org); lens.com "what is a frame endpiece"; eyeglasses.com "eyeglass frame parts"; EyeBuyDirect blog
  "different parts of eyeglasses" (spring hinges sit on the temple shaft).
- Patents: the hinge plate is set into the rear face of the front; a stop on the endpiece limits the temple's
  opening angle (about a right angle). US 4050785, US 5980039.
- Physics: the temple's start point and opening angle come from the hinge pin. So the temple cannot be placed
  before the hinge.
- The front did NOT build the hinge. Its two points at the outer edge are only the outermost points of the front
  outline in the front photo (renamed from "hinge_anchor_mm" to "front_outer_edge_point_mm" on 2026-12-15, values
  unchanged, 24 of 24 tests pass). They are an input to the hinge part, nothing more.
- Data available for the hinge (checked in the 29 sizes.json): no hinge size on any spec; seller tag "spring" on 8
  EyeBuyDirect specs; side and three-quarter photos on 29 of 29. Little data makes the hinge step small and
  mostly labelled guesses; it does NOT change the order (data = difficulty, not dependency).

History of this section: between about 14:00 and 14:50 on 2026-12-15 Claude changed this order five times without
research (temple first, hinge in the front, hinge after the temple). All wrong; recorded as mistake 39 in
memory/mistakes-made-in-the-first-discussion.md. This section is the restored, researched order.
