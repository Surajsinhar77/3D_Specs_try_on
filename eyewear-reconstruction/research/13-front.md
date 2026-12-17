Status: FRONT COMPLETE (2026-12-15, clock read 12:39:43). Final output results/13-front/front-29.json (front v2). Next component: Hinge (part 3), only on the owner's word (order: docs/06 section E). Renamed 2026-12-15: "hinge anchor" -> "front outer edge point" (section 12); older lines below keep the old name as a record.

# 13. Front: input, output, review

Follow `research/12-lens.md` section 9 (gold reference) and `docs/05-ROOT-CAUSE-OF-FAILURE.md`.

## 1. Review of Claude's first front output list (owner pasted 4 points, 2026-12-14)

Checked by web search and by the 29 front-photo overlays Claude already looked at (12-lens 6.2).

1. "Temple arms stick out of the outer outline": NOT SEEN in our 29 front photos (arms point back and
   show only through the lens openings; Claude looked at all 29 overlays). Valid as a general risk
   (photos with folded arms). Rule kept: exclude arms from the outer outline if present.
2. "Total width includes the endpieces, not only rim": CORRECT. Endpiece = frame-front part between lens
   and hinge (lens.com; USPTO 6598969). The gap W - (2A + DBL) is rim + endpiece, not rim. Claude's
   "side rim thickness" name was wrong.
   NEW finding: sellers define total width differently. Zenni: hinge screw to hinge screw; Warby Parker:
   endpiece to endpiece (outer edge); AllAboutVision: including hinges. This likely explains the 3 Zenni
   conflicts (W about 2A + DBL): hinge-to-hinge is narrower than the outer front (JUDGEMENT, to test).
3. "Rim thickness varies around the lens": CORRECT. Output rim thickness all around (outer outline vs
   lens outline, at many angles), not one top and one bottom number.
4. "Missing hinge anchor points and keyhole / nose-pad detail": CORRECT for hinge anchors (the temple step
   needs them; front must output them). Keyhole bridge: kept in the bridge outline. Metal nose-pad arms:
   out of first scope (all 29 are plastic full-rim); written as later.

Sources: warbyparker.com/learn/eyeglasses-measurements; zennioptical.com/blog/measure-eyeglass-frame/;
allaboutvision.com/eyewear/eyeglasses/fit/measuring-glasses/; eyeglasses.com/eyeglass-frame-size;
lens.com/what-is/a-frame-endpiece/; USPTO patent 6598969.

## 2. Front input (rewritten 2026-12-14 after the review in section 1)

A. Minimum input (all 3 needed)
1. Lens result: `results/12-lens/lens-29.json`. Gives both lens outlines (to mm via lens width and
   height), lens width A, lens height B, bridge DBL. Used for: the inner edge of the front.
2. Total front width W: seller (sizes.json). Gives rim + endpiece width per side = (W - 2A - DBL) / 2
   (NOT rim thickness: it includes the endpiece). Used for: the outer width of the front.
3. Front photo: the one used for the lens. Gives shape only, no mm:
   - the outer outline of the front (temple arms excluded if they show at the sides or below);
   - rim thickness all around, as the gap between the outer outline and the lens outline (ratio);
   - bridge shape (keyhole kept) and its height compared with the lens;
   - where the hinges / endpieces sit on the outer outline.

B. Needed to read W correctly (new)
4. How each seller measures total width. Web sources: Zenni hinge screw to hinge screw; Warby Parker
   endpiece to endpiece (outer edge); AllAboutVision including hinges. EyeBuyDirect: own definition not
   found by Claude (search 2026-12-14). Until known: W is labelled "seller W, definition unknown" and
   checked against the photo's outer outline ratio.

C. Optional input (used if present)
1. Side or three-quarter photo: rough hint of front depth (labelled guess).
2. Material from the seller: kept for the look step.

D. What we have
- All 29 specs have inputs 1 to 3. Input 4: Zenni known (web), EyeBuyDirect unknown.

