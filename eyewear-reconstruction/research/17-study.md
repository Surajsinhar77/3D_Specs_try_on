# 17. Study on a large frame set (about 200 frames): design, before any download

Written 2026-12-16 from 10:32:22 (clock read in the step before writing). Owner's words (verbatim):
"yes collect 200 frames and run the study but not fix should be clear what we already have and what
new is going to come , work like design pattern and system design, it should scalable and most
important existing should not break , work in deeepth doing anything before check each meaning and
why with evdance".

Status: DESIGN. Only S1 candidate listing has run (read-only on pages already saved).

## 1. What we already have (EXISTING: nothing here is changed by this study)

- Data: data/shop-frames/ (19 frames) and data/shop-frames-fresh/ (10 frames) = the 29.
- Code: scripts/06b-shop/ (collector), scripts/12-lens ... scripts/16-temple-tip/.
- Results: results/12-lens ... results/16-temple-tip/ (lens, front, hinge, temple, tip records).
- Tests: tests/run_all.py, 52 of 52 pass; snapshot tests/snapshots/accepted.json.
- Accepted parts: lens, front (done); hinge, temple (PROVISIONAL); tip v4 (waiting for acceptance).

Why existing results cannot break (evidence, checked 2026-12-16 before design):
- 27 existing scripts find frames with the pattern data/shop-frames* (grep). New data therefore goes
  in data/study-200/, a name that pattern does NOT match. No existing script will see it.
- New code goes only in scripts/17-study/; new output only in results/17-study/.
- New code may IMPORT existing modules only where importing has no side effect (main() guarded,
  checked by reading each one first). scripts/15-temple/bend_iso.py and build_* scripts run work at
  import or write files: they are NOT imported; the needed functions are copied into adapters and
  proved equal on the 29 (equivalence test, section 5 S4).
- Gate at the end: tests 52 of 52 again, and SHA-256 of every file in results/12..16 equal to the
  hashes taken before the study (S0).

## 2. What is new (NEW)

- data/study-200/<shop>/<frame-id>/: photos + sizes.json (same format as existing sizes.json).
- scripts/17-study/: one script per stage (S0 to S6), each idempotent (skips work already done),
  resumable, and writing a log line per item.
- results/17-study/: one JSON per stage, plus this file's results sections.
- Shop data stays INTERNAL R&D ONLY (same terms as 06b): never in a report, never shipped.

## 3. Why the study, and what it can and cannot prove (read first)

Purpose (owner, 2026-12-15): tip height and similar values are GUESSES; use a large set to find a
pattern or formula that is LESS wrong, checked from several directions, usable in live production.

Hard limit, stated plainly: no shop gives tip height or tip thickness. On 200 frames there is still
no ground truth for the tip. So the study cannot measure "tip error" directly. What it can do:
1. Check each photo method on quantities the shop DOES give (lens height B, total width W, temple
   length L, weight). A method that cannot recover known sizes within a stated error is not trusted
   for the unknown tip. This is the proxy validation.
2. Measure the tip/pre-bend outline ratio and arm heights on many frames, and see whether they
   cluster (by shop, shape, material, size). A stable cluster = a pattern; a wide spread = no pattern.
3. Check the weight physics with many more frames (21 had too few to separate front and temples).
4. Compare independent routes for the same value (3/4 view, true side view, physics); agreement is
   evidence, disagreement is reported, never averaged away.
Every result is labelled: MEASURED (vs shop truth), PATTERN (statistics, no truth), GUESS.

## 4. Selection rule (fixed BEFORE downloading)

Same as research/06b-shop-frames.md R2 (rules 1 to 7), applied mechanically, with two changes,
written here as dated amendments (2026-12-16):
- A1. Colour: any opaque solid colour, black NOT preferred (R3 preferred black by judgement). Why:
  a pattern found only on black frames may not hold for other colours; and a mechanical rule removes
  picking by eye. Segmentation on light colours is a known risk, recorded per frame, not hidden.
- A2. Quota: about 100 per shop, in listing order, no shape quota beyond what the listings give.
  Shape counts are reported, not forced. Brand frames are NOT skipped (R3 skipped them by judgement).
- Existing 29 excluded (by product id and model id). One colour per model.
- R2.3 (opaque) and R2.7 (frame-alone photos) are judged after download by looking at a contact sheet
  per frame; a frame that fails is dropped with its reason written (as 06b K-list). No other drop.

