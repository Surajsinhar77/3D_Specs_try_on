# 03. Decisions of the eyewear-reconstruction research

Started 2026-12-13 at 20:01:01. One block for each research item. Each one first says
"Recommended (waiting for the owner's word)". When the owner agrees, it becomes "Decided by the owner",
with his own words and the time. The reasons and evidence are in the item's file in `research/`.

## Item 1. The first result: Recommended (waiting for the owner's word)

- **First output:** a complete 3D model (GLB, real size, metres) of one conventional full-rim frame,
  with its measurement report. The front dimensions are judged first.
- **Dimensions and limits (error = model minus reference):**
  - lens width A, distance between lenses d: ±0.5 mm (ISO 12870);
    - lens height B, boxed centre distance c, total front width, rim thickness, front depth: ±0.5 mm
    (r21's own choices / JUDGEMENT; only A, d and l come from ISO);
  - temple length l by the ISO rule: ±2.0 mm (ISO 12870);
    - wrap and pantoscopic angles: ±2 degrees; temple opening: ±3 degrees; nose-pad position: ±1.0 mm
    (all JUDGEMENT).
  The success-rate numbers below are JUDGEMENT too.

  Lens width is reported both as the visible opening (measured) and as the boxed size (with the groove
  allowance, inferred).
- **Shape, where a 3D reference exists:** Chamfer at most 0.25 mm, 95th percentile at most 1.0 mm,
  F-score at 1 mm at least 0.95, at 0.5 mm at least 0.80; every part present.
- **Agreement with real held-out photos:** IoU with 2 px tolerance at least 0.60 and mean edge
  distance at most 1.0 mm. On computer-made pictures with known cameras: silhouette IoU at least 0.90
  on each held-out view (r21 P.7). SSIM never decides on its own.
- **Automatic, scalable, honest:**
  - no input set by eye;
  - at most 10 minutes per frame on this laptop;
  - GLB at most 3 MB and 150,000 triangles;
  - at least 90% of first-scope test frames pass;
  - zero silent failures (every failing output flagged by the system itself);
  - 95% intervals contain the reference in at least 90% of dimensions.
- **In scope:** full-rim, opaque front, rim at least 2 mm wide, wrap under about 10 degrees, clear or
  no lenses.
- **Out for now (postponed, never dropped):** thin metal, transparent, rimless, semi-rimless, sports
  wrap, tinted or mirror lenses.
- **Limit only judged where** the reference is known to one fifth of the limit.
- Evidence: `research/01-first-result.md`.

## Item 3. Scale and camera: Recommended (waiting for the owner's word)

- **Default:**
  - A pattern of known geometry appears in every photo. It gives the camera model (focal length,
    distortion) and the camera positions, so the frame is rebuilt from several views in true
    millimetres. No separate calibration step.
  - The pattern's real size comes from a flat screen whose pixel pitch is known from its datasheet
    (this laptop's panel: 0.1611 mm, from its sister model's datasheet), or else from an ID-1 card
    lying flat on the pattern (ISO/IEC 7810: new card 85.47 to 85.72 mm, about 0.17% at 2 sigma, k = 2).
- **Cross-check:** the printed size (ISO ±0.5 mm), when readable, is compared with the finished model.
  A "size conflict" is flagged when they differ by more than the tolerance plus the model's U95.
- **Fallback:**
  - printed size typed: scale from A + d, labelled, with about 1.2% U95;
  - nothing: no millimetres at all ("relative shape only"). An average size is never invented.
- **Not used:**
  - phone AR measuring (0.6% to about 10%, search result only);
  - printed pattern (no printer; printing costs money);
  - coins (weaker than a card);
  - a camera baseline (hardware).
- **For JUDGING ±0.5 mm,** only an instrument known to 0.1 mm will do (caliper or metrology scan): no
  free reference meets the one-fifth rule. This goes to item 7.
- Evidence: `research/03-scale-and-camera.md`.

## Item 8. Output claims and hand-over to try-on: Recommended (waiting for the owner's word)

- **File:** one GLB per frame, in metres, at most 3 MB and 150,000 triangles.
- **Axes:** +Y up, the front faces +Z, the temples toward -Z, +X is the wearer's left. The ORIGIN is
  the nose-rest point of the bridge.
- **Parts:** separate named meshes (rim, bridge, lens, pad, hinge, temple, tip; L and R). Opaque and
  see-through parts never share a mesh.
- **Anchor nodes:** nose contact L/R, ear rest L/R, hinge axes L/R, optical centres L/R, front plane.
- **Labels in the file and in a side report:**
  - every part and anchor: MEASURED, INFERRED (with its rule) or MISSING;
  - every dimension: value, U95, label, and the difference from any reference;
  - photos used, missing views, scale source, camera model, frame type and whether it is in scope;
  - a confidence class: RELIABLE, LOW CONFIDENCE, or NOT RELIABLE (with its rules);
  - appearance values labelled "estimate", never a verified material identity.
- **Visual comparison:** one sheet per photo (photo, model drawn from that camera, overlay, silhouette
  numbers).
- **Checked:** three.js r160 keeps the anchor nodes (name, position, rotation), node extras as
  `userData`, the asset extras, and metres (MEASURED, `results/08-handover/check_contract.json`).
- Evidence: `research/08-output-and-handover.md`.

## Item 6. Data, code and models: Recommended (waiting for the owner's word)

- **Plain answer:** no open data of real frames with a reference good to 0.1 mm exists (not found by
  the item 6 agent, 20:35). No release was found of the frames of MEGANE, the 2026 paper or the 2024 paper.
  So **a small project-specific set is needed**: at least 15 physical first-scope frames (5 tuning, 10
  test), each measured 3 times with a caliper of 0.03 mm stated accuracy or better. Then the same
  again for each later frame type.
- **Usable now:**
  - data: OmniObject3D glasses (5 real scans, CC BY 4.0); Objaverse eyewear (about 215 CC BY models);
    Khronos sunglasses (CC BY 4.0); the LeRobot glasses video (Apache-2.0, no scale);
  - calibration: OpenCV ChArUco (Apache-2.0, on this PC);
  - segmentation: SAM 2.1, EfficientSAM, MobileSAM (Apache-2.0), BiRefNet, rembg (MIT);
  - fitting: Mitsuba 3 (BSD-style, CPU) or plain PyTorch;
  - mesh and file: meshoptimizer/gltfpack, DracoPy, trimesh, Open3D, pygltflib, manifold3d.
- **Not usable:** nvdiffrast (non-commercial), BRIA RMBG-2.0 (CC BY-NC, gated), Kaolin and SoftRas
  (CUDA), PyTorch3D and redner (no Windows Python 3.13 wheel), MVImgNet (request form), ShapeNet
  (non-commercial), shop product photos (EyeBuyDirect's and Zenni's terms forbid it; Warby Parker's could not be read), worn-face datasets (non-commercial).
- Evidence: `research/06-inventory.md`.

## Item 2. The input: Recommended (waiting for the owner's word)

- **One mode for version 1:** the unworn frame standing upright with temples open, on a flat ChArUco
  pattern, photographed with a hand-held phone moving around it.
- **About 40 photos:**
  - an orbit of 24 photos at about 20 degrees above the table, and one of 12 at about 45 degrees;
  - one each straight from the front, the top, both sides and behind;
  - the board at least 20 degrees from face-on in every photo;
  - the frame filling at least half the picture width, at least 25 board corners visible;
  - a plain light background, soft light, sharp focus;
  - clear demo lenses or none.
- **Scale:** from item 3. The printed size typed is optional, as a cross-check.
- **Left out of version 1 (postponed, not dropped):** worn glasses (face hides temples and pads),
  frames lying flat (temples and angles lost).
- **To be tested without the owner (NOT TRIED yet)** on computer-made captures of CC BY models in
  exactly this mode (computer-made pictures only; never proof for real photos). [checker 04, 21:32]
- Evidence: `research/02-input.md`.

## Item 4. What the photos show, part by part: Recommended (waiting for the owner's word)

- **VISIBLE:** front outline, rim face width, front curve, hinge outsides, temples (shape, length,
  bend, opening), lens outline.
- **PARTLY:** rim depth (only where seen side-on), bridge underside, nose pads or pad area, lens
  openings with clear lenses, temple-tip undersides, lens thickness and curve, surface detail.
- **NOT RECOVERABLE:** hinge screw axis (inferred through the hinge block), lens groove with lenses in
  (A boxed = A visible + groove allowance, inferred), inner metal cores and springs, material
  identity.
- **Rule:** MEASURED = seen in at least 2 photos whose rays meet at 10 degrees or more, with U95
  inside the limit; INFERRED = built from a part model, symmetry or a standard value, with the rule
  named in the file; MISSING = not built, which makes the file NOT RELIABLE. A gate-1 dimension that
  is INFERRED makes the file LOW CONFIDENCE at best.
- Evidence: `research/04-parts-map.md`.

## Item 7. The accuracy test: Recommended (waiting for the owner's word)

- **Tier 1, computer-made with exact truth, for development only:**
  - 30 first-scope-like CC BY Objaverse frames drawn with seed 20261213, plus the Khronos frame and
    the 5 OmniObject3D scans;
  - split by frame: 10 tuning, 26 test, with SHA-256 fixed before any method runs;
  - rendered in item 2's capture mode, clean and degraded.
- **Tier 2, the only tier that judges:**
  - at least 15 physical first-scope frames (5 tuning, 10 test);
  - a caliper of 0.03 mm or better, 3 readings per dimension;
  - shape judged against held-out real photos (every 5th photo).
- **Reported every run:**
  - per dimension: error and U95;
  - per frame: gates 1 to 4, parts checklist, time, file size, the system's own confidence class;
  - per type: passes, worst errors, failures counted;
  - honesty: share of failures the system flagged (must be 100%), and U95 coverage (at least 90%).
- **Pass:** at least 90% of test frames pass gates 1 to 4.
- **Changed at 21:21:08 (in 07; written here at 21:21:34):** OmniObject3D glasses_002 was used by item 5, so it moved from the test set to the
  tuning set (test 25, tuning 11).
- **THE GAP:** tier 2 needs physical frames and a caliper. Neither is open source or bought. Until it
  exists, nothing can be called validated against a real frame.
- Evidence: `research/07-accuracy-test.md`.

## Item 9. Appearance: Recommended (waiting for the owner's word)

- **Material classes as glTF presets:** metal, opaque plastic, clear plastic, lens. The class is chosen
  per part from how its highlights behave across views; if unsure, it is labelled INFERRED and LOW
  CONFIDENCE so a person can set it (as D10 does).
- **Colour:** the median part colour over the views, white-balanced by the board's white and black
  squares.
- **Textures:** later.
- Every value is an "appearance estimate", never a verified material.
- **Check:** CIEDE2000 colour difference per part on held-out photos, at most 5 for 90% of parts
  (starting value, JUDGEMENT); SSIM never alone; the owner's eye decides, side by side with the real
  frame (D9 target 9).
- **Open material-estimation methods found** (MaterialGAN and others; SEARCH RESULT ONLY) are for near-flat samples lit by
  a flash, not thin 3D frames: not used.
- Evidence: `research/09-appearance.md`.

## Item 5. Two routes: Recommended (waiting for the owner's word)

- **Baseline:** the calibrated visual hull (r21's M2 code). **Alternative:** a part model fitted to the
  outlines (built for the first time, on the CPU, no install).
- **Both ran on this laptop (MEASURED; computer-made renders of a real scan, exact cameras, scale
  given; one novelty frame outside the first scope; NOT real photos). Neither passed item 1's limits.**
  - **Hull:**
    - 4.5 s;
        - rims and lens openings present; bridge, hinges and temples distorted (coverage 0.62 to 0.79
      within 1 mm; the hull is fatter than the frame, JUDGEMENT from the overlay);
        - A -1.73, DBL +2.85, front width +1.02, temple (r21's L15 rule, not the ISO length) +3.10 mm;
    - Chamfer 1.40 mm;
    - held-out IoU 0.73 to 0.87;
    - 11.1 MB, 462,584 triangles, no part names.
  - **Part model:**
    - 7.6 minutes;
        - 5 named parts; by the checklist: lens openings present (IoU 0.94), rims distorted (0.61),
      bridge, temples and hinges missing (coverage 0.38 to 0.43);
    - 55 KB, 2,116 triangles;
    - B +0.35 mm (pass), A +1.38, DBL +0.60, front width -6.17 (cat ears not modelled), temple (r21's L15 rule) +19.9;
    - Chamfer 1.24 mm;
    - held-out IoU 0.66 to 0.72.

    Its tries 2 and 3 were shaped after seeing this frame, so they are optimistic.
- **Recommended for development:** combine them, as r21 judged. The hull and the masks give the
  outline; the part model, fitted to it, gives clean named parts. Give the part model curved temples,
  hinge blocks and a decoration layer. Test first on tier-1 first-scope frames with item 2's 41 views.
- **Segmentation on real photos:** EfficientSAM-Ti (Apache-2.0, 41 MB) runs in 1.6 to 2.7 s per image
  on this CPU.
    - With a box placed by eye: good in 3 of 6 real pictures, partly right in 3 (JUDGEMENT from
    looking; pixel accuracy not measured, no true masks exist).
  - With no input by eye: failed in 6 of 6.

  So an automatic prompt is needed before it meets "no input set by eye". It could come from the
  board (the frame stands in its middle; JUDGEMENT, NOT TRIED).
- Evidence: `research/05-routes.md`.

## Item 6, amended: shop product pages - Decided by the owner (2026-12-13, answer read at 22:01:11)

- The owner's words: "yes", to: "Can I use shop product pages (EyeBuyDirect, Zenni and similar) for internal
  testing only?" Before that he showed an EyeBuyDirect page (front, side, angle photos; 51-18-148, lens height
  39 mm, front width 127 mm) and said the photos and sizes on shop pages are enough.
- So: about 20 first-scope frames are collected from shop pages (all product photos + listed sizes), used ONLY
  inside this R&D to measure our error; never shipped, shared or put into a report as pictures. Each site's
  robots.txt is followed; no login.
- What this data can judge: errors down to about 1 mm (sizes are whole mm; ISO allows ±0.5 mm per frame).
  The final ±0.5 mm proof still needs a caliper, later. Item 6's verdict "N16 NOT USABLE" is replaced by this
  decision for internal testing.

## Item 10. First models from real shop photos: RESULT (agent finished 23:15:12; checked by the lead at 23:16:37)

- 19 shop frames, split by seed: 6 tuning, 13 test; code frozen 23:09:44, run once on test; fully automatic.
- Scale from the listed front width (variant F): 10 of 13 built; lens width 3.95 mm median error (always too small),
  bridge 0.95, lens height 2.10, temple 6.01 (8 frames); 0 of 13 within the limits.
- Scale from listed lens width + bridge (variant C): 13 of 13 built; lens height within 1 mm on 10 of 13 (median
  0.74 mm); front width 10.11 mm too big (median); temple 9.20 mm (median, perspective of the side photo not modelled).
- Lead's own check of the shops' numbers (`scripts/10-shop-build/check_listed_widths.py`): listed front width minus
  (2 x lens width + bridge) is -1 to +14 mm; on 4 frames it is -1 to +1 mm, which a full-rim front cannot be. So the
  shops' listed sizes disagree with each other; only a caliper can say which is right.
- Files 1.69 to 2.51 MB, under 150,000 triangles, all load in three.js; 0.3 to 6.1 s per frame.
- Failures: one-number scale is only as good as that number; temple needs the side photo's perspective; Zenni
  crops cut the frame; the lens errors in variant F were not flagged ("zero silent failures" not met).
- Evidence: `research/10-shop-build.md`. Shop photos are internal R&D only.

## Item 11. Temple perspective + warning: RESULT (agent finished 01:19:31; recorded by the lead at 01:20:21)

- 10 fresh unseen EyeBuyDirect frames, run once on frozen code. Temple NOT fixed: perspective camera worse than the
  old method (median 10.93 mm F, 6.81 mm C; old method on the same frames 5.51 / 8.57). Lens height (C) within 1 mm on 6 of 10.
- Warning: with the shop's other numbers as cross-check, 60 of 60 failures flagged (zero silent failures) but every output
  flagged, including the 10 correct values. With photos only: 40% of failures flagged, 36 wrong values called RELIABLE.
- Shops' front width conflicts again (+2 to +18 mm over 2A+DBL). Evidence: research/11-temple-warning.md.