E. Known problems in the input (the data check before any run recounts them)
1. Seller W conflict on 6 specs (Firefly, Francisco, Surrey, Zenni #2025621, #2018921, #2030321): rim +
   endpiece comes out -0.5 to 1.5 mm per side. For the 3 Zenni, likely hinge-to-hinge W (to test).
2. 4 Zenni front photos cut at the photo edge: outer outline incomplete on that side.
3. No top view: depth and curve stay guesses.

## 3. Front output (rewritten 2026-12-14 after the review in section 1)

Every value: {value, unit, source}. Sources: SELLER / PHOTO SHAPE / PHOTO RATIO x SELLER / GUESS / ESTIMATE.

A. Sizes
1. Total front width W. Source: SELLER, with its definition (hinge-to-hinge / outer edge / unknown).
2. Rim + endpiece width, left and right = (W - 2A - DBL) / 2. Source: SELLER.
3. Total front height. Source: PHOTO RATIO (outer outline height / lens outline height) x SELLER B.

B. Shape (no units, 0 to 1, like the lens)
4. Outer outline of the front, temple arms excluded. Source: PHOTO SHAPE, scaled to W x front height.
5. Rim thickness all around each lens: gap between outer outline and lens outline at fixed angles
   (e.g. every 10 degrees, 36 values per lens). Source: PHOTO RATIO x SELLER (via the lens size).
6. Bridge outline (keyhole kept) and bridge height as a share of lens height. Source: PHOTO SHAPE / RATIO.

C. Anchor points (for the next parts)
7. Hinge anchor left and right: where each temple attaches on the outer outline (u, v; and in mm via
   front width and height). Source: PHOTO SHAPE x SELLER.
8. Nose-rest point: lowest point of the bridge, middle (u, v; mm). Source: PHOTO SHAPE x SELLER.

D. Guesses (labelled)
9. Depth (front-to-back): GUESS (e.g. 5 mm); no top view.
10. Front curve and tilt: GUESS (flat, no tilt).

E. Checks and flags
11. Seller W conflict: yes/no; the check uses the photo ratio (outer width / lens centre distance) x
    seller (A + DBL), compared with seller W. If W reads as hinge-to-hinge, labelled so, not "wrong".
12. Cut photo: yes/no; if yes, the cut side of the outer outline is the other side mirrored (ESTIMATE).
13. Arms in the outer outline: yes/no (removed if yes).

F. How we judge it
1. Main test: the outer outline drawn back on the front photo sits on the real outer edge (looked at
   for all 29).
2. Width check: photo-ratio front width vs seller W (agrees, or explained by the seller's definition).
3. Rim check: the all-around rim values look right on the overlay (thick corners stay thick).
4. Target: less error than before, step by step.

## 4. Physics and logic review of the output (2026-12-14, owner's point: anchor to the lens)

4.1 Anchor rule (replaces section 3 items 3 and 4 "scaled to W x front height").
The outer outline is NOT stretched on its own. Outer outline and lens openings come from the SAME photo, so
their positions relative to each other are kept exactly. The lens openings of lens-29.json are the anchor:
- horizontal: lens box width in the photo = seller A;
- vertical: lens box height in the photo = seller B;
- the outer outline, bridge, hinge points and rims are placed in that same frame, so the lenses can never
  shift inside the rim.
Consequence (calculated, not assumed): front width and front height become RESULTS (checks), not inputs.
W from the seller is then only compared, never used to scale.

4.2 Known effect of this choice: x and y use different seller numbers (A and B). In the lens step the photo
ratio x A missed B by about 1 mm on half the specs, i.e. up to about 2.5% (1 mm / 40 mm). So the front can
be squeezed or stretched vertically by up to about 2.5% against a true uniform scale. Reported per spec as
"x/y scale mismatch %" = (B / A) / (lens box height / lens box width) - 1.

4.3 Every number used, and where it comes from:
1. A, B, DBL, W: seller (whole mm, up to 0.5 mm off each).
2. Lens outlines: lens-29.json (visible opening; seller A, B are likely the lens in the groove, so the
   visible box set equal to A x B makes the front about 1 mm / 50 mm = 2% too big: LIMIT, written).
3. Rim sampling every 10 degrees: a choice (36 values); not a physical value.
4. Depth 5 mm, flat front, no tilt: GUESS (no top view).
5. Rim minimum for the physics check: value to be taken from a source (not yet found); until then only
   "rim > 0" is checked.

4.4 Physics / logic checks (each spec, each must pass or be flagged):
1. Every rim value > 0: the lens lies fully inside the outer outline.
2. The two lenses do not touch; bridge gap in the photo, in lens-box units, x A equals seller DBL within
   1 mm (checks seller A and DBL against each other).
3. Front width (result) >= 2A + DBL + 2 x (smallest side rim seen); and compared with seller W: if the
   result is bigger than W by about the endpieces, W is read as hinge-to-hinge (labelled), not wrong.
4. Front height (result) > B.
5. Left and right halves of the front mirror each other within a set limit (front is symmetric).
6. Hinge anchors: one each side, at the outer edge, at the same height (within a set limit).
7. Bridge centre lies halfway between the two lens centres.
8. The x/y scale mismatch (4.2) is within about 3%; above it, flagged.
Limits for 5, 6 and 8: fixed before the run, written here before any build.

## 5. Front input, version 2 (2026-12-14; replaces section 2, follows the anchor rule of section 4)

A. Minimum input (both needed)
1. Lens result: `results/12-lens/lens-29.json`. Gives the anchor: lens width A (across), lens height B
   (up-down), bridge DBL, both lens outlines.
2. Front photo: the same photo the lens outlines came from (so lens and front share one frame). Gives
   shape only, no mm: outer outline (temple arms excluded), rims all around, bridge outline and height,
   hinge / endpiece positions.

B. Check input (compared, never used for sizing)
3. Seller total width W (sizes.json), with how the seller measures it: Zenni hinge screw to hinge screw
   (web); EyeBuyDirect unknown (not found). Used only for check 4.4-3.

C. Optional input
4. Side or three-quarter photo: rough depth hint (GUESS label).
5. Seller material: kept for the look step.

D. What we have: all 29 specs have inputs 1, 2 and 3.

E. Known problems (recounted by the data check before any run)
1. W conflict on 6 specs: now only a check result, it no longer breaks the front.
2. 4 Zenni front photos cut at the edge: outer outline missing on the cut side (ESTIMATE by mirror).
3. Lens outline = visible opening, seller A, B = probably lens in the groove: front about 2% too big
   (section 4.3-2).
4. No top view: depth and curve stay guesses.

## 6. Front output, version 2 (2026-12-14; replaces section 3, follows the anchor rule of section 4)

Every value: {value, unit, source}. Sources: LENS ANCHOR (photo position x seller A across, seller B
up-down) / SELLER / PHOTO SHAPE / GUESS / ESTIMATE. One frame for everything: origin at the nose-rest
point, x across, y up, mm.

A. Sizes (all RESULTS from the lens anchor, none from W)
1. Front width (outer, endpiece to endpiece). Source: LENS ANCHOR.
2. Front height. Source: LENS ANCHOR.
3. Rim + endpiece width, left and right (outer edge to lens edge, at lens mid-height). Source: LENS ANCHOR.

B. Shape
4. Outer outline of the front, temple arms excluded, as points in mm in the common frame. Source: PHOTO
   SHAPE placed by LENS ANCHOR (never stretched on its own).
5. Rim thickness all around each lens, every 10 degrees (36 values per lens), mm. Source: LENS ANCHOR.
6. Bridge outline (keyhole kept), points in mm; bridge height = lowest bridge point above the lens box
   bottom, mm. Source: LENS ANCHOR.
7. Lens positions in the same frame: lens centres and boxes (copied from lens-29, placed). Source: SELLER.

C. Anchor points (for the next parts)
8. Hinge anchor left and right (x, y in mm). Source: LENS ANCHOR.
9. Nose-rest point (origin; lowest middle point of the bridge). Source: LENS ANCHOR.

D. Guesses (labelled)
10. Depth 5 mm; front flat, no tilt. Source: GUESS (no top view).

E. Checks (each passes or is flagged; limits fixed before the run)
11. Rim > 0 all around both lenses.
12. Bridge gap from the photo x anchor vs seller DBL: within 1 mm.
13. Front width >= 2A + DBL + 2 x thinnest side rim.
14. Front width vs seller W, with the seller's definition: difference in mm; if about the endpieces, W
    labelled "hinge-to-hinge", not wrong.
15. Front height > B.
16. Left / right halves mirror each other (limit fixed before run).
17. Hinge anchors at the outer edge, same height left and right (limit fixed before run).
18. Bridge centre halfway between lens centres.
19. x/y scale mismatch % (section 4.2); flagged above about 3%.
20. Flags: cut photo (mirror ESTIMATE used), arms in outer outline (removed).

F. Known limits written in every record
- About 2% too big if seller A, B are the lens in the groove (section 4.3-2).
- Up to about 2.5% vertical squeeze or stretch (section 4.2).
- Seller numbers whole mm; depth and curve are guesses.

G. How we judge it
1. Outer outline drawn back on the front photo sits on the real outer edge (looked at for all 29).
2. Checks 11 to 19: count passes, report each fail with its number.
3. Target: less error than before, step by step.

## 7. Data check result (2026-12-14, finished 17:37:36; nothing built)

Code `scripts/13-front/data_check.py`; result `results/13-front/data_check.json`. MEASURED:
1. Lens record and front photo (same as lens): 29 of 29. Missing photos: 0.
2. Spec touches the photo edge: 8 of 29, all Zenni (all 21 EyeBuyDirect are clear of every edge).
   - Top edge: all 8 Zenni. So the top of the outer outline may be cut on every Zenni: front height and
     top rim cannot be trusted there (a mirror cannot fix the top).
   - Left and right edges: 4 Zenni (#2025621, #2018921, #220421, #125221); #2025621, #2018921, #125221
     also the bottom. These have no complete side.
3. Seller W gap (W - 2A - DBL) under 4 mm: 6 of 29 (same 6 as the lens step).
4. x/y scale mismatch over 3%: 11 of 29 (range -4.68% to +7.31%). EyeBuyDirect mostly negative (same
   pattern as lens 6.2); worst Zenni #2018921 +7.31%. The 3% limit was a guess written before data.
5. Other views: side and three-quarter present on 29 of 29.
6. Material: EyeBuyDirect listed (Acetate, Plastic; Jasmine "Acetate, Metal"); Zenni not listed.
7. Photo size: EyeBuyDirect 2400x1200 except Mandi 1200x600; Zenni 1200 wide, 319 to 439 high.
Recommendation (Claude, waiting for the owner): build the full front on the 21 EyeBuyDirect specs; on the 8
Zenni mark front height and top rim "not measurable (photo cut at top)", and on the 4 side-cut Zenni also
front width and side rims. Keep the x/y mismatch as a reported flag, not a blocker.

## 8. Build rules, fixed before the build (owner's "go", 2026-12-15)

Scope: full front on the 21 EyeBuyDirect specs; visible parts on the 8 Zenni, cut parts "not measurable (photo cut)".
Limits: check 16 left/right halves differ <= 5% (100 x (1 - overlap/union)); check 17 hinge heights within 2 mm;
check 18 bridge centre within 1 mm of halfway between lens centres; check 12 photo bridge gap within 1 mm of seller
DBL; check 19 x/y mismatch over 3% = WARNING only (owner), not a fail.
Method: frame = pixels grey <= 180; outer outline = outside edge of the largest frame region with its holes filled
(arms seen through the lenses are inside it, so they do not change the outer outline); lens openings = the same
arm-removed openings as lens-29 (Surrey left = its right lens mirrored about the bridge centre, ESTIMATE); anchor
x = A / mean lens box width, y = B / mean lens box height; origin = lowest point of the bridge at the bridge
centre; rims: rays from each lens centre every 10 degrees, rim = lens edge to the end of frame pixels; a ray or
size that reaches the photo border = "not measurable (photo cut)"; hinge anchor = mean point of the outer outline
within 1 mm of its outermost x on each side (PHOTO SHAPE estimate).

## 9. Build result (2026-12-15, finished 11:40:09)

Code `scripts/13-front/build_front.py`; result `results/13-front/front-29.json` (schema front-v1, 29 records)
and 29 overlays `results/13-front/*_front.jpg` (blue outer, green lenses, orange bridge, red nose-rest point,
pink hinge points). Claude looked at Aura, Tower, Romy and Zenni #2010621 overlays (SEEN): the outer outline,
lenses and bridge sit on the real edges.
Rule changes made after looking (labelled in the code): v2 bright gaps up to 1 mm do not end a rim (lens-edge
highlight, shine, mirrored-lens offset gave false 0.03 to 0.3 mm rims); v3 nose-side rays stop at the bridge
centre (rays ran inside the other lens's rim: false 40 to 54 mm rims).

MEASURED:
1. Measurable: front width 25 of 29 (4 side-cut Zenni not), front height 21 of 29 (all 8 Zenni not), both
   hinge points 25 of 29. Rim rays measured: 72 of 72 on every EyeBuyDirect spec; 44 to 60 on Zenni.
2. Check 11 rim > 0: 29/29. Rims 1.6 to 15 mm (largest = half bridge), except Romy one ray 0.11 (see 4).
3. Check 12 photo bridge gap vs seller DBL within 1 mm: 0/29 FAIL. Always bigger: +1.18 to +4.19, median
   +2.34 mm. Systematic, not random. Calculated candidate: visible openings are smaller than the lens in the
   groove; with groove g per side, photo gap = (DBL + 2g) x A / (A - 2g); g = 0.8 mm gives about +2.2. But
   the lens height test (12-lens 6.3) preferred g = 0.25. Not resolved.
4. Check 13 width logic: 25/25. Check 15 height > B: 21/21. Check 16 halves mirror (<= 5%): 21/21 (0.16 to
   4.83%). Check 17 hinge heights within 2 mm: 25/25. Check 18 bridge centre within 1 mm: 29/29.
5. Check 14 front width minus seller W: +1.57 to +19.87 mm, median +14.45 (n = 25). The seller W is NOT the
   endpiece-to-endpiece width for most specs (also EyeBuyDirect). Part of the gap is our anchor (about 2%,
   about 3 mm), the rest is the endpieces; how the sellers measure W stays unknown for EyeBuyDirect.
6. Check 19 x/y mismatch over 3%: 11 of 29 (WARNING only).

New learnings (for 12-lens section 9 style reuse):
1. The far temple arm can also show on the NOSE side of the lens (Romy, also seen on Aura, Effect). The lens
   rule "nose-side dents are real shape" left it in. Affects the locked lens outlines slightly; NOT changed
   (lens-29 locked; owner's word needed).
2. The table shadow under the frame joins the outer outline at the bottom in a few spots (tiny strokes),
   adding a fraction of a mm to front height.
3. Glossy highlights on the rim are brighter than 180; any rule along the rim must tolerate short bright gaps.
4. The frame is one connected piece: any "rim" measurement needs a stop line at the bridge centre.

## 10. Owner's pasted review checked, front version 2 (2026-12-15, finished 12:31:44)

Claude's own tests (`scripts/13-front/verify_review.py`, read-only):
1. CONFIRMED: model lens-centre distance - (A + DBL) equals the check-12 gap difference on 29/29 (max 0.010 mm).
   Check 12 compared the visible gap with the boxed DBL: wrong comparison, built into v1.
2. CONFIRMED: with one scale from the centre distance A + DBL, the horizontal inset per side (A - visible
   width) / 2 is 0.43 to 1.55 mm, median 0.84, positive on 29/29 (physically right for a groove).
   NOT in the review: up-down inset (B - visible height) / 2 median 0.41, range -0.51 to 1.76, negative on 6.
3. CONFIRMED: only Romy needs a lens repair. Smallest nose-side rim: Aura 2.12, Effect 2.61, Romy 0.11 mm.
   Romy lens edge on the 350 deg ray moves about 1.4 mm at threshold 140 (grey arm about 149).
Romy candidate: `scripts/12-lens/romy_candidate.py`, `results/12-lens/romy_candidate.json`; adds 0.9% of the
lens in the lower nose-side quarter only (mirror of the left lens); SEEN: reaches the real rim edge, small step
where the repair zone starts. The locked lens-29.json is NOT changed (owner's word needed).

Front v2 (`build_front.py`; v1 kept as `results/13-front/front-29-v1.json`): one uniform scale = (A + DBL) /
photo lens-centre distance; check 12 = horizontal groove inset 0 to 2 mm; 12b = up-down inset (warning if
negative); nose-side rays stopped at the bridge centre labelled "rim + half bridge". MEASURED:
- 11 rim > 0: 29/29; 12 inset 0 to 2 mm: 29/29; 13: 25/25; 15: 21/21; 16: 21/21; 17: 25/25; 18: 29/29.
- 12b negative (warning): 6 of 29. 19 x/y mismatch warning: 11 of 29.
- 14 front width minus seller W: -4.0 to +13.52, median +9.96 (v1: median +14.45). Not pass/fail: seller
  definitions differ (Zenni hinge-to-hinge; EyeBuyDirect unknown).
- Front height 37.3 to 58.7 mm (21 specs). Pure rim rays: 1,852, 0.1 to 13.81 mm (0.1 = Romy, locked lens).

## 11. Final rebuild and completion (2026-12-15, finished 12:38:59)

Front v2 rebuilt with the repaired Romy lens (lens-29 `lens_override`). MEASURED, 29 specs:
- 11 rim > 0: 29/29; pure rim rays 1,852, 1.58 to 13.81 mm (Romy smallest now 3.53 mm, was 0.11).
- 12 horizontal groove inset 0 to 2 mm: 29/29. 13: 25/25. 15: 21/21. 16: 21/21. 17: 25/25. 18: 29/29.
- Warnings: 12b up-down inset negative 6 of 29; 19 x/y mismatch over 3% 11 of 29.
- 14 front width minus seller W: -4.0 to +13.52, median +9.96 (n = 25), not pass/fail.
- Not measurable (photo cut): front width 4 Zenni, front height 8 Zenni, hinge points 4 Zenni.
Outputs: `results/13-front/front-29.json` (final), `front-29-v1.json` (kept), 29 overlays.
Open (written, not dropped): general rule for a grey arm anywhere in the opening; up-down disagreement on 6;
seller W definitions; depth and curve guessed; Surrey and Romy are per-spec exceptions (docs/06 section C).

## 12. Rename: "hinge anchor" -> "front outer edge point" (2026-12-15, clock read 14:53:33, owner's "yes")

What the value really is: the mean of the outer outline points within 1 mm of the outermost x on each side, in the
FRONT photo (build_front.py, function outer_edge). It is NOT the hinge: the hinge sits behind the endpiece, on the
back face of the front (sources in docs/06 section E), and its depth, size, pin and type were never measured.
Hinge is its own part, next in the order (part 3).
Changed: front-29.json field hinge_anchor_mm -> front_outer_edge_point_mm; check 17_hinge_same_height ->
17_outer_edge_same_height (same formula, same 2 mm limit); source label now says "not the hinge". Tests F05 and F07
renamed with history entries in tests/cases.json.
Proof nothing else changed: front rebuilt; compared with the file before the rename after mapping the old names to
the new ones: 29 records, 0 differences; old names left in the new file: none. tests/run_all.py: 24 of 24 passed.
Found while renaming: test F05 read checks with .get(), so a renamed or missing check was silently skipped; now a
missing check fails.
Older lines in this file keep the old name "hinge anchor" as a dated record.
