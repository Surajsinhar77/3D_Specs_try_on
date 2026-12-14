# 00. The frame-to-3D application: the owner's goal (a separate, stand-alone project)

Saved on 2026-12-13 at 19:33:58 (clock read in the same command that wrote this time), from the
owner's message in the chat, as `try-ON/docs/12-FRAME-TO-3D-STANDALONE-GOAL.md`. Moved here on
2026-12-13 at 19:53:06 at the owner's word ("created inside this folder(try-ON) a seprate new folder and
put the all R&D work there"). The owner's research plan came in the next message: reviewed in
`01-REVIEW-OF-OWNER-PLAN.md`, rewritten in `02-RESEARCH-PLAN.md`.

## 1. The owner's words (verbatim)

> so this is the goal we need to work as a standalone appication need to build and this applicatin
> output became the input of this peoject try-on .

> ## **Project objective: Automated 3D Eyewear Reconstruction**
>
> Develop a computer vision system that converts photographs of a real physical eyeglass frame into
> an accurate, dimensionally scaled and realistic 3D digital model.
>
> **Input:**
>
> - Multiple photographs of a physical eyeglass frame.
> - Photographs captured from different viewing angles.
> - Controlled or varying camera distances and lighting conditions.
> - Optional physical measurements of the eyeglass frame for dimensional validation.
>
> **Output:**
>
> - Complete 3D geometry of the eyeglass frame.
> - Accurate physical dimensions in millimetres.
> - Reconstructed front frame, lens openings, bridge, hinges and temples (arms).
> - Frame thickness and curvature.
> - Material properties such as metal, plastic, transparency and reflectivity.
> - Textures, colours and surface details.
> - A standard 3D model file (GLB/glTF).
> - Reconstruction confidence and measurement uncertainty.
> - Visual comparison between the original photographs and the reconstructed 3D model.
>
> **Primary constraint:** Develop as an independent, standalone project without depending on an
> existing virtual try-on application, paid digitization services or proprietary 3D modelling
> platforms.
>
> **Primary success metric:** Lowest experimentally validated geometric and dimensional
> reconstruction error against the actual physical eyeglass frame, while maintaining realistic
> visual appearance.
>
> **Initial scope:** Conventional full-rim eyeglass frames, followed by evaluation of thin-metal,
> transparent, rimless and curved sports frames.

## 2. Claude's reading (the owner corrects it if wrong)

- A separate application with its own code. It does not use the try-on app. Its only link to
  try-on is its output: a GLB/glTF file of the frame at real size (glTF units are metres), which the
  try-on loads.
- Judged first by the lowest MEASURED error in shape and in size against the real physical frame,
  with a realistic look kept.
- Nothing paid, no proprietary 3D platform (the same as D4: nothing is bought).
- Order: full-rim frames first; then thin metal, transparent, rimless and curved sports frames.

## 3. How it relates to earlier decisions (facts; nothing in docs/11 changed by Claude)

- D10 point 8 had it only as Claude's JUDGEMENT: "the frame builder runs before the try-on, not
  live, so it can be its own separate piece (or project)". The owner has now set it as a separate
  stand-alone project.
- D10 (frames for try-on version 1): way 2 (3 photos + printed size), 2 to 3 simple full-rim
  frames, materials set by hand, the AI photo-to-3D model dropped, way 5 later for thin metal and
  rimless. The new goal asks for more: materials and textures from the photos, confidence and
  uncertainty, comparison pictures, and later the hard frame types. Whether D10 stays the plan for
  version 1's frames or waits for this application is the owner's word.
- D11 point 5 (hard frame types) is postponed, never dropped; the goal's "followed by evaluation of
  thin-metal, transparent, rimless and curved sports frames" matches it.