S1 result on the pages already saved (2026-12-16 ~10:35, scripts/17-study/s1_candidates_ebd.py,
results/17-study/s1-ebd-candidates.json): 30 EyeBuyDirect candidates only (square 11, rectangle 12,
round 7). Dropped: colour name not solid 174, material 152, full-rim 23, already in the 29 25,
model repeat 44. Reason: only page 1 of each listing was saved. The acetate listing shows pages up to
"acetate-page-19" (link in the saved page). EyeBuyDirect robots.txt (saved copy) does not disallow
/eyeglasses/*-page-N. So S1 renders more listing pages with the existing fetcher.

S1 update (2026-12-16, between the clock reads 10:32:22 and 11:10:16):
- The "-page-N" listing links render page 1 again in headless Chrome (pages 2, 9, 15 gave the same 109
  records); 15 pages rendered before this was seen, window stopped, copies deleted (27 MB).
- New source: category pages named in the shop's own sitemap (sitemap/catalog.xml, 102 categories;
  robots.txt names the sitemap; /eyeglasses/* is not disallowed in the saved robots copy; the fetcher
  cannot read robots.txt live: HTTP 403 to plain requests, as in 06b K2). Order fixed in
  work/17-study/s1-ebd-category-pages.txt.
- First 26 categories: 754 unique products, 75 candidates (rectangle 27, square 15, round 13, oval 6,
  geometric 5, aviator 2, shape not listed 7; black 24, other 51). Dropped: material 330, colour name
  205, not full-rim 62, model repeat 42, already in the 29 40.
- 16 more categories (42 in all, finished before the clock read 11:55:39): 848 unique products (+94), 85 candidates (+10): rectangle 29,
  square 19, round 16, oval 6, geometric 5, aviator 2, not listed 8; black 34, other 51. Few new per
  page, so the pool is close to used up: all 85 taken; EyeBuyDirect gives about 85, not 100 (stated,
  rule not loosened). Known gap: the colour word list lacks "leopard" (candidate Lena Leopard passed by
  name); the by-eye R2.3 check drops such frames; the list is not changed mid-run.
- Zenni: 125 bases after slug words (stainless 47, sun 11, titanium 11, rimless 10, half-rim 9,
  metal 8, browline 5, kid 1, sport 1, existing 8); product pages rendering; 11 of the first 15 pass.

S2 (product pages and selection; finished before the clock read 12:05:34):
- EyeBuyDirect: 85 product pages rendered; ebd_collect.py accepted 82 (all 82 have weight and lens
  height, 4 frame images each = 328 files); 3 failed "product not found in page" (Little Bristol 19667,
  Crew 32490, Ray-Ban RB7025 21261): skipped, reason in results/17-study/s2-ebd-select.json.
- Zenni: 125 product pages rendered; accepted 93 (747 files incl. the try-on layer PNGs); dropped:
  material 27, rim not full 3, no solid colour name 2 (results/17-study/s2-zenni-select.json).
- Set before looking: 82 + 93 = 175 frames (not 200: the EyeBuyDirect pool under R2 is about 85).
  Downloads: EyeBuyDirect started 11:56:20 (log), Zenni at 12:05:34 (clock read).

## 5. Stages (pipeline; each stage reads only the previous stage's output)

- S0 baseline: hash every file under results/12-lens ... results/16-temple-tip and tests/snapshots;
  run tests (expect 52 of 52). Output results/17-study/s0-baseline.json.
- S1 select: render listing pages (scripts/fetch_page.py --render: robots, 4 s pacing, copy kept,
  logged), list candidates by section 4. EyeBuyDirect: acetate pages 2 to 19 (plastic/TR90 if needed).
  Zenni: base products from the saved listing pages (265 links), product page per product, first
  opaque solid colour variant.
- S2 collect: product page per candidate (sizes incl. lens height and weight are only on product
  pages: the listing record has lens height None, weight absent, checked); download frame photos with
  the existing dl_images.py (unchanged; 4 s per host, robots, no retries). Long: runs in a visible
  window with progress and a background waiter. Disk check first (E: 8.4 GB free at last read; about
  0.6 MB per frame expected, about 120 MB in all).
- S3 records and views: view label from the file name pattern (EyeBuyDirect _0 front, _1 3/4,
  _2 side, _3 inside; Zenni -front-view, -angle-view, -side-view), checked by looking at a contact
  sheet per frame (opaque check, person check, view check). Mismatches written down.
- S4 measurement adapters: copies of the existing measuring functions (lens contour, front width,
  temple bend/length, tip outline, strip share) behind one interface measure(frame) -> record.
  Equivalence test: run on the 29, must give the same numbers as the existing results files
  (difference 0, or the reason written). Only then run on the new frames.
- S5 quality gates: the existing gates (view status, isolation check, bend sanity, shadow/shine
  share), each counted; a frame failing a gate abstains for that value, never forced.
- S6 study: proxy validation against shop sizes (section 3.1), pattern search by group (3.2), physics
  fit (3.3), cross-route agreement (3.4). Leave-out validation (train on part, check on the rest;
  shops swapped) for any formula. Results with numbers in this file.
- S7 close: tests 52 of 52, hashes equal to S0, every started program closed, process list checked.

## 5a. Checks made while designing (2026-12-16, by reading each script line by line)

- C1. Side-view mm scale is circular for temple length. build_temple.py lines 54 and 97: temple height
  mm = band_px x seller L / (l1_px + l2_px). The arm path in pixels is SET equal to the seller's L. So L
  can never check the side view. Proxy checks must use a size the method did not use as its scale.
- C2. Which existing code can run UNCHANGED on new frames (needs only sizes.json + photos):
  scripts/15-temple/bend_iso.py, scripts/16-temple-tip/q3_medial.py, taper.py, shadow_check.py,
  endcap_check.py. Which cannot: the lens step (results/lens-contours-29.json came from the owner's own
  quick test, no script in the repo: research/12-lens.md 6.1), hence front, hinge (by-eye lists),
  build_temple (reads lens-29 and hinge-29), corrected_height and mass_fit (read temple-29/front-29).
- C3. How unchanged code is run on new data without touching anything (pattern: MIRROR SANDBOX). Each
  script finds its root as parents[2] of its own file. Byte-identical copies (SHA-256 checked against the
  originals) are placed in work/17-study/mirror/scripts/...; their root is then the mirror, so they read
  mirror/data/ and write mirror/results/. Equivalence run: mirror with the 29's data must reproduce the
  real results files exactly (same values). Then the same copies run on the new frames.
- C4. Where unchanged code cannot run (C2), a NEW study module re-states the same formula (e.g. temple
  height = band_px x L / path_px, strip share by corrected_height.strip_share loaded from the source
  file's function only), and is proved equal on the 29 before use. Physics needs front area: NEW module
  (front photo silhouette minus lens openings, scale (A + DBL) / centre distance), checked against
  results/13-front/front-29.json on the 29, error reported, labelled NEW.
- C5. Collector: ebd_collect.py, zenni_collect.py, dl_images.py are used unchanged (arguments give all
  paths). finalize.py is NOT used: it has a fixed root and appends to the existing data/SOURCES.md; a
  study records step writes the same sizes.json format and its own data/study-200/SOURCES.md.
  dl_images.py and fetch_page.py append to the shared try-ON/logs/fetch-log.csv (append-only log,
  meant for this).
- C6. Zenni product pages carry JSON-LD with every colour variant (sku, colour, width, height,
  weight, material); checked on the saved page i6b-zenni-p-125221.html (5 variants). Lens width,
  bridge, temple length come from the page text (zenni_collect.py, as before).
- C7. Colour order (amends A1 after C6): Black first if the model offers it, else the first variant
  whose colour name passes R2.3. Why: the measuring code was built and checked on dark frames on white
  backgrounds (colour distance > 60 to the border median); colour is recorded as a study variable so
  the non-black subset tests that limit instead of hiding it.

## 5b. S6 analysis rules, fixed BEFORE the new photos are looked at (2026-12-16, written between the clock reads 11:55:39 and 11:58:31)

Each analysis states its input, what decides it, and its label. All on the study set; the 29 reported
separately (they shaped the methods, so they are not a fair test).
- S6-A proxy: photo RATIOS against seller sizes the method does not use as scale (C1).
  A1 lens height: front photo lens-opening box height / width x seller A, against seller B. NEW module
  (method of the owner's quick test: openings brighter than grey 180, research/12-lens.md 6.1), run on
  the 29 and the study set. Reported: error in mm (median, 90th percentile), by shop and colour.
  A2 front width: outer width px / lens-centre distance px x (A + DBL), against seller W (EyeBuyDirect W
  = screw to screw by its FAQ; Zenni "Frame Width"; reported per shop, never pooled blindly).
  Label: MEASURED (against seller truth, about +-1 mm, whole-mm listings).
- S6-B taper: tip/pre-bend ratio from the unchanged q3_medial.py + taper.py on every three-quarter
  photo; gates: isolation passed, end collapse (endcap_check), light share (shadow_check). Spread and
  groups (shop, shape, material, colour, lens width bins). Label: PATTERN (no truth).
- S6-C side: on true side views (Zenni), band height mm, strip share, single-arm height (s4_side_values
  formulas). Relations to A, B, L, weight. Label: PHOTO-DERIVED ESTIMATE / PATTERN.
- S6-D physics: seller weight = a x rho x front solid area + c x temple side area (+ intercept), front
  area from the A2 silhouette; acetate and plastic separately; leave-one-out and shop-swap prediction
  error. A coefficient outside its physical range (front 3 to 8 mm, temple 3 to 4.5 mm effective) means
  "not identifiable", not a result.
- S6-E cross-route: frames with both a measured side view and a passing three-quarter view: tip height =
  taper ratio x single-arm height; compared with the group pattern of S6-B/C; disagreement reported.
- Tip height itself has no truth, so its error cannot be computed (section 3). What can be checked: on
  frames WITH a measured single-arm height (S6-C), predict it by leave-one-out from a formula on seller
  sizes / groups, and compare with predicting the plain median (the current GUESS rule, 6.24 mm on the
  29). A formula is offered for production only if its leave-out error beats the median's; otherwise the
  GUESS stays and the result says so. The tip value then stays labelled GUESS (or PATTERN), never MEASURED.

## 5c. S6-A first results on the 29 (method check before the new set; 2026-12-16, before the clock read 11:58:31)

Files: results/17-study/s6a-front-29.json (scripts/17-study/s6_front_ratio.py), test
scripts/17-study/s6a_check29.py. All 29 measured (gate G1 passed on 29 of 29).
- A1 raw (aspect x A vs seller B): EyeBuyDirect median |err| 1.20 mm, signed +1.14, p90 2.09; Zenni
  median |err| 1.35, signed -0.59, p90 5.51.
- H-B (groove inset) test: per-spec insets give |err| 0.03, but this is CIRCULAR: build_front.py line 47
  computes inset_v from seller B. Usable form (median insets 0.84 h / 0.41 v mm per side): EyeBuyDirect
  |err| 0.77 (signed +0.54), Zenni |err| 1.26 (signed -1.12). Opposite signs: one inset does not fit
  both shops. So photo ratios in this data recover a known size to about 0.8 to 1.3 mm median.
- A2 width: W_pred - W = +9.98 mm (EyeBuyDirect), the same as front-29's +9.96 (arm removed there).
  H-W (temples in the photo cause it) is REJECTED by this. EyeBuyDirect W is screw to screw (its FAQ),
  both methods measure the outer edge: a definition gap, not a photo error. W cannot be a MEASURED check
  of outer width; the gap itself (about +10 mm, p90 12.9) is a PATTERN. Zenni: 6 of 8 front photos touch
  the border (cut), so Zenni A2 is not valid on these photos.

## 5d. EyeBuyDirect study set: look step and first results (after the clock read 12:27:46)

- Look step (results/17-study/s3-look-ebd.json, contact sheets work/17-study/look/eyebuydirect-01..11):
  82 frames, 45 kept, 37 dropped (translucent 21; two-tone / pattern / gradient 16); 0 photos with a
  person; 0 wrong view labels. Kept with flags: 6 white/cream (light colour), 3 "possibly translucent",
  1 metal brow bar. Thumbnail judgement; uncertain calls marked in the file.
- Mirror sandbox (unchanged scripts) on the 45 (set ebd45): side photos angled 43, ambiguous 2, true
  side 0 -> 0 measured side views (as on the 29's EyeBuyDirect frames). Three-quarter isolation passed
  39 of 45 (6 "path too short"). Taper ratio n 39: median 0.946, p10 0.659, p90 1.291, range 0.395 to
  1.800 (the 29: n 27, median 1.009, p10 0.380, p90 1.299).
- S6-A hold-out (constants fixed on the 29, not refitted; scripts/17-study/s6a_holdout.py):
  lens height from the photo ratio, raw: median |err| 0.78 mm, p90 2.02, signed +0.78; with the 29's
  median groove insets (0.84 / 0.41 mm): median |err| 0.47 mm, p90 1.47, signed +0.21; one frame over
  2 mm (27213, +2.81). So the inset correction found on the 29 HOLDS on 39 new frames (MEASURED, seller
  whole-mm truth).
- Width gap (outer width - EyeBuyDirect screw-to-screw W): median +11.18 mm (the 29: +9.98), range +3.31
  to +17.29: the gap exists on new frames, but its spread (about +-7 mm) makes "outer = W + 11" a weak
  formula (PATTERN).
- Light-colour limit, now TESTED: the opening gate failed on exactly the 6 white/cream frames and on no
  other frame (15829, 16625, 24509, 24978, 30138, 30659). The colour-distance > 60 rule cannot separate a
  white frame from the white studio background. Not fixed here (no change to existing code); recorded.
- S6-D physics on the 39 measured (scripts/17-study/s6d_physics.py, results/17-study/s6d-physics-ebd45.json):
  acetate n 20: a = 6.54 +- 0.93 mm (jackknife SE), inside the sourced 6 to 8 mm front sheet range; c =
  5.53 +- 2.09 g; corr(weight, front area) 0.90; leave-one-out median |err| 1.32 g vs 2.00 g for the plain
  median (p90 2.65 vs 4.00). On the 29 the same model gave a = 10.5 mm, c = 1.5 g (not identifiable): with
  more frames the FRONT term becomes physically plausible. c (temples + metal) is too uncertain (+-2 SE
  about 1.4 to 9.7 g) to derive temple side-to-side thickness: the 4.0 mm SOURCE DEFAULT is neither
  confirmed nor refuted. plastic n 19: c = -3.51 +- 5.18 g -> not identifiable (rule fixed before).

## 5e. Zenni study set and the cross-route results (after the clock read 13:30:13)

- Downloads: 709 of 747 files; reruns 3 to 6 added none, so the 38 left are steady failures (HTTP 404, or
  URLError on every run): skipped (rule 25); missing views show as missing in each sizes.json.
- Look step (results/17-study/s3-look-zenni.json): 93 frames, 28 kept, 65 dropped (pattern 17, translucent
  12, two-tone 15, clear part 11, clip-on sun sets 6, rhinestones 1, metal wire 1, safety 1, glow 1). Five
  frames dropped in 06b were picked again by the mechanical rule and dropped again for the same reason.
  Seven kept frames carry logo text in the front photo (flagged: it would corrupt a front-width mask).
- Mirror sandbox on the 28 (set zen28): true side 26, ambiguous 2 -> 24 measured side views (the 29 had 7).
  Three-quarter isolation passed 28 of 28.
- S6-B taper ratio by shop (scripts/17-study/s6b_taper_by_shop.py), replicated on independent sets:
  EyeBuyDirect 1.024 (the 29, n 20) and 0.946 (new, n 39); Zenni 0.714 (the 29, n 7) and 0.685 (new, n 28).
- S6-E cross route (scripts/17-study/s6e_side_tip.py, NEW module). Two defects of the NEW module were found
  by looking at the rows and fixed by dated amendments in the code, for every frame alike: (1) printed text
  on the arm made holes in the mask, so the distance transform measured to a letter (SEEN on 4481021);
  first explanation (tracker on a thin run) was WRONG: probe_band.py showed band_px = outer extent on all
  24 frames, so bend_iso.py is not affected; (2) the hole fill started at a pixel that is object when the
  frame touches the corner (pre-bend ~1500 px on 9 frames); fixed by padding.
  Result: side-view tip/pre-bend HEIGHT ratio, Zenni n 24: median 0.869 (0.584 to 1.257); the 29's 7:
  median 0.908. Against the three-quarter ratio on the same frames: correlation 0.23 (Zenni), 0.37 (the 29,
  n 6); median |difference| 0.19 to 0.23. So the three-quarter taper ratio does NOT follow the frame's tip
  height ratio; together with the shop split, the three-quarter ratio is not usable for tip height.
- The pre-set rule "tip = side ratio x single-arm height" rests on an assumption the data breaks: the
  pre-bend width differs from the 40-55 % band (e.g. 53 vs 137 px on 123921: arms narrow along their
  length). Amendment (dated in the code): DIRECT estimate = tip width px x the side view's own mm/px x
  (1 - strip share). Zenni n 23: median 4.88 mm, p10 2.94, p90 6.15 (2.63 to 6.58); the 29's 7: median
  4.47 (3.49 to 5.43). The pre-set rule gave 2.83 to 13.48 (Zenni). Assumptions of the direct estimate:
  side scale = seller L / arm path px (joint proxy); far-temple strip share at 40-55 % holds at the tip.
  Label: PHOTO-DERIVED ESTIMATE; no truth exists for the tip.
- Production test (scripts/17-study/s6f_predict.py, results/17-study/s6f-predict.json), leave-one-out over
  30 measured true-side frames, seller A / B / DBL / L / weight vs the plain median:
  single-arm height (median 6.70 mm): no seller size beats the median except L (1.50 vs 2.11 mm), and L
  is the side view's own scale (C1), so that win is circular and NOT accepted; all five together 2.08 vs
  2.11 (no real gain). Tip height direct (median 4.60 mm): nothing beats the median (A and DBL tie at
  0.60; all five 0.89, worse). So no formula on seller sizes is offered; the data supports a population
  median with leave-one-out error about 0.6 mm (on this estimate, not on truth).
- What this means for the tip GUESS (no change made to any existing result): the current tip-height GUESS
  is the single-arm median 6.24 mm (build_tip v4). The direct photo estimate of the tip itself on 30
  frames has median 4.6 mm. If the direct estimate's two assumptions hold, the current GUESS is about
  1.6 mm too high for the tip. This is a proposal for the owner's decision, not applied.
  Correction after review 4 (2026-12-16, 16-temple-tip.md 17): all 30 frames are ZENNI true-side photos
  (EyeBuyDirect gave 0 true side views); 4.6 mm is a Zenni photo-cohort estimate, not a value for
  EyeBuyDirect or other shops; its 2.63-6.58 mm range is the spread of estimates, not a calibrated error.

## 5f. Status of each open question after the study

- Photo ratios recover a known size (lens height) to median 0.47 mm on 39 new frames with constants from
  the 29: the photo-shape route works on dark/coloured frames (MEASURED).
- White/cream frames on white backgrounds: the existing mask fails (6 of 6): a real limit.
- Weight physics: pins the acetate front (6.54 +- 0.93 mm), not the temples.
- Tip height: three-quarter route rejected (shop-dependent, 0.23 correlation with the side route); side
  route gives median 4.6 mm (PHOTO-DERIVED, two assumptions, Zenni true-side photos only, n 30); seller
  sizes do not predict it.
- Side-to-side thickness: the weight test gives only a range COMPATIBLE WITH THE CHOSEN ASSUMPTIONS
  (3.0-4.0 mm, 15 acetate frames, rule "at least 12 for every metal mass"; 2.5 mm also fits 14 of 15
  under two metal masses), never a measured range; the maker's sheets (acetate only) span 3.0-4.6 mm.
- Set size: 175 collected, 73 kept by R2 (45 + 28), not 200: the shops' opaque-solid plastic full-rim
  pool is the limit (EyeBuyDirect about 85 by rule; most Zenni colours are patterned or translucent).

## 6. Design rules (system design)

- One adapter per shop (EbdSource, ZenniSource) with the same output record: adding a shop = one new
  adapter, no change elsewhere. One measure module per quantity. Stages joined only by files.
- Idempotent and resumable: a stage skips items whose output exists and is valid.
- No per-frame or per-name rules in code (same test idea as T08/P06); word lists only for page
  vocabulary (colour words), written in the code with their reason.
- Every number in this file comes from a results file named next to it.

## 7. Not answered by this design (open)

- Whether 100 frames per shop pass R2 at all (EyeBuyDirect after page renders; Zenni unknown).
- Whether shop photos of light colours segment as well as black (A1 risk).
- True tip size: still no ground truth (section 3).
