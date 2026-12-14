# Item 3. Scale and camera

Status: FINISHED 20:10:09 (written by the lead; part 3a desk research, part 3b recommendation)

The owner's point 3: "Decide how the product obtains millimetres ... State what it reports when no
metric reference is supplied ... Stop when: the product has one defined scale policy and explains
uncertainty when scale is estimated." Plus additions A3 (free references ranked by their own
uncertainty) and A4 (camera model) from `docs/02-RESEARCH-PLAN.md`.

Labels: SOURCE (page or document opened; exact words), SEARCH RESULT ONLY (seen in a search summary,
page not opened), MEASURED (read on this PC), JUDGEMENT, NOT TRIED.

## 3.1 Already known (not redone)

- Photos alone give no absolute size, even with a calibrated camera; a known distance between cameras
  or a known object size gives it (01 A7; COLMAP issue 1653).
- Tested before:
  - the printed size as scale: r21 M1, lens width within ±0.5 mm in 4 of 7 runs (computer-made
    pictures only);
  - calibrated cameras: r21 M2b, 2 of 8;
  - one bank card on hand-held photos: r22, about 2.5% U95 per card, dominated by blurred card edges,
    an unknown gap between the frame and the card, and tilt;
  - TripoSR's own scale: 10 to 13% too small.
- r22 could not find the laptop camera's focal length: the cards were small (about 250 px) and only 7
  to 10 degrees from facing the camera, so they said almost nothing about it (r22 B.2).
- The reference used to JUDGE must be known to one fifth of the limit (01 A8): 0.1 mm for ±0.5 mm.
  ISO 12870 itself says frames are measured "with a linear measuring device that is accurate to at
  least 0,1 mm" (r21 desk-a 2.4).

## 3.2 How exact the scale must be (JUDGEMENT, arithmetic)

- **To build a model within ±0.5 mm:** a front about 135 mm wide with a ±0.5 mm limit leaves at most
  0.37% for the whole error. Giving half of that to the scale: the scale's own 95% uncertainty should
  be at most about 0.18%.
- **To JUDGE a model:** the reference must be known to 0.1 mm, which is about 0.07% of 135 mm.

## 3.3 No-cost references, ranked by their own uncertainty (addition A3)

**R1. A screen's pixel grid, used as a ruler and pattern. Best by its own numbers, but only where the
screen's pixel size is known.**
- Evidence:
  - This laptop's panel identifies itself (EDID, read from the registry by
    `scripts/03-scale/read_edid.ps1`, MEASURED) as maker LEN, panel "NV140FHM-N4U", 1920 x 1080
    pixels, image 309 x 174 mm (whole millimetres only).
  - The datasheet of its sister model NV140FHM-N41: "Active area 309.312(H) x 173.988(V) mm",
    "Pixel pitch 0.1611(H) x 0.1611 (V) mm" (SOURCE, BOE spec, raw PDF read at 20:03:31, copy `try-ON/work/pages/e2e.ti.com/boe-NV140FHM-N41-spec.pdf`,
    https://e2e.ti.com/cfs-file/__key/communityserver-discussions-components-files/138/NV140FHM_2D00_N41-Final-Product-spe.pdf).
  - The N4U's own datasheet: NOT FOUND by me (one search). Its EDID agrees with the N41 to the
    millimetre (JUDGEMENT: the same glass size is likely, not proven).
  - Flatness: "An LCD screen is flat, and the displayed dimensions of the pattern are highly accurate
    and without distortions. Song Z. [5] states that the flatness of a printed checkerboard easily
    exceeds 0.1 mm, while the planetary deviations of standard LCD panels are below 0.05 mm" (SOURCE,
    second-hand inside it: Sensors 2019, 19(2), 246, "Camera Calibration Using Gray Code",
    https://www.mdpi.com/1424-8220/19/2/246, opened 20:04; copy
    `work/pages/www.mdpi.com/mdpi-sensors-19-246-graycode-html.txt`, line 280). The same paper
    reports a focal length 1.5 times more precise with a screen pattern than with a checkerboard (its
    abstract).