- D8 / D11 point 11 (the team mate's size application) measures the PERSON. This application
  measures the FRAME. Two different projects.
- Where the new project's own folder will be: not decided. Until the owner says, everything stays
  inside `try-ON` (CLAUDE.md rule 16).

## 4. What is already known for this goal (r21 and r22), with each result's limit

**4.1 r21 (2026-12-12): computer-made pictures of 7 known 3D frames only, exact cameras; NOT real
photos, NOT a real camera.** Source: `research/earlier/r21-frame-to-3d.md` (in this folder) sections S, R, W, N;
report 8.64 to 8.73; checked by checker v9.
- 0 of 35 judged runs passed every limit.
- Closest shape: way 2 (M1: 3 photos + printed size, a part model): Chamfer 0.20 to 0.34 mm,
  F-score at 1 mm 0.96 to 0.97 on the frames the agent made itself; lens width within ±0.5 mm in 4
  of 7 runs, bridge in 5 of 7; failed on the thin silver frame with noisy pictures; poor on the one
  frame it did not make (Khronos aviator: F-score 0.63, Chamfer 1.09 mm); nose pads never right; arms
  up to 6 mm too long; 1 to 2 s per frame.
- Backlit outlines (M2b): silhouette IoU 0.95 to 0.98, kept thin rims that lit pictures lost; but
  the front came out 2.4 to 2.6 mm too deep (outlines cannot see hollows); lens width within
  ±0.5 mm in 2 of 8 runs.
- Single-photo AI (TripoSR): 3.3 to 23.9 mm off; dropped (D10). Classic photo matching: points on
  only 3 to 10% of the frame.
- Materials: colour close for black plastic and silver metal, wrong for dark gun-metal; clear lenses
  got a false grey tint; no logos, patterns or coatings rebuilt; "realistic" not reached.
- Files: every usable shape was over the 3 MB / 150,000-triangle web budget; shrinking was NOT TRIED.
- Lesson on measuring: SSIM was 0.955 on a model with its rims missing (silhouette IoU 0.108), so
  SSIM alone is not a valid check for thin frames.
- JUDGEMENT, not built or tested: backlit capture + calibrated cameras + a part model FITTED to the
  outlines + materials from lit photos.

**4.2 r22 (2026-12-13): REAL photos, but ONE thin round metal frame (the owner's), hand-held laptop
camera, bank card size ASSUMED (85.60 x 53.98 mm), some inputs set by eye.** Source:
`research/earlier/r22-real-frame-test.md` (in this folder) section E; report 8.74 to 8.77; checked by checker v10.
- A 3D copy was built: 0.24 MB, 9,544 triangles, 22.4 s of computing after the inputs set by eye.
- Size against a held-out card photo: lens width -1.02 mm (U95 2.07), lens height -0.67 (U95 1.58),
  bridge -0.49 (U95 0.85): all inside the card's own uncertainty. ±0.5 mm CANNOT be judged with a
  card; it needs a ruler or caliper.
- Shape: 0 of 28 held-out photos "fit" (mostly the pose-finding tool picking wrong places, 16 of 19);
  in 3 photos with the right pose (chosen by eye) the rims sit 0 to 1.4 px from the real rims, the
  bridge about 5 px off, the arms do not match (arm length 140 mm ASSUMED).
- The laptop camera's focal length could NOT be found from the card; front curve assumed flat.
- No real full-rim frame has been tested.

**4.3 Market and research (desk research in r21, section D).**
- Fittingbox: 2 photos "about 30 seconds" but "cannot ensure quality rendering for thin-framed or
  rimless glasses"; studio scan "usually requires 3 weeks"; real size from a caliper "to two decimal
  places"; its patent uses a backlit background, silhouettes and calibration spheres. Its only
  accuracy claim, "Sub-millimeter modeling", comes with no test shown (COMPANY CLAIM).
- No independent test of any vendor's accuracy was found by r21.
- Research: one-photo template method measured only on computer-made frames (Zhang 2024); MEGANE
  about 8 hours per frame on a V100 GPU; lens-opening outline from 4 calibrated cameras 0.42 to
  1.85 mm (Guzman and Agudo 2026).

## 5. Open at the start (not answered by r21 or r22)

- How to measure error against the REAL frame without buying anything: no true 3D shape of a real
  frame exists here; a card is not exact enough for ±0.5 mm; which references the owner already has
  (a steel ruler, a caliper, a frame with readable printed numbers) is not known.
- No real full-rim frame tested; no transparent, rimless or sports frame tested on any input.
- The laptop camera's focal length and lens distortion are not measured.
- The part model fitted to backlit outlines: not built.
- Materials, textures, logos from photos: not reached.
- Shrinking files under 3 MB without losing accuracy: not tried.
- GPU-only and login-gated methods: not tried (no GPU on this laptop, no logins; skipped-and-why.md).