- Uncertainty: no tolerance for the active area is given in the datasheet lines read. If the pitch is
  as designed, a pattern 300 mm long is known far better than 0.1 mm (JUDGEMENT, not verified). Not
  yet counted:
  - the cover glass over the pixels shifts the pattern seen at an angle (not measured);
  - the page must draw one pattern pixel per screen pixel (our own page can; NOT TRIED).
- Limits:
  - a web page cannot learn a screen's physical pixel size by itself, so this works only for a
    screen whose model and datasheet are known: a lab, or a shop set-up with a listed screen;
  - the second screen on this PC, Samsung C24F390, is curved: "Flat / Curved Curved ... Screen
    Curvature 1,800 R" (SEARCH RESULT ONLY, samsung.com spec pages), so it is not a flat ruler;
  - this laptop's own camera faces the user and cannot photograph its own screen, so another camera
    would be needed.
- Verdict: the most exact free reference found, and it can also be the backlight that kept thin rims
  in r21 (W.1). NOT TRIED on a real frame.

**R2. An ID-1 card (bank card, ID card). Close to the build budget when the card is new; never enough
to judge.**
- Evidence: ISO/IEC 7810:2019, clause 5.2, "Card dimensions and tolerances": "All points on the edges of
  the card, except for the rounded corners, shall fall between two concentric, similarly aligned ...";
  ID-1 width between 85,47 and 85,72 mm, height between 53,92 and 54,03 mm. For "returned" (used)
  cards: 85,37 to 85,90 and 53,82 to 54,18 mm (SOURCE, ISO/IEC 7810:2019 free sample, raw PDF read at
  20:03:30, copy `try-ON/work/pages/cdn.standards.iteh.ai/iteh-ISO-IEC-7810-2019-sample.pdf`,
  https://cdn.standards.iteh.ai/samples/70483/f0065b890d324ae781b41708b194326a/ISO-IEC-7810-2019.pdf,
  lines 375 to 445 of the text). The nominal size stays "85,60 mm ... wide by 53,98 mm ... high".
- Uncertainty of the card itself (JUDGEMENT, arithmetic, uniform distribution):
  - new card: ±0.125 mm on 85.6 mm, about 0.08% (1 sigma), about 0.17% (2 sigma, k = 2);
  - used card: about 0.18% (1 sigma), about 0.36% (2 sigma).
- Plus measuring it in the photos: in r22 this term was much larger (0.75 to 1.16% for a 1 px shift
  on a 250 px card, MEASURED in r22 B.3). It shrinks with a bigger card image, sharper edges and many
  views (JUDGEMENT; NOT TRIED).
- Verdict: usable to set the scale when the card is large in the picture, in several views, and lies
  flat in the same plane as a pattern. Never usable as a judging reference: 0.17% is 0.23 mm on a
  135 mm front, above 0.1 mm.

**R3. The printed size inside the arm (A, d, l). A cross-check, not a scale.**
- Evidence: ISO 12870 allows each frame ±0.5 mm on A and d and ±2.0 mm on l against its marking (r21
  desk-a 2.4).
- Uncertainty (JUDGEMENT, arithmetic): scale from c = A + d (about 70 mm), the two ±0.5 mm tolerances
  taken as independent and uniform, gives about 0.58% (1 sigma) and 1.2% (95%). That is 1.6 mm on a
  135 mm front, 6 times over the budget.
- Verdict: use it to check a finished model (flag it if the model differs from the marking by more
  than the tolerance plus the model's U95). Use it as the scale only as a fallback, labelled.

**R4. Phone AR measuring (ARKit, ARCore). Too weak.**
- Evidence: a 2022 study against a tape measure at 100 cm: about 99.36% average accuracy for ARKit and
  89.42% for ARCore (SEARCH RESULT ONLY, ITU Kaleidoscope 2022 proceedings,
  https://www.itu.int/en/publications/Documents/tsb/2022-Kaleidoscope-Academic-Conference-Proceedings/files/basic-html/page125.html;
  page not opened). Phone depth sensors "may fail to capture eyeglasses frames primarily consisting of
  thin or filamentary structures" (the 2024 paper, r21 desk-b C4).
- Verdict: 0.6% to about 10%, far over 0.18%. Not used.

**R5. A printed pattern. Not available.**
- MEASURED: this PC has no physical printer (Get-Printer lists only OneNote and "Microsoft Print to
  PDF"). Printing outside costs money (nothing is bought). Printed boards also carry printing and
  gluing errors, and their flatness "easily exceeds 0.1 mm" (Sensors 2019 above).

**R6. Coins. Not ranked.**
- NOT SEARCHED. JUDGEMENT: a coin is smaller than a card, so the same edge error is a bigger share of
  its size, and coins wear. Weaker than R2.

**R7. A known distance between two cameras. Not available.** It needs a fixed two-camera rig or a
slider, which is hardware (the owner: no hardware, buy nothing).

**R8. A caliper or metrology scanner. The only kind of reference that can JUDGE ±0.5 mm.** It is an
instrument, not free; ISO 12870 asks for 0.1 mm. This goes to item 7 as the gap to be stated (see
item 6 for open data that might replace it).

## 3.4 The camera model (addition A4)

- **Recommended:** no separate calibration step. A pattern of known geometry appears in EVERY photo, as
  MEGANE did with its "AR-checker board" and "OpenCV detector and COLMAP for camera extrinsic and
  intrinsic calibration" (r21 desk-b C5). Each photo then gives the focal length, the lens distortion
  and the camera's position relative to the frame. The frame's own lack of texture no longer matters
  for the camera positions.
- Tools: OpenCV 4.12 with its ArUco/ChArUco module is already on this PC (MEASURED: `cv2.__version__`
  4.12.0, `aruco` present). Its licence and functions are confirmed by item 6.
- What r22 teaches (r22 B.2): the pattern must be large in the picture and seen at clearly different
  tilts. Nearly face-on views at 7 to 10 degrees could not fix the focal length. A minimum tilt
  spread is set in item 2 (JUDGEMENT starting value: views 20 to 45 degrees from face-on).

## 3.5 Recommended scale rule (3b)

1. **Default, controlled capture:** a pattern of known geometry in every photo gives the camera model
   and positions. The frame is then rebuilt from several views in true millimetres. The pattern's
   real size comes from:
   - (a) a flat screen whose pixel pitch is known from its datasheet (R1); or, where that is not
     possible,
   - (b) an ID-1 card lying flat on the pattern, found in several views (R2).
2. **Always cross-check:** when the printed numbers are readable or typed, compare them with the
   finished model. If the model differs from the marking by more than the ISO tolerance plus the
   model's own U95, flag "size conflict".
3. **Fallback, no pattern and no card:**
   - With the printed numbers typed: scale from A + d, labelled "scale from printed size (ISO ±0.5
     mm)", with its larger uncertainty (about 1.2% at 95%) written in.
   - With nothing: NO millimetres. The output says "relative shape only, size unknown". It never
     invents a size from an average frame.
4. **Uncertainty, computed as in r22 B.3 and carried into the output (item 8).** Each dimension's U95
   combines:
   - the reference's tolerance (uniform: sigma = tolerance / √3);
   - the noise in finding the reference (bootstrap over views and pattern corners);
   - the rebuilding noise (bootstrap over views);
   - any plane or gap term.

## 3.6 Not answered here

- The N4U panel's own datasheet, the cover-glass shift, and whether a page can draw an exact 1:1
  pattern: NOT TRIED / NOT FOUND.
- A real frame scaled by any of these: NOT TRIED (no real test in this item).
- Coins and printer scaling: not searched (reasons above).
