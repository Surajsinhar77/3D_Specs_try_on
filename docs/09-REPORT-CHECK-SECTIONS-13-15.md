# Check of sections 13, 14 and 15 of the R&D report (docs/07), by checker v4

Started 2026-12-11 11:46:59 (clock). Checker v4, an AI agent that did not write the report or
the research files it rests on.

What is checked: every numbered statement of sections 13, 14 and 15 of
`docs/07-LIVE-3D-GLASSES-TRY-ON-RESEARCH-REPORT.md`, plus the section introductions and the
ranking 15.Z.

How, for each statement: (1) find the cited evidence in the research file and, where a saved
copy exists, in `work/pages/` (file, line, quote); (2) is the statement at the same strength as
the evidence, with its limits kept ("one run", "second-hand", "search result only", "vendor's
claim", "our sum, not a measurement"); (3) is its Checked line true; (4) are the labels right (a
company's claim stated as a fact is OVERSTATED); (5) a sentence with no evidence is UNSUPPORTED.

Verdicts: CONFIRMED / PARTLY RIGHT / OVERSTATED / WRONG / UNSUPPORTED / NOT CHECKABLE NOW (why).

Fixes: for every statement that is not CONFIRMED, the report was edited (only inside sections 13
to 15) so that it says what the evidence supports, and its Checked line was set to "checked by
checker v4 (docs/09): ...". Every change is recorded below as old words -> new words.

**Totals: FINAL (see "Final totals" at the end).** 37 numbered statements (13.1 to 13.14, 14.1 to
14.12, 15.1 to 15.11): CONFIRMED 3, PARTLY RIGHT 32, WRONG 1 (14.8, one detail), OVERSTATED 0,
UNSUPPORTED 0, NOT CHECKABLE NOW 1 (13.1). Plus 3 unnumbered parts of section 15: the opening
sentence OVERSTATED, "What this section did not answer" CONFIRMED, the ranking 15.Z PARTLY RIGHT.
Every non-CONFIRMED item was corrected in docs/07; every Checked line in sections 13 to 15 (37 of
37) now carries checker v4's verdict.

**Totals at the end of section 13 (saved between the clock readings 12:01:26 and 12:03:27; a
first version of this line said "12:08", which was not read from the clock):** 15 items (intro +
13.1 to 13.14): CONFIRMED 2, PARTLY RIGHT 11, NOT CHECKABLE NOW 1, intro updated 1; WRONG 0,
OVERSTATED 0, UNSUPPORTED 0.

How the work was split: section 15 statements were read by two helper agents (forks of this
checker, read only), who opened the saved copies and ran the project's existing counting scripts;
checker v4 re-read the points that led to changes and made every edit itself. Sections 13 and 14
were checked by checker v4 directly.

## Section 13 (4D)

**13-intro** updated
- **What I found:** said "These statements were NOT checked by a separate checker".
- **Change made:** "These statements were NOT checked by a separate checker; where the lead checked
  a quote or number in a saved copy, the Checked line says so." -> "These statements were first
  written without a separate checker; checker v4 checked each one on 2026-12-11 from 11:47
  (docs/09), and each Checked line now gives its verdict."

**13.1** NOT CHECKABLE NOW (search-result text, no saved copy)
- **What I found:** `docs/research/r10-what-is-4d.md` lines 12 to 17 have the same two quotes,
  marked "search results, 2026-12-11 10:20"; no saved copy in `work/pages/` (Grep for "adds the
  concept of time": no hit). The statement already says "search results".
- **Change made:** Checked line only.

**13.2** CONFIRMED
- **What I found:** `work/pages/3dmd.com/4d-3dmd-device-fit.txt` line 27: "A device that fits
  perfectly on a static 3D scan can shift, pinch, or lose optical alignment during natural daily
  use"; line 47: "five (5) Modular Camera Units (MCUs) of 15 machine vision cameras" (multi-camera
  hardware). CT quote: r10 line 23, marked search result; the report says so. JUDGEMENT labelled.
- **Change made:** Checked line only.

**13.3** CONFIRMED
- **What I found:** docs/07 row 8.25 "15 pictures a second" (Fittingbox); rows 8.33 to 8.38 "30 a
  second" (one run each); r10 lines 63 to 65 same wording.
- **Change made:** Checked line only.

**13.4** PARTLY RIGHT
- **What I found:** r11 1.1, 1.4, 1.6, 1.12 match; "slippage tolerance" occurs 20 times in
  `work/pages/patents.google.com/us11600051-contact-points.txt` and 17 times in
  `us12718493-contact-points.txt`. Fittingbox's page: "A more accurate positioning of the temples of
  the frame when the face moves" (r11 1.7; saved `fittingbox-luna-premium-positioning.txt`), the
  report said "when the head moves". Meta: `work/pages/www.engadget.com/engadget-meta-rayban-display-how-to-buy.txt`
  line 117 "Sept. 30, 2025", line 122 "Meta isn't allowing online sales of its display glasses.
  Instead, they are only available by reservation at a handful of physical retail stores", line
  124 "book an appointment for a demo ... to make sure customers get the glasses and band that's
  perfect for them"; line 126 says Meta plans to widen availability. So "sells ... only after an
  in-store fitting" was stronger and timeless. Also r11 1.14 is a paper that does show real
  (eye-tracking) glasses moving with speech, so "any paper that shows the frame moving" needed
  narrowing.
- **Change made:** heading "Not found by us: any product or paper that shows the frame moving on a
  face that is smiling or talking" -> "Not found by us: any try-on product, or paper, that
  simulates or shows the virtual frame moving on a face that is smiling or talking (a study of real
  eye-tracking glasses moving with speech is in 13.5)"; "Fittingbox's paid "Premium Positioning" is
  about the arms when the head moves" -> "... is, by its own page, "A more accurate positioning of
  the temples of the frame when the face moves""; "Meta sells its display glasses only after an
  in-store fitting" -> "Meta sold its display glasses only by reservation in a few stores, with a
  demo appointment, "to make sure customers get the glasses and band that's perfect for them"
  (Meta, quoted by Engadget, 30 September 2025)"; saved copies added to the Source; Checked line.

**13.5** PARTLY RIGHT
- **What I found:** `work/pages/pmc.ncbi.nlm.nih.gov/pmc7280360-eyetracker-slippage.txt` line 89:
  four set-ups; "whereas gaze estimates of the Tobii and Grip remained stable when the eye tracker
  moved, the other systems exhibited significant errors (0.8–3.1° increase in gaze deviation over
  baseline)". The report gave the 0.8 to 3.1 degrees without "two of four". r11 1.11: "Three
  searches ... found only patents and guides" ("not found by me").
- **Change made:** heading "but no study gave the slip" -> "but no study found by us gave the
  slip"; evidence "one eye-tracking study: talking and eyebrow movement shift glasses-shaped devices
  enough to add 0.8 to 3.1 degrees of gaze error; a study measuring slip in millimetres was not
  found" -> "one eye-tracking study (2020, four eye-tracking glasses set-ups): talking and raising
  the eyebrows moved the glasses enough to add 0.8 to 3.1 degrees of gaze error in two of the four
  set-ups; the other two "remained stable". A study measuring slip in millimetres was not found by
  us (three searches)"; saved copy added; Checked line.

**13.6** PARTLY RIGHT (small)
- **What I found:** `work/pages/www.warbyparker.com/4d-warby-low-bridge.txt` line 33: "Low-bridge
  fit refers to sunglasses designed for individuals with lower or flatter nose bridges ... standard
  frames may slide, rest on the cheeks, or sit too low on the face"; line 44 "Your frames slide down
  within minutes, no matter how often you push them up". The page is about sunglasses. Zenni: r11
  4.2, read through the web reader, no saved copy (only Zenni help pages are saved).
- **Change made:** "Warby Parker: on low or flat nose bridges" -> "Warby Parker, on its page about
  low-bridge sunglasses: on lower or flatter nose bridges"; Checked line (Zenni NOT CHECKABLE NOW).

**13.7** PARTLY RIGHT (small)
- **What I found:** `work/pages/2020mag.com/2020mag-fuel3d-26-billion-poor-fit.txt` line 75 "nearly
  half of eyewear purchases are returned or have to be adjusted due to poor fit"; line 76 "online
  survey of 4,536 adults in the U.K. and America". r11 4.5 lists these limits; r11 4.6 "Three
  searches ... no population count" ("not found by me").
- **Change made:** "a 2019 survey by Fuel3D: "nearly half" of eyewear purchases are returned or
  adjusted for poor fit. A count ... was not found" -> "a 2019 online survey by Fuel3D of 4,536
  adults in the UK and USA: "nearly half" of eyewear purchases are returned or adjusted for poor fit
  (one figure for both). A count ... was not found by us (three searches)"; line numbers added;
  Checked line.

**13.8** PARTLY RIGHT
- **What I found:** "cheek-raise" is not on Google's page: Grep for "cheek" in
  `work/pages/ai.google.dev/mediapipe-face-landmarker-guide.txt` finds nothing; r11 2.1 says the page
  shows "52 ARKit expression blendshapes" with examples "browDownLeft, jawOpen, eyeBlinkRight", and
  that the names being Apple's is "not checked". Apple's cheekSquint is r11 2.2. NoW:
  `work/pages/now.is.tue.mpg.de/now-metrical-leaderboard.txt` line 18 "no scale is computed",
  lines 30 to 31 TokenFace 0.97, line 37 MICA, line 45 DECA, lines 68 to 69 "FLAME 2020 template"
  1.49. Apache-2.0: `work/pages/github.com/mediapipe-github-repo.txt` line 104.
- **Change made:** "gives scores such as cheek-raise and jaw-open for every picture" -> "gives 52
  expression scores for every picture, called "52 ARKit expression blendshapes" (its page names
  jawOpen among them; Apple's ARKit set has cheek-raise scores, "cheekSquint"; that MediaPipe's 52
  are exactly Apple's names was not checked)"; Checked line.

**13.9** PARTLY RIGHT
- **What I found:** saved licences: `raw.githubusercontent.com/deca-license.txt`,
  `mica-license.txt`, `emoca-license.txt` line 2 "Software Copyright License for non-commercial
  scientific research purposes"; `smirk-license.txt` line 1 "MIT License"; `multiface-license.txt`
  line 1 "Attribution-NonCommercial 4.0 International"; `voca.is.tue.mpg.de/vocaset-license.txt`
  line 20 "any use for commercial purposes, is prohibited"; `coma.is.tue.mpg.de/coma-license.txt`
  line 11; `github.com/facescape-github.txt` line 163 "only released for non-commercial research
  use". r11 2.5: TokenFace's licence not checked; r11 3.3: NeRSemble's terms "not on the page I
  read", "D3DFACS: not checked". The report said "Most good ... methods" and that D3DFACS's terms
  "could not be read".
- **Change made:** heading "Most good single-camera 3D face methods and every moving-face dataset
  whose terms could be read forbid company use" -> "Three of the four single-camera 3D face methods
  whose licences were read, and every moving-face dataset whose terms were read, forbid company use;
  so our own data would be needed (JUDGEMENT)"; evidence adds "TokenFace's licence not checked" and
  "NeRSemble's terms were not on the page read, and D3DFACS was not checked"; saved copies added;
  Checked line.

**13.10** PARTLY RIGHT
- **What I found:** `work/pages/flame.is.tue.mpg.de/flame-model-license.txt` line 61 "the right to
  share and adapt the model for any purpose, including commercial use"; `flame-home.txt` lines 26
  to 27 "11/25: Released FLAME 2023 Open Model ... (CC-BY-4.0)"; `flame-texture-license.txt` line 15
  "Creative Commons BY-NC-SA 4.0"; `github.com/google-gnm-github.txt` line 157 "Apache 2.0
  permissive license", line 168 identity, expressions, eyeballs, teeth, tongue. r11 3.4: "Not tried:
  no files downloaded". The heading "can be made" stated an untried step as fact.
- **Change made:** heading "Our test head can be made to smile and talk with a head model that
  allows company use" -> "Our test head could be made to smile and talk with a head model that
  allows company use (not tried: no files downloaded)"; Checked line.

**13.11** PARTLY RIGHT
- **What I found:** `work/pages/arxiv.org/realdenseface-arxiv-html.txt` line 58 "real-time online
  tracking at 84 FPS on an RTX 4090 GPU", line 342 "As more informative keyframes are added ... the
  neutral reconstruction error decreases"; `gery.casiez.net/one-euro-filter-casiez.txt` line 18 "To
  minimize jitter and lag", lines 21 to 23 BSD and MIT; `groups.google.com/mediapipe-group-face-mesh-jitter.txt`
  line 40 "I am facing jittering issue". Row 8.27: 92.8, 88.1 and 83.6 px "(about 10% apart)". The
  heading "truly helps" is r11 5.i's judgement, but r11 5.b says "not proven on our hardware" and 5.h
  is "untested".
- **Change made:** heading "JUDGEMENT: using time (4D) truly helps three deep problems" ->
  "JUDGEMENT: using time (4D) can help three deep problems (none of the three tested by us)"; "size
  swing of about 10% between sessions" -> "about 10% across three sessions"; saved copies added;
  Checked line.

**13.12** PARTLY RIGHT (small)
- **What I found:** r11 5.c, 5.e: Snap's invisible head is from Snap's template page (row 10.17,
  COMPANY), "Snap not tested by us"; Fittingbox's "Premium Positioning" is its own claim (r11 1.7).
  Row 4.15 is rendered head, one laptop. Changelog quote: `work/pages/fittingbox.com/fittingbox-help-changelogs.txt`
  line 462 (10.1.0, 2023-12-07). docs/08 gave rows 4.15 and 10.17 PARTLY RIGHT (small), corrected.
- **Change made:** "Snap already hides the arms behind an invisible head shape, and Fittingbox sells
  paid arm positioning" -> "Snap's template hides the arms behind an invisible head shape and
  Fittingbox sells paid arm positioning (both by their own pages; not tested by us)"; "(4.15)" ->
  "(4.15; rendered head, one laptop)"; Checked line.

**13.13** PARTLY RIGHT (small)
- **What I found:** row 4.19: "One run, back light only", "NOT CHECKABLE in full, docs/06". The
  report said "still broke in hard light".
- **Change made:** "live glasses removal still broke in hard light (4.19)" -> "live glasses removal
  broke in back light in our one run at Specsavers (4.19)"; Checked line.

**13.14** PARTLY RIGHT (small)
- **What I found:** each point (a) to (e) traces to 13.4 to 13.13. Point (a) said "so the size
  cannot jump", a promise nothing has tested.
- **Change made:** "so the size cannot jump (13.11)" -> "so that the size should not jump (13.11;
  untested)"; Checked line.

## Section 14 (taking the glasses off and on by hand)

**14-intro** updated
- **What I found:** the owner's 11:20 words match `r13c` line 6; the four files exist. It said the
  statements were "NOT checked by a separate checker".
- **Change made:** "These statements were NOT checked by a separate checker; where the lead checked
  a quote or number in a saved copy, the Checked line says so." -> "These statements were first
  written without a separate checker; checker v4 checked each one on 2026-12-11 (docs/09), and each
  Checked line now gives its verdict."

**14.1** PARTLY RIGHT (small)
- **What I found:** `r13a` lines 348 to 351: "Not found by me ... These are searches, not proof";
  lines 360 to 365 (mirrors; removal by Fittingbox, Auglio, Even Realities); r13a 1.4 label
  "COMPANY (Banuba, opened) + PRESS (Perfect Corp, snippet only)"; patent US 8,919,955
  "Expired - Fee Related" (r13d 5.4, saved `r13d-patent-us8919955.txt`).
- **Change made:** Source extended with "1.4 for the mirrors: Banuba's page opened, Perfect Corp
  from a search snippet only" and the saved patent copy; Checked line.

**14.2** CONFIRMED
- **What I found:** `work/pages/developers.snap.com/r2-snap-eyewear-tryon.txt` line 122 "Hand
  Occluder: Use hand segmentation to occlude the glasses when hands are in front of the glasses, to
  increase the realism of the experience"; earring template saved
  (`snap-earring-try-on-template.txt`); "Grab Object with Hand" r13a line 41; patents r13a 4.1 (US
  11,670,059, a worn clothing item) and 4.2 (US 11,954,762), saved copies, claims not read. Label
  COMPANY is right.
- **Change made:** Checked line only.

**14.3** PARTLY RIGHT (small)
- **What I found:** `work/pages/ai.google.dev/mediapipe-hand-landmarker.txt` line 191
  "CPU17.12msGPU12.27ms", lines 874 to 875; html line 7507 "17.12ms". r13b 1.6 labels the 15 to 25
  ms "OUR ARITHMETIC (not measured)". r13b 1.9: "nobody has published a number that I found". The
  heading said "nobody has shown it live".
- **Change made:** heading "It looks buildable, but nobody has shown it live on an ordinary laptop
  or cheap phone" -> "It looks buildable (JUDGEMENT, r13b), but we found no one who has shown it
  live on an ordinary laptop or cheap phone"; Checked line.

**14.4** PARTLY RIGHT (small)
- **What I found:** `work/pages/huggingface.co/r4-hf-litert-facelandmarker.txt` line 267 "faces >
  80° rotated / < 50% visible"; r13b 2.1 labels it "second-hand: a Hugging Face page summarising
  Google's model-card PDFs". Decaf: "this paper introduces the first method" (r13b 2.4, the authors'
  claim). DICE: r13a lines 175 to 176 "interactive rate (20 fps) on an Nvidia 4090 GPU". TryLive
  tip: r5 line 561 (our hands-on test). "The hardest problem" is r13b's judgement ("The 3 hardest
  problems", item 1).
- **Change made:** heading adds "(JUDGEMENT, r13b)"; "Google's face model page puts faces "< 50%
  visible" out of its scope. A 2023 paper says tracking a hand touching a face from one camera was
  largely unaddressed before it; research methods for it are heavy (DICE: about 20 pictures a
  second on an RTX 4090 graphics card)." -> "a Hugging Face page summarising Google's face model
  cards (second-hand) lists faces "< 50% visible" as out of scope. A 2023 paper (Decaf) calls itself
  "the first method" to track a hand touching a face in 3D from one ordinary camera (the authors'
  claim); research methods for it are heavy (DICE, 2024: "interactive rate (20 fps) on an Nvidia
  4090 GPU")."; Checked line.

**14.5** PARTLY RIGHT
- **What I found:** `work/pages/ai.google.dev/check-r4-mp-image-segmenter.txt` line 848 "body-skin",
  line 897 "217.76ms", line 898 "71.24ms". r13b 3.5 (left out of the statement): a 2023 paper makes
  a hand cut-out from the 21 hand points and runs on "non-accelerated mobile and monocular hardware",
  used for AR occlusion (search summary only; numbers not read). That bears directly on "at low
  cost". r13b 3.7: "no published proof that I found".
- **Change made:** heading "... is not shown by anyone at low cost" -> "... at low cost: not found
  shown by anyone"; evidence adds the "body-skin" class, GPU/CPU split, r13b 3.5 (second-hand), and
  "Not found by us: anything published showing a cut-out with fingers gripping a thin frame arm";
  source adds saved lines; Checked line.

**14.6** PARTLY RIGHT (small)
- **What I found:** r13b 5.1: Waltemate from a search summary, "my saved PDF copy came out damaged",
  done in "a "CAVE", not on a laptop screen". r13c 3.3: "interaction fatigue is primarily driven by
  visuomotor latency rather than the physical act of gesturing" (N=20), preprint, clothes, public
  screen; found in `work/pages/arxiv.org/arxiv-2608.23345v1-html.txt` line 82. Fittingbox numbers:
  row 8.25.
- **Change made:** "in a virtual-mirror study (Waltemate 2016)" -> "... (Waltemate 2016, in a
  room-sized projection system, not on a laptop screen)"; "A 2026 preprint on gesture try-on for
  clothes found that tiredness came mainly from delay, not from moving the arm." -> "A 2026
  preprint on gesture try-on for clothes on a public screen (20 people in that part) found that
  "interaction fatigue is primarily driven by visuomotor latency rather than the physical act of
  gesturing"."; Checked line (Waltemate NOT CHECKABLE NOW).

**14.7** PARTLY RIGHT (small)
- **What I found (NEXA, read only, nothing changed on D:):** `D:\personal project\NEXA\dev\docs\SWIPE-FAILURE-PATTERN.md`
  line 11 "In dim light (~75–95) the moving hand blurs, MediaPipe returns 0 hands mid-swipe", line
  14 "FPS guard (ADR 0006) suspends recognition entirely", line 35 "bright + fast → 82–100% fired",
  line 36 "dim + fast → 0–31% fired"; `lessons-learned.md` line 29 "~80 % of failed interactions
  were timing". The 5.1-second false-trigger study is not NEXA: r13c 4.1, a living-room study with
  Kinect body tracking, whole body, not a webcam. r13c lines 19 to 21: NEXA "never tracked a hand
  touching or covering the face ... these lessons carry over in kind, not in number".
- **Change made:** "A home study found one false trigger every 5.1 seconds per person, partly from
  touching oneself; touching the face sits right next to a "take off" movement" -> "NEXA tracked a
  hand in open air, never a hand touching the face, so these carry over in kind, not in number
  (r13c). Outside NEXA: a living-room study (Kinect body tracking, whole body, not a webcam) found
  one false trigger every 5.1 seconds per person, partly from touching oneself; touching the face
  sits right next to a "take off" movement (JUDGEMENT, r13c 4.2)"; source adds line 14,
  lessons-learned.md line 29, r13c item numbers; Checked line.

**14.8** WRONG (one detail) and OVERSTATED (small), corrected
- **What I found:** r13c 3.1 (Lavoye 2023) "PAPER (abstract only)" and r13c 3.2 (Yim 2017) "PAPER
  (abstract only)": both abstracts only, while the report said "one read as an abstract only".
  Fittingbox: `work/pages/fittingbox.com/fittingbox-mobile-conversions-blog.txt` line 48 "over 71% of
  eyewear shopping happens on smartphones in 2025"; r13c 5.1 "no source for the 71% is given on the
  page". r13c 3.4: "Not found by me" (three searches). Row 2.17 was PARTLY RIGHT in docs/08 (a 2025
  dissertation abstract exists), so "no independent test shows" needed "found by us".
- **Change made:** "(Fittingbox, a seller, says about 71% of eyewear shopping is on phones)" ->
  "(Fittingbox, a seller, says "over 71% of eyewear shopping happens on smartphones in 2025", with
  no source on its page)"; "two studies (one read as an abstract only), but no study tests ... and
  no independent test shows" -> "two studies (both read as abstracts only; intention, not
  purchases), but no study found by us tests ... and no independent controlled test found by us
  shows"; "(JUDGEMENT, r13c)" on the first sentence; source adds r13c items and the saved page;
  Checked line.

**14.9** PARTLY RIGHT (small)
- **What I found:** r13b 6.2: Raspberry Pi 5 and Jetson Orin Nano, "Its milliseconds were not read
  by me" (saved `mdpi-2025-eyeglasses-detection-edge.txt` line 115 names Raspberry Pi 5). Row 4.14
  names three makers (Fittingbox, Perfect Corp, Snap); row 4.19 one run, back light.
- **Change made:** "(a 2025 paper runs one on a Raspberry Pi 5)" -> "(... ; its speed figures were
  not read)"; "which every maker says fails in named cases" -> "which each of the three makers whose
  words we read says fails in named cases"; "(row 4.19)" -> "(row 4.19; one run, back light)";
  Checked line.

**14.10** PARTLY RIGHT (small)
- **What I found:** r13d 5.1, 5.2: law text "search-result text, NOT opened". r13d 5.5, 5.6: Snap
  US 11,734,959 "Active, expires 2041-06-10", US 12,164,699 "Active", Warby Parker US 12,694,442
  "Active, expires 2043-02-22", label: "Google Patents' status is its own assumption" (r13d 5.4).
  Huawei: r13a 4.3 "granted 2025-03-26", "Family has litigation", no status given. The report
  called all four "Active".
- **Change made:** "Active patents near this: Snap (...), Warby Parker (...), Huawei (...)" ->
  "Granted patents near this: Snap (...) and Warby Parker (...), marked "Active" by Google Patents
  (its own status, not a legal conclusion); Huawei (..., granted 2025, "Family has litigation")";
  saved patent copies added to Source; Checked line.

**14.11** PARTLY RIGHT (small)
- **What I found:** `work/pages/storage.googleapis.com/r13d-model-sizes-headers.txt` line 7
  "Content-Length: 7819105" (hand), line 12 "3758596" (face): about 2.1 times. The report said
  "not checked". Judgement rests on r13d 1.1, 1.2, 4.1 and 14.1 to 14.10.
- **Change made:** "(7,819,105 bytes, about twice the face model, by r13d's reading of file
  headers; not checked)" -> "(7,819,105 bytes, about twice the face model's 3,758,596, from the
  server's file headers saved by r13d; nothing downloaded)"; Source adds the saved file; Checked
  line.

**14.12** PARTLY RIGHT (small)
- **What I found:** r13d 4.3 test 3: "at least 4 of 5 succeed with the gesture on the first or
  second try on both devices"; test 1: frame behind the fingers "judged by eye". Both limits were
  dropped.
- **Change made:** "within two tries" -> "within two tries on both a laptop and a phone held in one
  hand"; "drawn behind the fingers." -> "drawn behind the fingers (judged by eye)."; Checked line.

**Totals after section 14 (saved between the clock readings 12:04:56 and 12:06:53; a first
version said "12:16", which was not read from the clock):** 28 items so far (two intros + 13.1 to 13.14 + 14.1 to
14.12): CONFIRMED 3, PARTLY RIGHT 21, WRONG (one detail) 1, NOT CHECKABLE NOW 1, intros updated
2; OVERSTATED 0 alone, UNSUPPORTED 0.

## Section 15 (development challenges)

The two helper agents opened the saved copies for every quote they could find; checker v4 re-read
in the saved pages the points that led to the larger changes (each marked "re-read by checker v4"
below) and ran the project's own script `scripts/r12a_group_fittingbox_changelog.py` once.

A point running through the whole section: "the leader" / "the market leader" for Fittingbox is
Fittingbox's own claim ("has established itself as the world leader in virtual fitting",
`work/pages/fittingbox.com/check-fittingbox-acquires-ditto.txt`), the same point docs/08 made for
rows 2.3 and 2.15. It was replaced by "Fittingbox" (or by its own claim, quoted) in 15.1, 15.5,
15.6, 15.10 and 15.Z.

**15-intro** OVERSTATED (first sentence), corrected
- **What I found:** "Very few teams in the world have built live 3D glasses try-on" had no source;
  it is the owner's own words, r12b line 6: "till now in this world very few people make this".
- **Change made:** "Very few teams in the world have built live 3D glasses try-on. This section
  collects where they lost time while building it" -> "The owner's starting point (2026-12-11,
  10:53, quoted in r12b): "till now in this world very few people make this"; section 3 maps the
  makers we found. This section collects where builders of live 3D glasses try-on lost time".

**15.1** PARTLY RIGHT
- **What I found:** changelog `fittingbox-help-changelogs.txt` line 192 (10.10.1, "2025-09-07" =
  9 July) and line 186 (10.10.4, "2025-23-07"), 14 days; #1868 lines 136, 153 (2021); three.js
  thread 75783 (2024, scale) unanswered, thread 28365 (2021) asks how to place and turn, not scale;
  Fittingbox PD help: "±1 mm for 7 measure out of 10", "some marginal deviation between two scans is
  expected"; row 8.27: 92.8, 88.1, 83.6 px.
- **Change made:** "Fittingbox, the market leader, added" -> "Fittingbox (which calls itself "the
  world leader in virtual fitting") added"; "Google's free face tracker (MediaPipe) gives every face
  the same size." -> "... gave every face the same size, by its team's words in 2021 (whether
  today's Face Landmarker still does was not checked)."; "how to scale glasses to the face" -> "how
  to scale (2024) or place (2021) glasses on the face"; "The leader's own measuring tool ... and two
  scans of the same person differ" -> "Fittingbox's own measuring tool ... and "some marginal
  deviation between two scans is expected""; "a frame size about 10% different in each of three
  sessions" -> "a different frame size in each of three sessions, lens spacing 92.8, 88.1 and 83.6
  px (about 10% from the first to the third; row 8.27)"; Checked line.

**15.2** PARTLY RIGHT
- **What I found:** changelog lines 462, 438, 405 (Dec 2023, Jan 2024, Mar 2024) right; #4130 line
  139 and 162 to 163 (Google pointed to a smoothing tool in another example); Jeeliz #290 line 135
  "There is a slight stabilization for the pose inside the lib"; MediaPipe #6393 (re-read by checker
  v4): line 118 first report on iPad, line 140 a second developer on iPhone 12 (4 Nov 2026), lines
  218 to 225 a maintainer who labels the issues, 16 Nov 2026: "This is fixed in MediaPipe Tasks iOS
  1.2.3 (Swift Package Manager)", "available via SPM, not CocoaPods". The One Euro authors' words are
  "To minimize jitter and lag"; "cannot correct a placement..." is r11's own judgement.
- **Change made:** "Shaking (jitter) is left to each builder." -> "The free trackers smooth only a
  little, and the rest is left to each builder."; the Jeeliz quote given whole; "On iPhone ... so no
  smoothing at all (one developer's report, 2026; r12b 1.3)" -> "On iPhone and iPad ... so no
  smoothing ran (two developers' reports, 2026); on 16 November 2026 a MediaPipe maintainer (who
  labels the issues) replied "This is fixed in MediaPipe Tasks iOS 1.2.3" (Swift Package Manager
  only, not CocoaPods ...)"; "stops shaking without lag, but "cannot correct ..."" -> "is made "To
  minimize jitter and lag" (its authors), but, in r11's judgement, "cannot correct ...""; "In our
  test" -> "In our test (rendered head, one laptop, three runs)"; Checked line.

**15.3** PARTLY RIGHT
- **What I found:** TechCrunch 2019 lines 67, 69; Amazon US11798248 line 169; Auglio line 68;
  Warby Parker US11783557 lines 260, 831; Fittingbox changelog line 200 and release notes line 35
  (no reason given); MediaPipe #4759 (line 305 re-read by checker v4): "The webdemo with the raccoon
  head no longer has the misalignment, so something changed there" (July 2025); closed for no reply
  after a request to try 1.1.0. The report said "tilts ... closed as "stale", not fixed".
- **Change made:** "Google's ready-made head position tilts 3D objects ...; the issue was closed as
  "stale", not fixed (r12b 2.2)" -> "Google's ready-made head position tilted 3D objects ... (one
  developer's report, 2023, then seen in Google's own demo too). In July 2025 he wrote that Google's
  demo "no longer has the misalignment" while his own three.js setup still did; he was asked to try
  version 1.1.0, and the issue was closed for no reply ("stale"), so whether it is fixed is not
  known (...)"; "(r12a 2.1)" -> "(reasons not stated; r12a 2.1)"; Checked line.

**15.4** PARTLY RIGHT
- **What I found (re-read by checker v4):** #5944 line 183 ends "lacks the bandwidth to address
  this request immediately"; Snap template `r2-snap-eyewear-tryon.txt` line 121 "Mask head sides:
  Adds a 3D mask that will improve the occlusion of the glasses especially with hair and ears".
  Helpers: Babylon.js 10407 line 11 (2020) "I don't think it has been done yet"; MDPI review line
  445 says no validated hair matte, and that this does not establish "a field-wide absence".
- **Change made:** "address this request" -> "address this request immediately" (2025); Snap quote
  given word for word; "also hides things it should not, and 3D engines have no simple switch for
  it (two forum threads ...)" -> "also hid things it should not in two forum threads (three.js 2024,
  Babylon.js 2020); in the Babylon.js one a built-in switch had been suggested, "but I don't think
  it has been done yet""; "hair crossing the rim is not a solved, tested problem" -> "for hair
  crossing the rim the review found no validated method, and says this does not prove that none
  exists"; Google's 2019 hair-mask fix added; Checked line.

**15.5** PARTLY RIGHT
- **What I found (re-read by checker v4):** `r12a-fb-expert-talks-rendering.txt` line 53 "we
  overcame this challenge by devising a material model that renders transparent surfaces
  authentically"; lines 54 to 56: layered frames drawn with "Depth Peeling", then "One of the main
  challenges we faced was to make this fast ... especially on the mobile web platform". The report
  joined the see-through problem to the "make this fast" quote, as if both were unsolved. Helpers:
  changelog line 58 "lower quality frames in 3D Viewer"; the thin-object threads are general
  three.js threads.
- **Change made:** the interview bullet rewritten to say Fittingbox "overcame" the see-through
  problem and that "make this fast" refers to drawing layered frames ("Depth Peeling"), with saved
  lines; "lower quality frames" -> "lower quality frames in 3D Viewer"; "(r12b 4.3)" -> "(general
  three.js threads, not glasses posts; r12b 4.3)"; "the leader added a low-quality switch only late"
  -> "Fittingbox added a lower-quality switch, for its 3D Viewer, only in June 2026"; Checked line.

**15.6** PARTLY RIGHT, with one WRONG date corrected
- **What I found (re-read by checker v4):** the project's script groups 12 entries as "3D frame
  missing or not found", the earliest "10.2.0 (2024-01-05)"; the saved release notes line 143 say
  "Version 10.2.0 - January 5th, 2024". r12a read the date as day-month (May 2024); the release notes
  show January. Helpers: Fittingbox quotes at `r4-fittingbox-3d-digitization.txt` line 78 and
  `r4-fittingbox-3d-from-photo.txt` line 98; Zakeke lines 37, 46; Jeeliz README line 142 ("legacy
  solution", new 3D "from pictures extracted from the product page"); 18 of 75 reproduced.
- **Change made:** "which makes frames itself" -> "which makes the 3D frames itself"; "From May 2024
  to August 2026, 12 changelog entries" -> "From January 2024 to August 2026, 12 changelog entries
  ... (grouped by keyword script, rough; ...; first entry version 10.2.0, "January 5th, 2024" in the
  saved release notes line 143)"; "Shops' own 3D frames arrive" -> "can arrive"; "Jeeliz gave up its
  hand-made 3D frame widget for 3D made from product photos" -> "Jeeliz calls its 3D frame widget
  its "legacy solution"; its new one makes the 3D frames "from pictures extracted from the product
  page""; Checked line (row 2.13 was corrected by docs/08, not plainly CONFIRMED).

**15.7** PARTLY RIGHT
- **What I found:** row 4.17 (re-read by checker v4): "showed "allow permissions" although the
  camera was allowed"; "the cause is NOT CHECKABLE". The report stated the cause as fact. r12a line
  559 to 560 (re-read): iOS 18 in Sep 2024 and "Preventative fix" in Mar 2025, two entries, not
  "each". Helpers: Auglio's table marks Instagram on iPhone and Facebook, not Instagram on Android;
  #5908 opened Mar 13, 2025, still open; Banuba 77 / 11 recounted.
- **Change made:** heading "must work on every phone" -> "must work, or fail with a clear way out,
  on every phone"; "Links opened inside Instagram or Facebook" -> "Links opened inside Instagram on
  iPhone or Facebook ... (Auglio's table for its own try-on; Instagram on Android is listed without
  that note ...)"; "advance work for each new iPhone system" -> "advance work for new iPhone
  systems, twice in its changelog (iOS 18 in September 2024; "Preventative fix ...", March 2025)";
  "one product refused to start on a camera that did not give the picture size it asked for" ->
  "one product showed "allow permissions" although the camera was allowed, and worked after we
  lowered its camera request; that its picture-size request was the cause is not checkable";
  Checked line.

**15.8** PARTLY RIGHT
- **What I found (re-read by checker v4):** `arxiv-2402.05981-dl-inference-in-web-browsers.txt`
  line 151: nine models for "image classification, object detection, and grammar checking"; no face
  model named anywhere in the copy (0 hits); line 2059 "fps decreased by up to 62.7%". The report
  said "Running the face model". Helpers: Jeeliz's README says the page "can be laggy"; r12a 7.10
  rests on DeepAR's list only; row 8.24 is three runs.
- **Change made:** "Tracking plus drawing takes the whole graphics chip: Jeeliz says ... and the
  shop's page around it gets "laggy"" -> "can take ...: Jeeliz says of its widget ... and that the
  page around it "can be laggy""; "Running the face model on the graphics chip made the page up to
  62.7% less smooth in one study" -> "Running a deep-learning model on the graphics chip in the
  browser made the page up to 62.7% less smooth in one study (general models such as
  SSD-MobileNetV2, not a face model ...)"; "Kit makers test on top phones only" -> "A kit maker
  tests only on top phones"; "(row 8.24)" -> "(row 8.24, three runs)"; Checked line.

**15.9** PARTLY RIGHT
- **What I found:** row 4.14 names three makers (Fittingbox, Perfect Corp, Snap); "large" for
  Banuba has no source; row 4.19 is one run, back light. Helpers: 13 removal entries, 12 saying
  "fix", reproduced; Banuba 1.17.7, 2025-12-19; the paper is 2020.
- **Change made:** "Every maker names where its removal fails" -> "Each of the three makers whose
  words we read names where its removal fails"; "A large face-tracking kit maker" -> "A face-tracking
  kit maker"; "live removal is the direct fix but still breaks in hard light (r11 5.f; row 13.13)"
  -> "... but broke in back light in our one run at Specsavers (r11 5.f, its JUDGEMENT; rows 4.19,
  13.13)"; Checked line.

**15.10** PARTLY RIGHT
- **What I found:** the script reproduced 228 entries and every group count; Niantic
  (`niantic-8thwall-next-chapter.txt`, re-read by checker v4) line 9 "February 28, 2026: End of
  platform access ... edit or create projects, or export projects or assets", line 11 hosting
  "decommissioned" after 28 February 2027; row 4.3: Meta shut down third-party effects (re-read).
  Helpers: only the 2023 consent entry says it "would prevent the experience from starting"; the
  2024 one says the try-on "would not properly react".
- **Change made:** heading "the leader's changelog" -> "Fittingbox's changelog ... (rough keyword
  count)"; "The consent screen alone twice stopped the try-on" -> "Twice a consent-screen fault hit
  the start of the try-on"; "added console checks because shops' developers wired it up wrongly" ->
  "added console checks and warnings for shops' developers who wire it up wrongly"; "Builders lost
  their work when Meta closed Spark (row 4.3) and when Niantic wound down 8th Wall" -> "Builders
  lost their effects when Meta closed Spark (row 4.3), and 8th Wall's builders lost editing and
  export on 28 February 2026, with hosting to end after 28 February 2027, as Niantic winds it
  down"; Checked line.

**15.11** PARTLY RIGHT
- **What I found:** r12b 6.9 (re-read by checker v4): Table 4's five systems, none with a complete
  capture-to-display measurement; the review line quoted in the report says what "should" be
  measured, not "rarely measured". r12a line 89: "detectionFailed" signal (r12a 1.3); r12b 7.5 is
  Safari's fake camera only. Helpers: the iPhone crash report was closed by a bot after Google's
  reply.
- **Change made:** "Google closed an iPhone crash report after" -> "an iPhone crash report was
  closed by a bot after Google wrote"; field-data line given its events and "r12a's reading";
  "What should be measured, says the review, and is rarely measured: ..." -> "What should be
  measured, says the review: ...; none of the five systems in its Table 4 has a complete
  camera-to-screen delay measured (r12b 6.9)"; "Browsers' fake cameras can run the camera path
  automatically" -> "Safari's built-in fake camera can run the camera path in automatic tests (...
  it plays a test pattern, not a face)"; Checked line.

**15-did-not-answer** CONFIRMED, two additions
- **What I found:** matches r12a and r12b "Not found / not checked"; it left out the forums r12b
  did not search and DeepAR's missing changelog.
- **Change made:** added "Reddit, Quora, X, Unity, ARKit and ARCore forums and Snap's Camera Kit
  forum were not searched, and DeepAR's changelog was not found (r12b and r12a, "Not found / not
  checked")" and a line that checker v4 checked section 15 (docs/09).

**15.Z** PARTLY RIGHT (items 1 to 6, 7, 8, 9, 10 changed; a ranking is a judgement)
- **What I found:** each item read against its block. Item 1 named Jeeliz with no Jeeliz size
  evidence in 15.1 (r12b 2.4 is the only one: widget issue #27, answer "nop"); item 3's "browsers
  keep a separate copy" is Chrome's (r12b 5.28), Safari's problem is the 7-day deletion (5.29); item
  4's "every maker read here" was wider than the records; item 6's "every product" is the rig's
  products (row 8.43); item 8's "visible on every turn" not shown; item 2 repeated the 15.5
  misreading; "the leader" in items 1, 2, 3, 5, 9, 10; item 7 states r11's judgement as fact.
- **Change made:** item 1 "even at the leader" -> "even at Fittingbox", "the free tracker's own
  scale is the same for every face. Hit by Fittingbox, Warby Parker, Jeeliz and forum developers."
  -> "... was the same for every face (its team, 2021). Recorded by Fittingbox and forum developers
  and named in a Warby Parker patent; Jeeliz's free widget could not measure pupil distance (r12b
  2.4)."; item 2 "the leader sells shadows ... called making see-through frames fast" -> "Fittingbox
  sells shadows ... called making its layered-frame drawing fast"; item 3 "the leader worked on it
  ...; browsers keep a separate copy per shop" -> "Fittingbox worked on it ...; Chrome keeps a
  separate copy per shop and Safari deletes stored files after seven days without a visit"; item 4
  "every maker read here (Fittingbox, Banuba, Auglio, Snap)" -> "Fittingbox, Banuba, Auglio and
  Snap (r12a section 7, 10.5, 12.2, 12.3)"; item 5 "weeks per batch at the leader" -> "about 3 weeks
  per batch at Fittingbox (its own figure)"; item 6 "slipped in every product" -> "slipped in every
  product measured on the rig (row 8.43)"; item 7 "is the one problem that truly needs time" -> "is,
  in r11's judgement, the one problem ..."; item 8 "Open and visible on every turn, but a stand-in
  head already gives a usable result at Snap and (paid) at Fittingbox" -> "Open: arms can flip into
  view on a turn (r12b 1.11), and in our test they stopped short of the ear or lay over it (row
  8.22, judged by eye); Snap's template hides them behind an invisible head shape and Fittingbox
  sells paid "Premium Positioning" of the arms, by their own pages"; item 9 "the leader's recorded
  work" -> "Fittingbox's recorded work"; item 10 "The leader's most-fixed feature" -> "Fittingbox's
  most-fixed feature (12 of its 13 entries say "fix", the most of any group by a rough keyword
  count)".

## Final totals

- **Numbered statements (37):** CONFIRMED 3 (13.2, 13.3, 14.2); PARTLY RIGHT 32 (13.4 to 13.14,
  14.1, 14.3 to 14.7, 14.9 to 14.12, 15.1 to 15.11); WRONG 1 (14.8: "one read as an abstract only",
  both were); OVERSTATED 0; UNSUPPORTED 0; NOT CHECKABLE NOW 1 (13.1: search-result text, no saved
  copy). Inside the PARTLY RIGHT ones, one plain error was corrected: 15.6 "From May 2024" is
  January 2024.
- **Unnumbered parts (3):** the opening sentence of section 15 OVERSTATED (corrected); "What this
  section did not answer" CONFIRMED (two lines added); 15.Z PARTLY RIGHT (nine of ten items
  reworded). The introductions of sections 13 and 14 were updated to say that checker v4 has now
  checked them.
- **The most common fault:** a limit dropped in a short sentence (one run, back light, rendered
  head, search summary, abstract only, two of four set-ups), and Fittingbox's own claim "the
  leader" used as a fact. No statement was found to rest on nothing.
- **Read back after the edits (12:12:38, script `scripts/checker/check_v4_edits.py`):** 58 old
  wordings searched in docs/07: none left in the text, except four that appear only inside the new
  Checked lines, quoted as the words that were changed; 11 new wordings searched: all present; 37 of
  37 Checked lines in sections 13 to 15 carry checker v4's verdict; no "checker v4" note outside
  sections 13 to 15; no table lines in sections 13 to 15.

## Not checked

- 13.1 (Wikipedia, arXiv survey) and the CT quote in 13.2: search-result text, no saved copy; the
  Zenni quotes in 13.6: no saved copy. Not fetched again (no saved copy to read; time).
- 14.6: the Waltemate figures (search summary only; the PDF copy came out damaged). 14.10: the law
  wording is search-result text (the state sites did not open); no patent's claims were read.
- Section 15, read only in the research files, not in their saved pages: r12b 1.17, 5.2, 5.12,
  5.21, 5.22, 5.28, 5.29, 5.36, 6.1, 6.5, 6.6, 6.8, 6.12, 7.5; r12a 11.3. Sources of design lines
  only, not re-opened: r12b 1.5, 1.14, 2.8, 3.3; r12a 2.5 checked only for its quote, 6.5 only for
  "graphic artists team". The rows behind row 8.43 (8.26, 8.33 to 8.37) were not re-opened.
- How the work was split: the quotes that the Checked lines of 15.1 to 15.11 call "found in the
  saved copies" were found by the two helper agents; checker v4 itself re-read only the points that
  led to the larger changes (marked "re-read by checker v4" above): Fittingbox release notes line
  143 and the changelog grouping (run once), MediaPipe #6393 lines 118 to 232, #4759 line 305,
  #5944 line 183, Snap template line 121, Fittingbox talk lines 53 to 56, the browser-inference
  paper lines 112, 151, 2059, row 4.17, r12a lines 89 and 559 to 560, r12b 2.4 and 6.9, the Niantic
  page lines 2, 9, 11, row 4.3.
- Nothing was run or tested: whether today's MediaPipe Face Landmarker still uses one face size,
  whether #4759 is fixed, whether the iOS 1.2.3 fix works. Each needs a run.
- 15.Z's order of ranking is a judgement and cannot be checked; only each item's facts were.
- The research files r10, r11, r12a, r12b and r13a to r13d were checked only where the report
  carries them, not line by line. Section 16 (sources) was not touched (outside the brief).
- D: was only read (the NEXA files in 14.7); nothing on D: was created or changed. Chrome was not
  started.

FINISHED 12:13:18 (the file's save time; clock read at 12:12:59 before writing this block and at
12:13:21 after saving)

## Round 2: checker v5, statements 13.15 to 13.21 and 14.13 to 14.15

Started 2026-12-11 14:18:43 (clock). Checker v5, an AI agent that did not write the report, the
research files r15, r16, r17, or the test results they rest on.

What is checked: statements 13.15 to 13.21 (section 13b, from `docs/research/r16-4d-open-questions.md`)
and 14.13, 14.14, 14.15 (from `docs/research/r15-test-hand-over-eyes.md`,
`docs/research/r17-prototype-hand-gesture-glasses.md`, and the results in `results/rig/hand/` and
`results/proto/gesture-tryon/`) of `docs/07-LIVE-3D-GLASSES-TRY-ON-RESEARCH-REPORT.md`.

How: the same standard and verdicts as checker v4 above. For each statement: the cited evidence
found in the research file and in the saved copy or result file (file, line, number); key numbers
recomputed from the result files by a script where possible; limits kept in the sentence; the
Checked line true. Edits only inside these ten statements, as the brief says; the section 13b
introduction, which still says these statements were not checked, is outside the brief and is
listed under "Not done" at the end.

Blocks below, one per statement, each saved as soon as the statement was finished.

**13.15** PARTLY RIGHT
- **What I found:** `work/pages/api.github.com/mediapipe-face_landmarks_detector_graph.cc.txt` lines
  162, 165, 168: the three One Euro settings, word for word. `mediapipe-face_landmarker_graph.cc.txt`
  lines 462 to 473: smoothing only when `num_faces() == 1`, set from `use_stream_mode()`; error
  text "Currently face landmarks smoothing only support a single face". The words "video mode" are
  not in the code; r16 8.1 says which web modes count as stream mode "was not checked line by line
  (JUDGEMENT: video and live modes)". `work/pages/github.com/gh-mediapipe-6393.txt` line 223 (a
  maintainer, 16 Nov 2026, about iOS 1.2.3): "That path turns on stream mode for VIDEO and
  LIVE_STREAM, so landmark smoothing and tracking now run"; line 224: on one iPhone 12, 150
  frames, "landmarks move about 35% less between frames"; line 225: "1.2.3 is available via SPM,
  not CocoaPods". Lines 118 (iPad) and 140 (iPhone 12): two developers, not one. The statement said
  "How much shaking it removes: no measured number found", while a saved copy already in the
  project has the maintainer's 35% (a movement number, not a pure jitter number).
- **Change made:** heading "smooths its points over time in video mode, with the "One Euro" filter,
  for a single face" -> "smooths its points over time with the "One Euro" filter, for a single
  face, when it runs on video ("stream mode")"; evidence adds the single-face and stream-mode rule
  (code lines 462 to 473), "That stream mode means the VIDEO and LIVE_STREAM modes is a MediaPipe
  maintainer's wording about iOS 1.2.3; r16 did not check the web modes line by line", and the
  maintainer's "landmarks move about 35% less between frames" (one iPhone 12, 150 pictures; does
  not separate shaking from real movement, checker's reading); "a developer reported that Google's
  iPhone library did not smooth at all; a MediaPipe maintainer says that is fixed in iOS version
  1.2.3 (16 Nov 2026)" -> "two developers reported (2026) that Google's iPhone and iPad library gave
  in video mode the same points as for single photos, so no smoothing ran; on 16 Nov 2026 a
  MediaPipe maintainer replied "This is fixed in MediaPipe Tasks iOS 1.2.3" (Swift Package Manager
  only, not CocoaPods; not tested by us)"; Source adds the second code file and the issue copy with
  lines; Checked line.

**13.16** PARTLY RIGHT (small)
- **What I found:** `evidence/sources/google-mediapipe-face-mesh-v2-model-card.pdf.txt` (13,011
  bytes, 379 lines): lines 365 to 368 "Facial landmarks are 2D (x, y) or 3D (x, y, z) coordinate
  locations of facial features, such as lips or eyes corners, ..." (a definition with examples,
  page 7 of the card); line 21 "Image of cropped face with 25% margin"; lines 85 to 86 "looking
  away from the camera (more than 80°)"; line 241 "Southern Asia 2.97 0.78 3.49 0.99"; line 252
  "Total for all regions 2.62 1.03 3.24 1.29" (first two columns are tracking mode, last two
  reacquisition, lines 222 to 226; the unit is error over eye distance, lines 171 to 188). Script
  count (PowerShell Select-String, word "ear" or "ears"): 0 hits in the card text, 0 in
  `work/pages/ai.google.dev/mediapipe-face-landmarker-guide.txt`. The heading's "so ... needs
  something of our own" is r16 6.1's JUDGEMENT, unlabelled; "defines the points as" read a list of
  examples as a full list; the region errors had no mode.
- **Change made:** heading adds "(the second half is JUDGEMENT, r16 6.1)"; "the model card defines
  the points as "lips or eyes ... forehead"" -> "the model card's definition of face points gives
  examples: "such as lips or eyes ... forehead"; the word "ear" or "ears" does not occur in the card
  or in the saved Face Landmarker guide"; "is not meant for heads turned past 80 degrees" -> "is
  "not suitable" for faces "looking away from the camera (more than 80°)""; "Its error by region:
  South Asia 2.97% ..., all regions 2.62%" -> "Its error by region, in tracking mode: ... (on the
  first picture: 3.49% and 3.24%)"; Source adds line numbers; Checked line ("the region errors not
  checked" is now checked).

**13.17** PARTLY RIGHT
- **What I found:** `work/pages/arxiv.org/deng2019-image-set-pdf.pdf.txt` line 666 "Table 5.
  Multi-image reconstruction errors on MICC rendered images", line 668 "Shape error mean 1.97
  ±0.70", line 669 "Shape averaging 1.78 ±0.59", line 677 "Our S4: Elementwise Aggr. with cj
  1.67±0.54", line 682 "20 poses for each of the 53 subjects"; line 503 shows "(mm)" for Table 1,
  Table 5 has no unit (r16 7.1 says so; the report dropped it). Saved repo records: both Deng
  repositories `"spdx_id":"MIT"`; README line 113 "Basel Face Model 2009 (BFM09)". RealDenseFace:
  `huggingface.co/realdenseface-model-README.md` line 2 "license: mit", line 36 "`flame2023.pkl`
  must be obtained separately ... under its license"; `realdenseface-ava256-dataset-README.md` line
  2 "license: cc-by-nc-4.0"; `arxiv.org/realdenseface-arxiv-html.txt` line 154 "AVA-256 [26], NPHM
  [14], and FaceScape [46]", line 58 "84 FPS on an RTX 4090 GPU"; `api.github.com/realdenseface-readme.md`
  lines 44 to 45 "An NVIDIA GPU and a CUDA toolkit"; `flame.is.tue.mpg.de/flame-model-license.txt`
  line 15 the non-commercial licence covers "FLAME 2023", lines 51 to 52 "Commercial licensing
  opportunities ... please send email". r16 3.3: "NPHM's licence: not checked by me", but the
  report listed NPHM among "non-commercial data".
- **Change made:** heading "nothing found does it" -> "nothing found by us does it"; "tested on
  rendered pictures (20 head angles each of 53 people)" -> "tested on rendered pictures of 3D scans
  (20 head angles each of 53 people), a still face, not real webcam video. (Table 5 does not repeat
  the unit; mm is the unit of the paper's other tables: r16's reading.)"; "it needs the
  non-commercial `flame2023.pkl`, was trained on non-commercial data (AVA-256 "cc-by-nc-4.0", NPHM,
  FaceScape), and runs only on an NVIDIA card" -> "it needs `flame2023.pkl`, whose free licence
  forbids company use (a commercial licence can be asked for from the FLAME team); it was trained
  on three studio datasets, of which AVA-256 ("cc-by-nc-4.0") and FaceScape forbid company use and
  NPHM's licence was not checked; and as published it needs an NVIDIA card (...; no laptop or phone
  speed given)"; Source adds the saved copies with lines; Checked line.

**13.18** PARTLY RIGHT (small)
- **What I found:** `work/pages/lup.lub.lu.se/lund-slippage-head-worn-glasses-2026.txt` (5,439
  bytes) line 30: "two eye trackers and two smart glasses ... thirty-five participants performed ten
  tasks. Across tasks, average slippage ranged between 0.26–4.05 mm and 0.10–1.81 deg. Slippage
  differed between tasks, but not headsets"; line 57 "2026-06-01"; line 84 DOI; line 100 authors.
  The page is a library record with the abstract; r16 1.1 labels it "PAPER (abstract only)" and says
  which task gave 4.05 mm is not read. The report dropped "abstract only"; r16 1.3 says "three
  searches", "not found by me", the report said "no measured study found".
- **Change made:** "(Niehorster et al., ...): "average slippage ranged ..."" -> "(...), read as an
  abstract only: "Across tasks, average slippage ranged ...""; "Whether smiling was one of the
  tasks: not read" -> "Which task gave which number, and whether smiling was one of the tasks: not
  read (the full paper did not open)"; "no measured study found" -> "no measured study found by us
  (three searches)"; Source adds r16 1.1, 1.3; Checked line.

**13.19** PARTLY RIGHT (small)
- **What I found:** `work/pages/avesis.omu.edu.tr/farkas-2005-international-facial-anthropometry.txt`
  line 40 (the abstract): "1470 healthy subjects", "very or extremely significantly wide in both
  sexes of Asian and Black ethnic groups", and also "conducted by investigators working separately
  across the world and with small samples of the population, is clearly preliminary in nature and
  extent" (dropped). r16 2.1 labels it "abstract only; tables not read". Indian study
  `pmc10230005-...txt`: line 89 "455 normal Indian adults" by "non-probability convenient sampling";
  line 132 "Seventy-two percent ... from South India"; line 133 "All distances are in mm"; line 151
  "15.6±2.2" (nose width "Measured at the demarcation of nasal root", line 102); line 157
  "29.4±2.7"; lines 115 to 118 and 162 to 165: a "Crest Angle", listed under "Nose bridge", 37.9±5.0
  and 38.1±4.9 degrees (left out of r16 and the report); line 428 "should set low and inclined".
  r16 2.5: "five searches", "not found by me".
- **Change made:** heading "still not found" -> "still not found by us (five searches)"; "(Farkas)"
  -> "(Farkas; read as an abstract only, which calls the study "clearly preliminary" and its samples
  "small")"; "455 adults, 72% from South India" -> "455 adults, a convenience sample, 72% from South
  India"; "and frontal nose angle 29.4 ± 2.7 degrees and says" -> "frontal nose angle 29.4 ± 2.7
  degrees and a nose-bridge "crest angle" of about 38 ± 5 degrees, no bridge height, and says"; "not
  found" -> "not found by us"; Source adds saved copies with lines; Checked line.

**13.20** PARTLY RIGHT
- **What I found:** `work/pages/flame.is.tue.mpg.de/flame-home.txt` line 27 "Released FLAME 2023
  Open Model with the Open Source License (CC-BY-4.0); previous versions are only available for
  non-commercial research purposes", line 28 "revised eye region (FLAME2023)", line 26 the
  conversion code; `work/pages/arxiv.org/flinch-arxiv-html.txt` line 709 "FLAME Open is the open
  release of FLAME 2023" (a paper's words, not FLAME's), line 240 "all 100 expression components
  plus jaw (103 parameters)". r16 5.2: eyeballs "not found by me", the answer "is in the file
  itself" (r16's judgement; the report said "can only be seen by downloading it").
  `work/pages/api.github.com/smirk-quick_install.sh` line 6 "# Download FLAME2020", line 38
  "# Download EMOCA for expression loss", line 39 "the Emotion Recognition from EMOCA which is used
  from SMIRK for expression loss", line 50 the ResNet50 download: the EMOCA network is for the
  training loss, so "its ready model depends on ... an EMOCA network" was loose. `smirk-readme.md`
  line 66 training data "LRS3, MEAD, CelebA, and FFHQ" (licences not read, r16 5.3).
  `flame-data-license-d3dfacs.txt` lines 15 to 24: "the registered D3DFACS data", "non-commercial
  scientific research"; r16 4.1: the original release's own terms "not found by me".
  `nersemble-data-readme.md` line 28 the request form; `nersemble-data-repo.json` `"license":null`.
- **Change made:** "FLAME 2023 Open is "the open release of FLAME 2023" (with a "revised eye region";
  FLAME 2023 has 100 expression components plus the jaw)" -> "... (a 2026 paper's words, FLINCH;
  FLAME's own page: "Released FLAME 2023 Open Model ... (CC-BY-4.0)"); FLAME 2023 is the version with
  a "revised eye region" and has 100 expression components plus the jaw (FLINCH)"; "whether the Open
  file keeps the eyeballs can only be seen by downloading it, which needs an account" -> "Whether the
  Open file keeps the eyeballs, and its number of expression components, are not stated on any page
  read by us; the file needs a FLAME account to download, and was not downloaded"; "its ready model
  depends on non-commercial parts (FLAME2020, an EMOCA network)" -> "its install script downloads
  FLAME 2020 (non-commercial; the ready model's output is FLAME 2020 values) and an EMOCA network,
  non-commercial, "used from SMIRK for expression loss" in training; the licences of its training
  data (...) were not read"; "D3DFACS is "non-commercial scientific research" only" -> "D3DFACS, in
  the form handed out by the FLAME team, is ... (the original authors' own terms were not found)";
  NeRSemble adds "and its data repository gives no licence"; Source adds saved copies; Checked line.
  Note: "the ready model's output is FLAME 2020 values" rests on the install script fetching FLAME
  2020 for the demo and on r16 5.4 ("SMIRK is built for FLAME 2020"); SMIRK's code was not read.

**13.21** PARTLY RIGHT
- **What I found:** r16 "What is still open on 4D after this", items 1 to 10, against the report's
  list. Dropped from the report: item 1's per-task slip numbers; item 2's nose-pad pressure; item 4's
  licences (original D3DFACS release, NPHM, BFM09, DINOv3, LRS3, MEAD, CelebA, FFHQ); item 5's
  expression count of the Open file; item 7 (no try-on maker names its smoothing); item 9 (r11's
  open items not taken up). "A measured jitter reduction for face points" stands, but a saved copy
  holds a maintainer's movement number (13.15 above). "These rig tests are planned after the
  hand-over-eyes test": Grep over all .md files for that wording finds only this sentence (no
  written plan); the hand-over-eyes test ended 13:14 (r15, 14.13); folders in `results/rig/`
  (listed at 14:23) hold no smiling-head, face-shape or smoothing test; the prototype runs in
  `results/proto/gesture-tryon/` (13:26 to 14:05) and r18 (running) came after the hand test.
- **Change made:** the "not found or not read" list widened to r16's items 1, 2, 4, 5, 7, 9 (as in
  the new text); "a measured jitter reduction for face points" -> "... (only a MediaPipe
  maintainer's "about 35% less" movement number on one iPhone, 13.15)"; "These rig tests are planned
  after the hand-over-eyes test, so that two timing tests do not run on the laptop at once" -> "The
  hand-over-eyes test ended at 13:14 (14.13); at 14:23 (clock) no result of these 4D rig tests
  existed in `results/`. That they wait so that two timing tests do not run on the laptop at once
  is the lead's plan; no written plan for them was found by checker v5"; Source adds "items 1 to
  10"; Checked line.

**Totals after section 13b (clock read 14:23:36 before the 13.21 edit):** 7 statements: CONFIRMED
0, PARTLY RIGHT 7 (13.15, 13.17, 13.20, 13.21; small: 13.16, 13.18, 13.19); OVERSTATED 0 alone,
WRONG 0, UNSUPPORTED 0, NOT CHECKABLE NOW 0.

**14.13** PARTLY RIGHT (small)
- **What I found:** new script `scripts/checker/v5_hand_summaries.py` read the 9 product runs'
  `summary.json` in `results/rig/hand/` (not the fit-from-28 copy, not the controls): all 9
  `valid_run` true; judged events Fittingbox 6 + 6 + 6 + 3 = 21, Auglio 5, ShopAR 6, Jeeliz 6, Warby
  Parker 8, TryLive 9: total 55. On-hand share ranges: Fittingbox 68.4 to 75.2%, Auglio 85.8 to
  96.0, ShopAR 58.8 to 77.1, Jeeliz 36.7 to 71.3, Warby Parker 70.2 to 74.4, TryLive 53.47 to 85.1
  (the report's "54" should round to 53). Back frames: Fittingbox 0 to 2, Auglio 0 to 2, Warby 0 to
  1, ShopAR 0, Jeeliz 19, 2, 35, 55, 0, 4 (3 fail), TryLive 0 to 9 (two at 9). (c) fails: ShopAR 6
  of 6, Jeeliz 6 of 6, TryLive 7 of 9, others 0. Machine CPU medians 41.5 to 87.6. Every (b) FAIL.
  `results/rig/hand/control/check_hand_controls-1229.txt` line 31 "30 of 30 checks passed". r15:
  "Started ... 11:47 (clock)", limits "written 12:06, before any run" (sections 3 to 5), "FINISHED
  13:14". Sheets opened by checker v5: `fittingbox/H-front-2/sheet.png` (the black frame drawn over
  the fingers, marked red, in every cover picture of the 4 events shown; whole on the eyes from the
  leave frame: the lead's 13:15 reading is right); `shopar/H-front-1/sheet.png` (smaller and lower
  at f256, tilted and higher at f495, not drawn at f735; back at the leave frame);
  `jeeliz/H-front-1/sheet.png` (frame slides down onto the nose under the fingers; at the leave
  frame on the nose and mouth; then white arcs of its face search). Not opened by checker v5:
  Auglio, Warby Parker, TryLive sheets (r15 says it opened them). Limits in r15 that the statement
  dropped: "only each public demo's default frame and settings ... Whether a product has a
  hand-occlusion option that its demo does not switch on was not checked"; the hand "comes from one
  side, covers both eyes for about 1 s with the fingers together"; the turning-head video only on
  Fittingbox; TryLive's "two events at exactly 9 frames could pass or fail with another load"
  (9.3); Jeeliz's wrong-place count "includes that search animation" (8.11).
- **Change made:** "run 11:46 to 13:14" -> "run 11:47 to 13:14"; heading "when a hand covers the
  eyes; all six draw it over the hand" -> "when a rendered hand covers the eyes of the rendered head;
  all six draw it over the hand (each public demo with its default frame and settings)"; "even when
  turning" -> "also in its one turning-head run (head turned 10 to 11 degrees)"; Jeeliz "(b) FAIL 37
  to 71%; (c) FAIL" -> "(b) FAIL 37 to 71% (its frame slides down onto the nose, partly over the
  fingers); (c) FAIL (its count also holds Jeeliz's face-search drawing; on the glasses alone (c)
  fails in the 4 events shown in its sheet)"; TryLive "(a) PASS at the limit; (b) FAIL 54 to 85%"
  -> "(a) PASS, two events exactly at the 9-frame limit while it showed only about 7.5 pictures a
  second, so another load could change it; (b) FAIL 53 to 85%"; "machine load 41 to 88%" -> "41.5 to
  87.6%"; "a rendered, untextured hand; one run per product except Fittingbox" -> "a rendered,
  untextured hand in one pose (fingers together, from one side, both eyes, about 1 s), one rendered
  head, front light; one run per product except Fittingbox, and the turning head only on Fittingbox;
  whether a product has a hand option its demo does not switch on was not checked"; Checked line.

**14.14** WRONG (one number), corrected
- **What I found:** the statement said keeping the glasses in place under a hand "is already done
  by four of the six (14.13 (a), (c))". From the summaries (14.13 above): (a) passes for 5 products
  (all but Jeeliz), (c) for 3 (Fittingbox, Auglio, Warby Parker); both (a) and (c): 3 of 6. r15 A.8
  names the same three. Snap: 14.2 says "only inside Snapchat or Snap's kit" (COMPANY, Snap's
  template page, line 122 of the saved copy); 14.14 said "only inside Snapchat" and "Snap does it"
  as a fact, though nobody here tested it.
- **Change made:** "keeping the glasses in place under a hand is already done by four of the six
  (14.13 (a), (c))" -> "keeping the glasses in place under a hand (passing both (a) and (c)) is
  already done by three of the six: Fittingbox, Auglio and Warby Parker (14.13)"; "is done by none
  of the six on the web (Snap does it, but only inside Snapchat: 14.2)" -> "is done by none of the
  six web demos in their default settings (Snap's eyewear template says it has a "Hand Occluder",
  but only inside Snapchat or Snap's kit; by its own page, not tested by us: 14.2)"; "better than all
  six" -> "better than all six tested"; Source adds r15 A.8; Checked line.

**14.15** WRONG (one count) and OVERSTATED (small), corrected
- **What I found:** new script `scripts/checker/v5_proto_summaries.py` read all 18 runs'
  `summary.json` in `results/proto/gesture-tryon/` (all VALID). V2-P1: grabs 5, put back 5, false 0;
  sync 5.08 / 8.23 / max 54.04 px; as share of eye distance 0.073 (so the eye distance is about 70
  px); lag -0.125 frame; capture to drawn 45.7 / 70.4 ms; 23.43 pictures a second; face 16.2 ms, hand
  13.4 ms; picture delay 1 frame median. Head facing the camera without slowdown (P1, N1, C1, V2-N1,
  V2-P1, V2a-N1): 5/5 and 5/5 in all six. Speed without slowdown, early runs: 20.3 to 24.4 a second,
  face 15.2 to 16.7 ms, hand 13.1 to 14.5 ms; later runs (V2-R2-hold0, pairB-off, pairB-on): 12.85 to
  13.88 a second, face 36.5 to 39.0 ms. 4x slowdown: S4 12.36, V2-S4 6.59, V2-S4-early0 7.04,
  V2-S4-v1way 5.51 (GPU), C4 4.65 (processor): every one fails L8 ("L8 slowed 4x: >= 15 pictures/s:
  FAIL"). r17 8.9: "L1 PASS, L2 FAIL, L3 FAIL, L4 PASS, L5 PASS, L6 PASS, L7 FAIL, L8 FAIL": four
  of eight fail; the report said "fails 3 of its 8" (r17's own short answer groups L7 and L8 as
  "speed"). Turned head: R1 0/5, V2-R1 0/5 (design case), V2-R2 3/5 (judged); V2-R2-hold0 5/5,
  V2-R2-pairB-off 5/5, V2-R2-pairB-on 3/5 (r17 8.6: "the difference is which pictures happened to be
  worked", its judgement). Touch: T1 0 false, V2-T1 1 false. "Camera to screen": `analyze_gesture_run.py`
  line 109 takes `done_at - cap`; in `app.js` line 509 `cap` is the frame's `captureTime` and
  `done_at` is taken at line 498, right after `renderer.render(...)`: the end of the page's drawing,
  not the screen. r17 10.2 "Not tested at all" also lists "another browser" and "a cheap PC". Sheet
  `results/proto/gesture-tryon/V2-P1/sheet.png` opened by checker v5: a thick black rectangular
  frame ("block-shaped" fits); events 1 and 3: on the face, the ready ring, held by the pinch and
  taken away from the face, brought back, RETURNING, on the face; the red ring (drawn grab point) on
  the green cross (true pinch). The lead's reading is right.
- **Change made:** heading "when the head faces the camera; it fails 3 of its 8 pass limits (speed,
  head turned 15 degrees, one false take-off)" -> "when the rendered head faces the camera; it fails
  4 of its 8 pass limits (speed at normal and at Chrome's 4x slowdown, head turned 15 degrees, one
  false take-off)"; "in every normal-speed run" -> "in every run without slowdown (six runs)"; "camera
  to screen 45.7 ms median, 70.4 ms for 9 pictures in 10 (run V2-P1)" -> "from the camera picture's
  capture to the end of the page's drawing 45.7 ms median, 70.4 ms for 9 pictures in 10 (run V2-P1;
  Chrome's fake camera; the screen's own delay not included; in screenshots the page's picture was
  1 frame (median) behind a plain video of the same camera)"; speed adds "and 13 to 14 a second in
  runs later in the session (cause not found); with Chrome's 4x slowdown 5.5 to 12.4 a second with
  the trackers on the graphics chip (which the slowdown does not slow) and 4.7 on the processor,
  against the limit of 15"; turned head adds "(another, the judged run)" and "the same second video
  gave 5 of 5 in two later runs with one rule change off and 3 of 5 in one with it on (r17 judges the
  difference as chance, which pictures got worked)"; "reads" -> "read"; "Not yet tried ... on a phone,
  or in dim light" -> "... on a phone, in another browser, or in dim light"; Source adds r17
  sections and every run's summary.json; Checked line.

**The Checked lines replaced (old words, kept here so the lead's own checks stay on record):**
- 13.15: "the three settings read by the lead in the saved copy (about 12:13)"
- 13.16: "the "lips or eyes corners ... forehead" words read by the lead in the extracted text (about
  12:14); the region errors not checked"
- 13.17, 13.19, 13.20: "not checked by a checker or the lead"
- 13.18: ""0.26–4.05" found by the lead in the saved copy (about 12:14); the rest not checked"
- 13.21: "a list of open items; not checkable"
- 14.13: "the lead opened Fittingbox's sheet `results/rig/hand/fittingbox/H-front-2/sheet.png`
  (13:15): the frame is drawn over the hand in every covered picture and is back in place at once;
  not yet checked by a separate checker"
- 14.14: "a judgement; not checkable"
- 14.15: "the lead opened V2-P1's sheet (13:56: the glasses come off with the hand and go back on,
  twice in the sheet) and read its summary.json (grab and put-back 5 of 5; 5.08 / 8.23 / 54.04 px;
  capture to drawn 45.7 / 70.4 ms); not yet checked by a separate checker"

## Round 2 totals (checker v5)

- **Statements (10):** CONFIRMED 0; PARTLY RIGHT 8 (13.15, 13.17, 13.20, 13.21; small: 13.16,
  13.18, 13.19, 14.13); WRONG 2 (14.14: "four of the six" keep the glasses in place, it is three;
  14.15: "fails 3 of its 8 pass limits", it is 4, and "camera to screen" OVERSTATED, small);
  OVERSTATED 0 alone; UNSUPPORTED 0; NOT CHECKABLE NOW 0. Every one was corrected in docs/07, and
  all 10 Checked lines now carry checker v5's verdict (counted by script at 14:28:38: 10).
- **Numbers recomputed:** 14.13 from the 9 product runs' summary.json (55 judged events, every
  share range, back-frame count and (c) count; one rounding slip, TryLive 53.47% written "54");
  14.15 from all 18 prototype runs' summary.json (V2-P1's 5 of 5, 5.08 / 8.23 / 54.04 px, 45.7 /
  70.4 ms all right; L8 failing in every slowed run). Scripts: `scripts/checker/v5_hand_summaries.py`,
  `scripts/checker/v5_proto_summaries.py`.
- **Pictures opened by checker v5:** `results/rig/hand/fittingbox/H-front-2/sheet.png`,
  `results/rig/hand/shopar/H-front-1/sheet.png`, `results/rig/hand/jeeliz/H-front-1/sheet.png`,
  `results/proto/gesture-tryon/V2-P1/sheet.png`. Each matches the words of r15 / r17 and the lead.
- **The faults, as in round 1:** limits dropped in short sentences ("abstract only", "tracking
  mode", default demo settings, one hand pose, turning head only on Fittingbox, later-session
  speed, run-to-run spread); a licence not checked listed as non-commercial (NPHM in 13.17); a
  research judgement stated as fact (13.16's heading, 13.20's "can only be seen by downloading");
  Snap's own claim stated as fact ("Snap does it", 14.14); two counts wrong (14.14, 14.15); a
  number in a saved copy missed (the maintainer's "35% less", 13.15, 13.21); a measure named
  stronger than it is ("camera to screen"); a start time copied as 11:46 where r15's clock says
  11:47; a plan sentence left stale after the test it waited for had ended (13.21).
- **Read back after the edits:** the old wordings ("3 of its 8", "four of the six", "camera to
  screen", "54 to 85", "41 to 88%", "run 11:46", "can only be seen by downloading", "non-commercial
  data (AVA", "only inside Snapchat:", "a developer reported that Google", "planned after the
  hand-over-eyes") searched in docs/07: none left except two quoted inside new Checked lines; no
  table lines between section 13b and section 15; one over-long line made by an edit was re-wrapped.

## Round 2: not done, not checked

- **Outside the brief, not edited:** the section 13b introduction (docs/07 line 3157) still says
  "These statements were NOT checked by a separate checker"; it should now name checker v5 (for
  the lead to change). r17's short answer (line 23) and `docs/research/r18-prototype-v3.md` line 8
  say the prototype "FAILS three of the limits", counting speed (L7, L8) as one; the research files
  were not edited.
- **Not opened:** the hand-test sheets of Auglio, Warby Parker and Acep TryLive, and Fittingbox
  H-front-1r, H-front-3, H-turn-1 (r15 says it opened Auglio, Warby, TryLive, H-front-1r and
  H-turn-1); the prototype sheets other than V2-P1 (R1, V2-R2, the slowed runs); `frames.csv` and
  `page-log.json` were not read row by row (the figures come from `summary.json`, made from them by
  r15's and r17's scripts, which were not re-run).
- **Not checked in a saved copy:** the Hong Kong nose study and the GlassesUSA quotes (r16 2.3, 2.4,
  search summaries; not in the report); whether MediaPipe's web library turns on stream mode in
  VIDEO mode (only the iOS maintainer's words and a developer's web measurement, #6393 line 140);
  that SMIRK's ready model outputs FLAME 2020 values (rests on r16 5.4 and the install script;
  SMIRK's code not read); the licences r16 lists as unread (NPHM, BFM09, DINOv3, LRS3, MEAD,
  CelebA, FFHQ, the original D3DFACS).
- **Not run:** nothing was run in Chrome or on the rig (agent r18 was running timing tests); no
  test was repeated; only result files, saved pages and code were read. Nothing on D: was opened
  or changed.

FINISHED 14:29 (clock read 14:29:10 before writing this block)

## Round 3: checker v6, the one-page summary

Started 2026-12-11 14:47:15 (clock). Checker v6, an AI agent that did not write the summary.

What is checked: every sentence of "## Summary: the whole R&D on one page" (S.1 to S.8) at the top
of `docs/07-LIVE-3D-GLASSES-TRY-ON-RESEARCH-REPORT.md`, written by the lead at about 14:45.

How: each cited statement's current text (after checkers v3, v4, v5) was pulled out of docs/07 by
`scripts/checker/v6_extract.py` (heading, evidence and Checked line, no source) into
`work/checker-v6-statements.txt`, and each summary sentence was compared with it: does the statement
say this, at the same strength; are its limits kept; is a judgement marked; is every number the
statement's current number; could an investor read it as a claim we cannot support. Also checked
against `memory/mistakes-made-in-the-first-discussion.md` 20, 27, 28: the summary must keep limits,
cover 4D, natural hand interaction (not a pinch) and the timing numbers. Edits only inside the
summary section. Research files and saved copies were not re-opened: the statements' own text,
as corrected by the earlier checkers, is the standard here.

**Introduction** ("Every line below points to ...") CONFIRMED
- **What I found:** every line does cite numbered statements; "whether a separate checker confirmed
  it" is true as worded (some are not checked, e.g. 14.16 "the owner's words", 8.54's 27 MB "not
  separately checked"). "Nothing of our own product is built yet, except one early prototype" matches
  14.15, 14.16.
- **Change made:** none.

**S.1, first bullet (the problem)** OVERSTATED
- **What I found:** "Shoppers do not trust live glasses try-on today" is in no cited statement: 2.1
  is two app reviews about wrong size, not a measure of trust. "The frame's size is usually a
  default" generalizes: 2.3 is Fittingbox only, 2.2 one retailer. 2.2 was cited for "shoppers
  complain", but 2.2 is a retailer ("Choosing 'Try without PD' ... won't show an accurate
  representation of the size"), not a shopper. 2.9 keeps a limit the summary dropped: "Fittingbox
  sells cast shadows only 'for Premium Experience licenses', so its demo may not show them". 8.54:
  "3.4 to 4.9 s after "I agree"" ("after I agree" dropped). 4.15: "two shakes a second". 14.13: "each
  public demo with its default frame and settings", a rendered hand, one run per product except
  Fittingbox (four); 14.14: "in their default settings".
- **Change made:** "Shoppers do not trust live glasses try-on today. The frame's size is usually a
  default, not measured" -> "Live glasses try-on today has clear weak points (JUDGEMENT from the
  statements cited). The size is often a default, not measured"; "and shoppers complain the frame
  looks the wrong size (2.1, 2.2)" -> "a retailer says its try-on shows no true size unless the
  shopper types a pupil distance (2.2); shoppers complain the frame looks the wrong size (2.1)";
  "(2.9, 8.22; judged by eye)" -> "(2.9, 8.22; judged by eye, free demos only; Fittingbox sells
  shadows in a paid licence)"; "Start-up is slow: Fittingbox needs 3.4 to 4.9 s and 14.9 MB" ->
  "Start-up: Fittingbox needs 3.4 to 4.9 s after "I agree" and 14.9 MB"; "on a fast head shake" ->
  "on a fast shake of two shakes a second"; "When a hand covers the eyes, all six products tested
  draw the frame over the fingers (14.13)" -> "When a rendered hand covers the eyes, all six products
  tested draw the frame over the fingers, in their default demo settings (14.13)"; "All measured on
  one laptop with a rendered test head." -> "... with a rendered test head, one to four runs each."

**S.1, second bullet (sellers)** PARTLY RIGHT
- **What I found:** 2.12 rests on two vendors (LessLens "$39 each"; Auglio "remain Auglio
  property"), so "they pay per 3D frame" said of all sellers is broader than the evidence. 2.13 is
  one vendor's words (Fynd: "The real work is in building the 3D catalogue"), stated as fact. 2.11
  and 2.10 match.
- **Change made:** "they pay per 3D frame and may not own the models (2.12); the 3D catalogue is the
  main work (2.13); their vendor can be bought by a rival seller (2.11)" -> "some vendors charge per
  3D frame and keep the 3D models (2.12); building the 3D catalogue is "the real work", in one
  vendor's words (2.13); a seller's try-on vendor can be bought by a rival seller, as Ditto was
  (2.11)".

**S.1, third bullet (not proven)** PARTLY RIGHT (small)
- **What I found:** 2.17: "One A/B test ... reported by the vendor"; one test, not "tests". 2.30:
  "what a seller would pay us is not known, because no seller was asked" matches.
- **Change made:** "(only vendor-reported tests: 2.17, 2.27)" -> "(the only A/B test found was
  reported by the vendor: 2.17, 2.27)".

**S.2, first bullet (what we are making)** PARTLY RIGHT (small)
- **What I found:** 1.1 to 1.4 are goals and 10.1 to 10.14 are targets marked "(judgement)"; the
  sentence said the product "is faster ... and measures true size" in the present tense.
- **Change made:** "that is faster, steadier, more real and measures true size" -> "that aims to be
  faster, steadier, more real and to measure true size"; "(goals 1.1 to 1.4; design 10.1 to 10.14)"
  -> "(goals 1.1 to 1.4; design targets 10.1 to 10.14; not built)".

**S.2, "Two additions nobody offers today" and the 4D point** OVERSTATED
- **What I found:** 13.14 (a), as corrected by checker v4: "so that the size should not jump (13.11;
  untested)"; the summary said "so the frame size stays the same every time". 13.11 and 13.14 are
  judgements, none of the three uses tested. "Nobody offers today" for 4D was cited to no "not found"
  statement; the ones that exist are 13.4 ("Not found by us: any try-on product, or paper, that
  simulates or shows the virtual frame moving on a face that is smiling or talking") and 13.17
  ("nothing found by us does it live on a phone with a licence a company may use"). No statement shows
  a search for a product that keeps a face shape across visits.
- **Change made:** "Two additions nobody offers today, as far as we found:" -> "Two additions we did
  not find on offer (searches, not proof):"; "so the frame size stays the same every time" -> "so the
  frame size should stay the same every time"; "(13.11, 13.14; untested by us; JUDGEMENT)" ->
  "(13.11, 13.14; JUDGEMENT; untested by us). Not found by us: a try-on that shows the frame on a
  smiling or talking face (13.4), or one that refines the face from many pictures live on a phone
  under a licence a company may use (13.17)."

**S.2, natural hand interaction** PARTLY RIGHT
- **What I found:** the idea is written in the owner's meaning, as 14.16 says (rule 28 kept). 14.1 is
  "Not found by us", and its Checked line says a search finding nothing is not proof; the summary
  said "No product found does this". 14.15: "tested on the rig with the rendered head and the free
  WebXR hand as the camera (no real person yet)"; "5 of 5 take-offs and 5 of 5 put-backs in every
  run without slowdown (six runs)"; fails 4 of 8 (speed, 4x slowdown, head turned 15 degrees, one
  false take-off). The summary dropped the rendered head and hand and "no real person yet".
- **Change made:** "No product found does this (14.1). Our first prototype recognises only one fixed
  pinch, a narrow version: with the head facing the camera it took the glasses off and put them back
  5 of 5 times, in sync with the hand; it fails 4 of its 8 limits (14.15)." -> "Not found by us in any
  product (14.1). Not built yet: our first prototype recognises only one fixed pinch, a narrow
  version. With a rendered head facing the camera and a rendered hand (no real person yet) it took
  the glasses off and put them back 5 of 5 times in each of the six runs without slowdown, in sync
  with the hand; it fails 4 of its 8 pass limits (speed, speed at 4x slowdown, head turned 15
  degrees, one false take-off) (14.15)."

**S.3, heading** PARTLY RIGHT
- **What I found:** "each point is a gap measured in others": the real look was judged by eye (2.9,
  8.22), seller ownership comes from vendors' terms (2.12), the A/B point from 2.17; not measured.
- **Change made:** "(JUDGEMENT: each point is a gap measured in others; ours is not built)" ->
  "(JUDGEMENT: each point is a gap found in others; ours is not built, so each point is a target)".

**S.3, 30 pictures a second** PARTLY RIGHT (small)
- **What I found:** 8.50 (Fittingbox 15) and 8.51 ("MEASURED (one run each)") match, but the limit
  "one run each" was dropped, and 10.15 says "beating Fittingbox on frame rate ... is not new".
- **Change made:** "six others already show about 30 (8.51)." -> "six others already show about 30
  (8.51, one run each), so this alone is not new (10.15)."

**S.3, never lose the glasses** OVERSTATED
- **What I found:** 10.3's target is "0% missing in the shake ... back within 0.3 s if the face is
  ever lost": not "never". 4.15: "Auglio, DeepAR ShopAR, Jeeliz and Warby Parker kept the glasses
  through the same shake"; 10.15: "not new". Read alone, the line looked like a unique lead.
- **Change made:** "Never lose the glasses on fast moves, where Fittingbox loses them for about 3 s
  (4.15, 10.3)." -> "No glasses lost in the fast shake (target, 10.3), where Fittingbox loses them
  for about 3 s; four others already keep them (4.15), so this alone is not new (10.15)."

**S.3, the same frame size** PARTLY RIGHT (small)
- **What I found:** 8.27: "92.8, 88.1 and 83.6 px in three sessions (about 10% apart)"; checker v4
  already changed "between sessions" to "across three sessions" in 13.11. 10.6's target: "within 2%".
- **Change made:** "The same frame size every visit, where Fittingbox's size changed about 10%
  between sessions on the same head (8.27, 10.6)." -> "The same frame size every visit (target:
  within 2%, 10.6), where Fittingbox's size changed about 10% across three sessions on the same test
  head (8.27)."

**S.3, fingers in front of the frame** PARTLY RIGHT (small)
- **What I found:** 14.14 (corrected by checker v5): "done by none of the six web demos in their
  default settings (Snap's eyewear template says it has a "Hand Occluder", but only inside Snapchat
  or Snap's kit; by its own page, not tested by us: 14.2)".
- **Change made:** "none of the six products tested does it (14.13, 14.14)." -> "none of the six
  products tested does it in its default demo settings (14.13, 14.14); Snap's page says its template
  does, only inside Snapchat or Snap's kit (14.2; not tested by us)."

**S.3, first glasses under 1.5 s and 5 MB** PARTLY RIGHT
- **What I found:** 10.1 and 8.54 give this as "Our target"; the line read like a result. 8.54 also
  says "Our prototype: about 27 MB (start time not measured)", far over the 5 MB target, and was left
  out.
- **Change made:** "First glasses in under 1.5 s and under 5 MB (10.1, 8.54)." -> "First glasses in
  under 1.5 s and under 5 MB (target, 10.1); our prototype now loads about 27 MB, start time not
  measured (8.54)."

**S.3, real look, consent, ownership, A/B** CONFIRMED
- **What I found:** 10.8, 10.9, 10.12, 10.14 targets, marked "(judgement)" there; the heading marks
  the block as JUDGEMENT and targets.
- **Change made:** none.

**S.4, budget and the 75 ms** CONFIRMED
- **What I found:** 8.48 "33.3 ms per picture (arithmetic)"; 8.49 "about 75 ms ... (one study, read
  second-hand)". Limits kept.
- **Change made:** none.

**S.4, Fittingbox delay** PARTLY RIGHT (small)
- **What I found:** 8.50: "(on this laptop, Chrome; the webcam's and the screen's own delays come on
  top)"; dropped. Its 15 pictures a second added from the same statement.
- **Change made:** "Fittingbox: glasses on screen about 0.10 to 0.11 s after the camera picture
  (8.50)." -> "Fittingbox: 15 pictures a second, glasses on screen about 0.10 to 0.11 s after the
  camera picture (8.50; this laptop, Chrome; the webcam's and the screen's own delays come on top)."

**S.4, Google's model times** PARTLY RIGHT (small)
- **What I found:** 8.52 is "COMPANY and PAPER": Google's published "CPU 2.94ms GPU 7.41ms" and
  "17.12ms" / "12.27ms"; numbers right, but not marked as Google's figures (could read as ours).
- **Change made:** "Google's free models on a Pixel 6:" -> "Google's published figures for its free
  models on a Pixel 6:".

**S.4, our prototype's times** PARTLY RIGHT
- **What I found:** 8.53: "run V2-P1, head facing the camera, rendered head and hand"; "face tracking
  16.2 ms and hand tracking 13.4 ms per picture (medians); the whole picture 31.9 ms median, 48.0 ms
  for 9 pictures in 10; ... 45.7 ms median, 70.4 ms for 9 in 10 (the screen's own delay not
  included); 21 to 24 pictures a second; about 27 MB to load". 14.15: the limit is 25 a second.
  8.54: "start time not measured". The numbers matched; the limits, the 9-in-10 figures and the
  missing start time (rule 28 asks for start time) were left out.
- **Change made:** "Our prototype on this laptop: face 16.2 ms plus hand 13.4 ms; from capture to the
  end of drawing 45.7 ms median; 21 to 24 pictures a second; about 27 MB to load (8.53, 8.54)." ->
  "Our prototype on this laptop (run V2-P1, rendered head and hand): face 16.2 ms plus hand 13.4 ms
  (medians); the whole picture 31.9 ms median, 48.0 ms for 9 pictures in 10; from capture to the end
  of drawing 45.7 ms median, 70.4 ms for 9 in 10 (the screen's own delay not included); 21 to 24
  pictures a second, below its own limit of 25; about 27 MB to load; start time not measured (8.53,
  8.54, 14.15)."

**S.4, frontier AI models** PARTLY RIGHT (small)
- **What I found:** 8.55: "Gemini Live takes at most 1 picture a second; OpenAI's live models take no
  video; picture models take one request per picture, from under 2 s (Google's target for its
  fastest) to up to 2 minutes (OpenAI's upper bound)". "At most 1 picture a second" is Gemini Live,
  not all models; the figures are the makers' own.
- **Change made:** "Frontier AI models: at most 1 picture a second live, or seconds to minutes per
  picture (8.55, section 7)." -> "Frontier AI models, by their makers' figures: Gemini Live takes at
  most 1 picture a second, OpenAI's live models take no video, and picture models take from under 2 s
  to up to 2 minutes per picture (8.55, section 7)."

**S.5, easy to copy** PARTLY RIGHT (small)
- **What I found:** 10.15: "Auglio, ShopAR and Warby Parker already show 30 pictures a second, and
  they kept the glasses through the shake": they beat Fittingbox, not "match" it.
- **Change made:** "three rivals already match Fittingbox on speed and fast moves (10.15)" -> "three
  rivals already beat Fittingbox on frame rate and the fast shake (10.15)".

**S.5, harder to copy** OVERSTATED
- **What I found:** "natural hand interaction done fast and in sync (14.15, 14.16)" read as done:
  14.16 says "natural interaction was neither built nor tested", and 14.15 says the pinch prototype
  fails its speed limits. "Most public face datasets forbid company use": 13.9 (corrected by checker
  v4) says "every moving-face dataset whose terms were read" and three of the four methods whose
  licences were read; 11.11 names four and two allowed ones. "Our own face data": none collected yet.
  13.11 is untested. 10.13: "Not found by us: any vendor that publishes its delay"; the summary said
  "no vendor publishes". "Measures every product": the rig measured the products tested.
- **Change made:** "our own face data, because most public face datasets forbid company use" -> "our
  own face data, still to be collected, because most face datasets and methods whose terms we read
  forbid company use"; "(13.11)" -> "(13.11; untested)"; "natural hand interaction done fast and in
  sync (14.15, 14.16)" -> "natural hand interaction made fast and in sync (not built: 14.16; the
  pinch prototype still fails its speed limits: 14.15)"; "a test rig that measures every product
  frame by frame against the truth, while no vendor publishes its delay" -> "a test rig that measures
  the products tested frame by frame against the known truth of a rendered head, while no vendor
  found by us publishes its delay".

**S.5, risks** PARTLY RIGHT
- **What I found:** 14.10 names three patent holders, Snap, Warby Parker ("live glasses removal, US
  12,694,442 B2") and Huawei; "Claims not read; no lawyer's check". It also says Illinois' and Texas'
  laws list the hand ("wording from search results only"). The summary named two holders and left
  out the lawyer and the hand-as-biometric risk. 14.2: "only inside Snapchat or Snap's kit".
- **Change made:** "Snap has the hand parts inside Snapchat (14.2); Snap and Huawei hold nearby
  patents, whose claims we have not read (14.10)." -> "Snap has the hand parts inside Snapchat or its
  kit (14.2); Snap, Warby Parker and Huawei hold nearby patents, whose claims we have not read and no
  lawyer has checked (14.10); Illinois' and Texas' laws name the hand as biometric data
  (search-result wording only, 14.10)."

**S.6, Fittingbox** PARTLY RIGHT (small)
- **What I found:** 5.1: "the client's own words, on the vendor's page", "after a side-by-side test in
  one country". 5.4: Fielmann, 27 Nov 2018, a capital increase for "a 20% equity ownership stake";
  the summary said "owns 20%" today, which 5.4 does not show (1-800 Contacts' parent became a
  shareholder in 2023). 5.2, 5.3 match.
- **Change made:** "after a side-by-side test (5.1)" -> "after a side-by-side test in one country
  (5.1; Specsavers' director, on Fittingbox's page)"; "the chain Fielmann owns 20% of it (5.4)" ->
  "the chain Fielmann bought a 20% stake in it in 2018 (5.4)".

**S.6, big sellers** PARTLY RIGHT
- **What I found:** 5.7: EssilorLuxottica's sites load "Virtual Mirror" from the group's domain;
  "Who wrote it is not shown". So "build their own" is not shown for it. 5.8: Amazon, "in its phone
  app only". "The biggest sellers" is a ranking no statement gives. 5.9: "Snap's figure, 2022"; "How a
  "try-on" is counted is not said".
- **Change made:** "The biggest sellers build their own: Warby Parker (5.6), EssilorLuxottica's
  sites (5.7), Amazon (5.8). Snap's Zenni lenses: "over 60 million" try-ons, Snap's own figure
  (5.9)." -> "Big sellers run their own: Warby Parker built its own (5.6); EssilorLuxottica's sites
  load one from the group's own domain, maker not shown (5.7); Amazon runs its own, in its phone app
  only (5.8). Snap's Zenni lenses: "over 60 million" try-ons, Snap's own 2022 figure, how a try-on is
  counted not said (5.9)."

**S.7, first bullet** PARTLY RIGHT (small)
- **What I found:** 4.1: "try-on business for retailers (its "AR Enterprise" unit)"; "paid" is not
  in it. 4.3: "on Instagram and Facebook". 4.9: brand customers paying over $50,000 a year "113 (June
  2026) against 139 (June 2025)", in its own words "primarily due to customer downgrades"; "lost brand
  customers" is broader (some may have downgraded, not left).
- **Change made:** "Snap closed its paid try-on unit" -> "Snap closed its try-on unit"; "all
  third-party AR effects in 2025" -> "all third-party AR effects on Instagram and Facebook in 2025";
  "Perfect Corp lost brand customers and agreed to be taken private" -> "at Perfect Corp, brand
  customers paying over $50,000 a year fell from 139 to 113, and it agreed to be taken private".

**S.7, second bullet** PARTLY RIGHT (small)
- **What I found:** 4.4: "Temporarly rolled back"; "temporarily" was dropped. 4.11: three named apps.
  4.16: "The same engine did work inside Owndays' Singapore site ... so the failure is in its demo
  store, not its tracking"; dropped, so the line could read as the vendor's product not working.
  4.5, 4.10 match.
- **Change made:** "Fittingbox rolled back" -> "Fittingbox temporarily rolled back"; "free code is old
  or abandoned (4.10); small apps leave the Shopify store (4.11); one vendor's own demo store never
  drew a frame in our test (4.16)" -> "the free glasses try-on code is old or abandoned (4.10); three
  small apps have left the Shopify store (4.11); one vendor's own demo store never drew a frame in
  our test, though its engine worked on a client's site (4.16)".

**S.8, first target** PARTLY RIGHT (small)
- **What I found:** 9.1's "Evidence against: Fittingbox has the frame library and chains as owners
  (5.3, 5.4); their 3D models may belong to the vendor, so switching costs them (2.12); none of them
  was asked" was left out; the line gave only the case for.
- **Change made:** after "(9.1, 5.1)" added "Against: Fittingbox has the frame library and chains as
  owners, and sellers' 3D models may belong to their vendor; none of these sellers was asked (9.1)."

**S.8, the offer** CONFIRMED
- **What I found:** the six points are 10.1 to 10.14 targets, under a JUDGEMENT heading.
- **Change made:** for clarity only, "The offer:" -> "The offer (targets, not built):".

**S.8, natural hand interaction** PARTLY RIGHT
- **What I found:** 14.11 (B): "The take-off / put-on gesture: research after the core works. No
  shopper or seller pain found asks for it, it fixes none of the measured weak points ... Start it
  first as a touch-free mode for an in-store screen, loaded only when asked for". The summary kept
  only the last sentence, which reads as a ready plan.
- **Change made:** "Natural hand interaction first as a touch-free mode on in-store screens, loaded
  only when asked for (14.11)." -> "Natural hand interaction: research after the core works, first as
  a touch-free mode on in-store screens, loaded only when asked for; no shopper or seller pain found
  asks for it (14.11)."

**S.8, not known** CONFIRMED
- **What I found:** 2.30 and section 12: what a seller would pay is not known; no seller was asked.
- **Change made:** none.

**Coverage (mistakes 27, 28):** 4D is in S.2 and S.5; natural hand interaction, in the owner's
meaning (14.16), is in S.2, S.5 and S.8, with the pinch prototype named as narrow; the timing numbers
are in S.1 (Fittingbox start time and download size), S.3 (start targets, our 27 MB) and S.4 (the
33 ms budget, 75 ms, per-picture model times, Fittingbox's camera-to-screen delay, our capture-to-
drawing delay, our start time "not measured"). Nothing missing.

## Round 3 totals (checker v6)

- Summary lines checked: 30 (the introduction and 29 bullets or headings in S.1 to S.8).
- CONFIRMED: 5 (introduction; S.3 real look and the rest; S.4 budget and 75 ms; S.8 the offer, with
  a clarity edit; S.8 not known).
- PARTLY RIGHT: 21, of them 13 small.
- OVERSTATED: 4 (S.1 first bullet, "Shoppers do not trust"; S.2 4D, "stays the same every time" and
  "nobody offers"; S.3 "Never lose the glasses"; S.5 "natural hand interaction done fast and in
  sync").
- WRONG: 0. UNSUPPORTED as a whole line: 0 (the unsupported "Shoppers do not trust" sentence is
  counted in the S.1 OVERSTATED line).
- Edits: 26 lines changed, all inside the summary section of docs/07; nothing else in docs/07 was
  changed.

## Round 3: not done, not checked

- The cited statements were taken as they stand after checkers v3, v4, v5; their research files and
  saved copies were not re-opened, and section 7, section 8d's introduction and section 12 were not
  read in full (only the statements cited).
- 8.27's "same head" written as "the same test head": section 8's rig description was not re-read
  to confirm it was the rendered head.
- Whether any product keeps a personal face shape across visits: no statement in docs/07 shows a
  search for it; the summary no longer claims it is not offered, only what 13.4 and 13.17 did not find.
- Nothing was run except `scripts/checker/v6_extract.py` (reads docs/07, writes one text file in
  `work/`); no Chrome; nothing on D: opened or changed.

FINISHED 14:53 (clock read 14:53:01 before writing this line)

## Round 4: checker v7, statement 14.15b and the S.2 sentence

Started 2026-12-11 15:36:12 (clock). Checker v7, an AI agent that did not write 14.15b or the
sentence.

What is checked: statement 14.15b (prototype versions 3 and 3.1) and the S.2 sentence beginning
"Version 3.1 passes 5 of its 7 remaining limits" in
`docs/07-LIVE-3D-GLASSES-TRY-ON-RESEARCH-REPORT.md`, both added by the lead at about 15:35.

How: `docs/research/r18-prototype-v3.md` read whole (802 lines, file time 15:34:42); every V3-* and
V31-* run's summary.json and run.json read by `scripts/checker/v7_proto_v3_summaries.py` (16 runs,
all VALID); the pull timing of V31-J10z read from its frames.csv by `scripts/checker/v7_pull_timing.py`;
the gzip sizes of the MediaPipe runtime and face model recomputed by `scripts/checker/v7_gzip_two.py`;
file times of the page code and of the rendered videos listed; r17's limits (section 4.0) compared.
Also checked against `memory/mistakes-made-in-the-first-discussion.md` 20, 23, 27, 28,
`memory/hand-gesture-idea-natural.md` and `memory/rnd-stage-no-device-tests.md`. Edits only in
14.15b and the one S.2 sentence.

**14.15b, "the limits L1 to L7 of version 2, unchanged and written before the runs"** PARTLY RIGHT
- **What I found:** r17 lines 177 to 187 and r18 2.1 give the same numbers for L1 to L7 (5 of 5; 4
  of 5; 0 false; 12 px / 25 px; plus or minus 0.5 frame; 2 frames; 25 a second and 33 ms). r18 2.1
  was written at 14:22; the first version 3 run was a smoke run at 14:25 and the judged runs began
  at 15:08:48 (V3-P1 run.json 09:38:52Z = 15:08:52). But two judging rules were added (r18 2.1 to
  2.3, also before the runs): L2 and L3 judged on NEW videos instead of r17's, and a closed grip
  with the glasses still on the face counts as "held" for "grab worked". r18 6.3 itself says this
  definition "flatters" a run.
- **Verdict:** numbers unchanged and written first: CONFIRMED; "unchanged" without the two added
  judging rules: incomplete.
- **Change made:** "unchanged and written before the runs" -> "with the same numbers, written at
  14:22 before any version 3 run", and a sentence added naming the two judging rules.

**14.15b, "L8 ... removed by the owner's decision at 14:20"** CONFIRMED
- **What I found:** r18 1.3 (14:20, the owner's words quoted) and `memory/rnd-stage-no-device-tests.md`
  (14:20). r18 says "REMOVED by the owner's decision, not because of any result".
- **Change made:** "not by a result" added.

**14.15b, "Every change was judged on new videos rendered after the change"** WRONG as worded
- **What I found (file times):** version 3 rules frozen 14:44 (pinch.js 14:39:19); new videos
  head-v4-* rendered 14:44:23 to 14:49:19: after the freeze, right. Version 3.1 code: gesture.js
  15:19:55, app.js 15:20:02; head-v5-pinch-turn10z and turn-r12z rendered 15:20:54 to 15:23:16:
  after, right. But "change C" (glasses follow the fingers in the grip) was applied at 15:00:18 to
  15:00:35 (r18 5.3) and judged on the head-v4 videos rendered 14:44 to 14:49, before it; the speed
  gate was kept on r17's straight video head-v3-pinch (rendered 13:27); L1 and L7 for both versions
  are judged on head-v3-pinch, which was design data for the version 3 rules and change C; 3.1's L3
  and L4 results come from head-v4-touch and head-v4-pinch-turn-r20, rendered before 3.1. (The v4
  videos had not been run through the page before change C, so they were unseen data for it; the
  sentence is still not true as worded.)
- **Change made:** replaced by what the file times show: version 3 judged on four new videos
  rendered after its freeze, 3.1 on two new turned-head videos rendered after its code; change C and
  the gate designed on r17's straight video and judged on videos rendered before them; L1 and L7 on
  r17's straight video, also design data.

**14.15b, grab and put-back counts per run** CONFIRMED (one wording fixed under L2)
- **What I found (summary.json):** V31-P1 5/5, 5/5, 0 false; V31-N1 5/5, 5/5, 0; V31-J10z 4/5, 4/5,
  0 (event 1 went FREE); V31-Jr12z 5/5, 5/5, 0; V31-J20r 5/5, 5/5, 0; V31-T4 0 grabs. Version 3:
  V3-P1, V3-N1, V3-P2, V3-J20r, V3-dR1, V3-dR2, V3-N1-lazy 5/5 and 5/5; V3-J20 1/5 grabs, 0/5 put
  back; V3-T4 and V3-dT1 0 grabs. 0 false grabs in all 16 runs.
- **Change made:** none to the counts.

**14.15b, "head turned 10 to 20 degrees on two new videos 4 of 5 and 5 of 5 (L2 PASS)"** PARTLY RIGHT
- **What I found:** the two NEW videos for 3.1 are turned 10 degrees (V31-J10z, 4/5) and 12 degrees
  (V31-Jr12z, 5/5) (r18 6b.1, summary.json "video"). The 20-degree video (V31-J20r, 5/5) is the
  version 3 edge video, not new for 3.1. In V31-J10z the take-off came 29 to 32 frames after the
  pinch closed (summary grab_delay_frames); from frames.csv the first HELD picture came 21 to 24
  frames after the pull ("away" phase) began, in a pull of about 30 frames (1 s): the glasses sat on
  the face in GRIP, counted as "held", for most of the pull. Event 1 failed: the near hand was lost
  and the glasses were put down (r18 6b.4; summary went_free). r18's JUDGEMENT: "it does not look
  like the real thing for most of the pull". "version 3 alone had given 1 of 5" CONFIRMED (V3-J20).
- **Change made:** "10 and 12 degrees on two new videos 4 of 5 and 5 of 5, and 5 of 5 on the
  20-degree edge video"; the grip-counted-as-held, the 21 to 24 pictures and the dropped event added.

**14.15b, "0 false take-offs on a new touch-only video (L3 PASS)"** CONFIRMED, with one limit
- **What I found:** V31-T4 (head-v4-touch) 0 grabs, 0 false grabs in every 3.1 pinch run. The touch
  video is new against version 2 but was rendered (14:49:19) before 3.1 and had judged version 3.
- **Change made:** "rendered before 3.1" added.

**14.15b, "picture 1 frame behind a plain video of the camera (L6 PASS)"** PARTLY RIGHT (small)
- **What I found:** median 1 frame in V31-P1, V31-J10z, V31-J20r, V31-T4; 2 frames in V31-Jr12z (r18
  6b.4: "2 frames, at the limit"). Limit 2: PASS stands.
- **Change made:** "1 frame ..., 2 in one run (L6 PASS, limit 2)".

**14.15b, "26.26 and 27.54 pictures a second, whole picture 32.5 and 31.2 ms median"** CONFIRMED
- **What I found:** V31-P1 26.26 a second, 32.5 ms; V31-N1 27.54, 31.2 ms. These are the two runs
  r18 6.0 names for L7. Missing from the statement: r18 6b.5's JUDGEMENT "this is the machine, not
  3.1: the speed code is the same as in version 3, which missed by about 1 ms twenty minutes
  earlier" (V3-P1 34.1 ms, V3-N1 33.6 ms; summary.json).
- **Change made:** "on the two runs that judge L7" and r18's judgement added (labelled JUDGEMENT).

**14.15b, "another run in the same batch gave 15.87 pictures a second ... cause not found"** CONFIRMED
- **What I found:** V31-Jr12z 15.87 a second, whole picture 59.15 ms, face 34.5 ms, hand 25.7 ms;
  same batch (09:55:00Z = 15:25:00). r18 3.2: cause NOT FOUND. It is another video, so L7 does not
  formally judge it.
- **Change made:** "59.2 ms" added.

**14.15b, "L4: 29 px for 9 pictures in 10, limit 25"** CONFIRMED, reworded
- **What I found:** V31-J20r sync p90 29.25 px, median 3.75 px, 313 held pictures; the edge video.
  "29 px for 9 pictures in 10" could be read as "9 in 10 were 29 px off".
- **Change made:** "90th percentile 29.25 px, limit 25, median 3.75 px".

**14.15b, "L5: the glasses leave the face only about 0.7 s into the pull"** CONFIRMED, number added
- **What I found:** V31-J10z fitted delay (lag_fit k) 2.375 frames (r18: 2.4), limit 0.5; first HELD
  21 to 24 frames (0.70 to 0.80 s) after the pull began, pull about 30 frames (frames.csv, all 5
  events).
- **Change made:** "fitted delay 2.4 frames, limit 0.5; ... only 0.7 to 0.8 s into the 1 s pull".

**14.15b, "27.7 MB before the first glasses"** PARTLY RIGHT (small)
- **What I found:** bytesToFirstGlasses 27,751,403 in every V31 run, 27,750,202 in V3 runs: 27.75
  MB, which rounds to 27.8, not 27.7. Not compressed (the prototype's server does not compress, r18
  7.2), from this laptop's own disk.
- **Change made:** "27.75 MB (27,751,403 bytes, not compressed)".

**14.15b, "4.24 MB and 3.33 MB even compressed"; "the 5 MB target cannot be reached with MediaPipe"**
OVERSTATED (the second part)
- **What I found:** recomputed with gzip 9: vision_wasm_internal.wasm 14,936,533 -> 4,243,416 bytes;
  face_landmarker.task 3,758,596 -> 3,331,700 bytes: both numbers right. r18 7.1 says "not
  reachable with MediaPipe's runtime and these models" and "What would be needed to reach 5 MB (a
  smaller runtime with only the operations used, a smaller face model) is not tried here"; brotli
  not measured. So "with MediaPipe" in general is stronger than the evidence.
- **Change made:** "cannot be reached with MediaPipe's runtime and face model as shipped (4.24 MB and
  3.33 MB after gzip, 7.57 MB together; JUDGEMENT; a smaller build was not tried)".

**14.15b, version 3's own result** MISSING (statement covers versions 3 and 3.1)
- **What I found:** r18 6.8: version 3 L1, L3, L6 PASS; L2 FAIL (V3-J20 1/5), L4 FAIL (V3-J20
  19.12 / 30.2 px, V3-J20r 3.77 / 29.21 px), L5 FAIL (V3-J20 2.625 frames), L7 FAIL (V3-P1 26.13 a
  second but 34.1 ms; V3-N1 25.71 but 33.6 ms). All match summary.json.
- **Change made:** one sentence with version 3's result added.

**14.15b, "Natural interaction ... still not built (14.16)"** CONFIRMED
- **What I found:** r18's top section and 9 ("ONE hard-coded gesture"); memory note
  hand-gesture-idea-natural. The heading keeps "same single pinch, rendered head and hand, this
  laptop".
- **Change made:** none.

**S.2 sentence, "Version 3.1 passes 5 of its 7 remaining limits"** CONFIRMED (count)
- **What I found:** by r18 6.0 and 6b.5: L1, L2, L3, L6, L7 PASS; L4, L5 FAIL = 5 of 7; matches
  every run's "verdicts" in summary.json.
- **Change made:** none to the count.

**S.2 sentence, "including the turned head, no false take-off and speed on its best runs"** OVERSTATED
- **What I found:** "speed on its best runs" reads as if the speed is ours on good runs; r18's
  judgement is that the L7 pass is the machine's state, not 3.1, and the same batch gave 15.87 a
  second. The turned-head pass hides that in the straight pull toward the camera the glasses leave
  the face 0.7 to 0.8 s into a 1 s pull. The limits of the evidence (one pinch, rendered head and
  hand, this laptop) were not in the sentence (mistakes 20 and 28). L8's removal was not said.
- **Change made:** the sentence now carries "(the same one pinch, rendered head and hand, this
  laptop)", "the 4x-slowdown limit was dropped by the owner's decision, not by a result", the late
  take-off, "speed on the two runs that judge it (26.26 and 27.54 pictures a second; JUDGEMENT: the
  machine's state, not the code, as another run in the same batch gave 15.87)".

**S.2 sentence, "it still fails sync at the picture's edge and a pull straight toward the camera"**
PARTLY RIGHT (small)
- **What I found:** the 3.1 pull toward the camera does take the glasses off (4 of 5, L2 PASS); what
  fails is the delay (L5, 2.4 frames). "fails a pull" could be read as "the pull does not work".
- **Change made:** "and the delay in a pull straight toward the camera"; "(14.15b; not checked by a
  separate checker)" -> "(14.15b; checked by checker v7)".

## Round 4 totals (checker v7)

- Claims checked: 18 (15 in 14.15b, 3 in the S.2 sentence).
- CONFIRMED: 9 (L8 removal; counts per run; L3, with a limit added; 26.26 / 27.54 and 32.5 / 31.2
  ms; 15.87; L4 29 px, reworded; L5 about 0.7 s, number added; natural interaction not built; S.2
  "5 of 7").
- PARTLY RIGHT: 5 (limits "unchanged"; L2 "10 to 20 degrees on two new videos"; L6 "1 frame"; 27.7
  MB; S.2 "fails a pull").
- OVERSTATED: 2 ("cannot be reached with MediaPipe"; S.2 "speed on its best runs").
- WRONG: 1 ("Every change was judged on new videos rendered after the change").
- MISSING: 1 (version 3's own result).
- Edits: statement 14.15b's Evidence, Source and Checked lines rewritten, and the one S.2 sentence;
  nothing else in docs/07 changed. Old wording searched after the edits: none left.

## Round 4: not done, not checked

- The "How far it was checked" line near the end of docs/07 (about line 21164: "Not checked by a
  separate checker; the lead read the grab and put-back counts ... (statement 14.15b)") still says
  not checked; it is outside the two places I was allowed to edit. The lead should update it.
- The other half of S.2's bullet (version 2, 14.15) was not re-checked in this round.
- Not re-run: no prototype run, no Chrome. The sheets (sheet.png) were not opened by me; the GRIP
  and FREE readings are from summary.json, frames.csv and r18's SEEN lines.
- The v4 video settings were written 14:33 to 14:37, while the version 3 rules were being designed
  (14:34 to 14:44), by the same agent; whether that biased the videos was not checked (they were
  rendered after the freeze and not run through the page before it).
- r18's design-data numbers (pinch cues, hand-size noise, Node tests, replays) were not recomputed.
- Nothing on D: opened or changed (load_sizes.py names a hand model on D:; I did not read it).

FINISHED 15:40 (clock read 15:40:13 before writing this line)

## Round 5: checker v8 on section 8e (r19 and r20 start-up tests)

Started 2026-12-12 09:09:45 (clock). Checker v8, an AI agent that did not write section 8e, the S.3
and S.4 bullets or the 8.54 sentence, and did not run r19 or r20. Writing began 09:18:51 (clock).

What is checked, in `docs/07-LIVE-3D-GLASSES-TRY-ON-RESEARCH-REPORT.md`: section 8e (its opening
paragraph and statements 8.56 to 8.63, lines 2668 to 2780 at 09:10), the S.3 bullet "First glasses
in under 1.5 s and under 5 MB", the S.4 bullet "Our start time (this laptop", and the 8.54 sentence
"its start time was measured later, in section 8e". I edited nothing in docs/07.

How:
- Read whole: `docs/research/r19-test-background-preload.md` (384 lines) and
  `docs/research/r20-test-warmup-without-freeze.md` (589 lines).
- Recomputed from the raw files. The lead's read-out `work/lead_check_r20.txt` was NOT opened.
  `scripts/report/checker_v8_dump.py` prints every field of every case of
  `results/proto/warmup/judged-warmup-judged+warmup-combo.json` and
  `results/proto/preload/summary-preload-judged.json` with its smallest and largest value, prints
  `results/proto/warmup/checks/summary-small-face.json`, and reads every run's own summary.json
  (18 PJ-*, 42 WJ-*, 12 WK-*): validity, camera requests and device lists before the click, camera
  requests in all, WebGL contexts lost, page errors, loop errors, status at the end, memory
  (output `work/checker_v8_dump.txt`). `scripts/report/checker_v8_extra.py` reads per run the long
  tasks and the strip stops over 100 ms, the warm-up lengths on the page, counts the run medians
  over 33 ms and computes the ratios (output `work/checker_v8_extra.txt`).
  `scripts/report/checker_v8_p90.py` reads each r20 run's shop-log.json frames in the same 8-s
  window as `scripts/proto/analyze_preload.py` and gives the whole-picture median, 9-in-10 value
  (linear interpolation) and largest (output `work/checker_v8_p90.txt`); its medians equal the
  judged file's in all 54 runs (compared by eye).
- Read in the code what "whole picture" is: `scripts/proto/gesture-tryon/app.js` line 484
  (`tA` = start of the page's work on one camera picture) and lines 621 to 635
  (`total_ms = tF - tA`, `tF` = end of drawing). r18 section 7.1 read for the 13.7 MB.
- Halves rounded up (480.5 -> 481).

### 8e opening paragraph

**"this laptop ..., Chrome, all files from the laptop's own disk, the rendered head through a fake
camera, a test shop page with a moving offer strip and scripted wishlist clicks, one scripted
pointer movement, 3 runs per case"**
- **Verdict:** CONFIRMED
- **Evidence:** r19 sections 1.2 and 2, r20 sections 1.2 and 2; every case in both result files has
  3 runs (Wck only with the click at 30 s, Jck only at 2 s).

**"pass limits written before the judged runs"**
- **Verdict:** PARTLY RIGHT
- **Evidence:** r19's limits (17:38) and r20's (22:47) were written before their judged batches
  (17:49:58; 22:56:52). But r19 1.3 says its limits were written AFTER a smoke run had already shown
  the freeze (taken from outside standards). r20 added Wc, Bc and Jc after its smoke runs (3.5,
  still before the judged batch) and Ic, Wck and Jck after seeing judged rounds 1 and 2 (3.6c: "NOT
  blind; limits unchanged"), judged against A runs 15 to 40 minutes earlier, not interleaved.
- **Corrected wording:** "pass limits written before the judged runs (r19's after one smoke run had
  already shown the freeze; r20's three combination cases Ic, Wck and Jck were added after its
  first two judged rounds had been seen, with the limits unchanged)"

**"(r19 2026-12-11 17:28 to 18:10; r20 22:44 to 23:45)"**
- **Verdict:** CONFIRMED
- **Evidence:** r19 started 17:28:49, FINISHED 18:10:50; r20 22:44:51 and 23:45:50. These are the
  agents' working times; the judged batches ran 17:49:58 to 18:04:31 and 22:56:56 to 23:44:45.

**"All runs valid, none failed."**
- **Verdict:** PARTLY RIGHT
- **Evidence:** judged runs: r19 18 of 18 VALID ("invalid_or_failed": [] and every PJ-*
  summary.json VALID); r20 42 of 42 and 12 of 12 shop-page runs VALID (every WJ-* and WK-*
  summary.json), 15 of 15 model checks ("not_valid": [] in summary-small-face.json), 4 smoke runs
  valid (r20 7). But r19 1.4: design run smk3-A2 FAILED (the click did nothing; a fault in r19's own
  test page, fixed before the judged runs). And r19 5.1: mode A ran about 2.5 times slower in 7 of 7
  runs started from the agent's own shell, cause NOT found (none of those runs judged).
- **Corrected wording:** "All judged runs valid, none failed (r19: 18; r20: 54 shop-page runs and
  15 model checks). Before its judged runs r19 had one failed design run (a fault in its own test
  page, fixed) and an unexplained slow-down of mode A in runs started from the agent's own shell
  (not in the judged runs)."

### 8.56 (nothing prepared: 4.2 to 4.8 s)

**Title "about 4.2 to 4.8 s after 'Try on'"**
- **Verdict:** CONFIRMED
- **Evidence:** the 12 A runs of r19 and r20: 4,203.2 to 4,788.5 ms.

**"r19, click 30 s after the page opened: 4,203 to 4,420 ms (median 4,286)"**
- **Verdict:** CONFIRMED
- **Evidence:** A@30000: 4,419.5, 4,203.2, 4,286.1 ms.

**"click 2 s after: 4,449 to 4,589 ms (median 4,490)"**
- **Verdict:** CONFIRMED
- **Evidence:** A@2000: 4,449.3, 4,490.1, 4,588.5 ms.

**"r20, the same again: 4,380 to 4,524 ms (median 4,425) and 4,708 to 4,789 ms (median 4,785)"**
- **Verdict:** CONFIRMED
- **Evidence:** A @ 30 s: 4,380.3, 4,424.8, 4,524.1; A @ 2 s: 4,788.5, 4,784.8, 4,707.5 ms.

**"Most of it is the models' set-up and warm-up: in r19 the models were ready about 3.8 to 4.1 s
after the click (medians)"**
- **Verdict:** CONFIRMED
- **Evidence:** median models ready 3,820.8 ms (click at 30 s) and 4,055.6 ms (at 2 s), 89 to 90% of
  the medians to glasses. r19 3.3 says this time also includes loading the code (optional wording:
  "the models' loading, set-up and warm-up").

**"(today's prototype)"**
- **Verdict:** CONFIRMED
- **Evidence:** mode A runs today's start order on the shop page; r19 5.1: in the judged runs its
  warm-ups (1.70 to 1.87 s) equal r18's normal page.

### 8.57 (prepared before the click: 0.42 to 0.48 s)

**Title "about 0.42 to 0.48 s after 'Try on'"**
- **Verdict:** CONFIRMED
- **Evidence:** B @ 30 s: r19 423.1, 474.2, 458.1; r20 440.1, 447.1, 480.5 ms. All six with the click
  30 s after the page opened, the background preparation finished.

**"the owner's idea works for speed"**
- **Verdict:** CONFIRMED, with the conditions in the corrected title below
- **Evidence:** r19 L2 PASS (median 458 ms, limit 1,500; every run at most 2,000).

**"about 9 times faster (Fittingbox: 3.4 to 4.9 s, 8.54)"**
- **Verdict:** PARTLY RIGHT
- **Evidence:** against nothing prepared at the same click time: medians 4,286 / 458 = 9.4 (r19) and
  4,425 / 447 = 9.9 (r20); run extremes 8.9 to 10.4. Written straight after "9 times faster",
  Fittingbox's 3.4 to 4.9 s reads as the thing we are 9 times faster than. Fittingbox's time was
  measured over the internet, after its "I agree", with 0.7 to 2.4 MB still downloaded after the
  click (8.54); ours from this laptop's disk with nothing left to load. r19 section 7 itself says the
  two were not measured the same way.
- **Corrected wording (title):** "the owner's idea works for speed on this laptop: with everything
  prepared before the click (click 30 s after the page opened, files from the laptop's own disk),
  the first glasses come about 0.42 to 0.48 s after "Try on", about 9 to 10 times faster than with
  nothing prepared (8.56). Fittingbox took 3.4 to 4.9 s after its "I agree" (8.54), but over the
  internet, so the two are not measured the same way"

**"r19 mode B, click 30 s after the page opened: 423, 458, 474 ms (median 458)"**
- **Verdict:** CONFIRMED

**"after the click the camera was playing at 141 ms, the first face found at 310 ms, the first
glasses at 458 ms (medians)"**
- **Verdict:** CONFIRMED
- **Evidence:** B@30000 medians 140.7, 310.4, 458.1 ms (medians of each step taken separately).

**"r20 mode B again: 440, 447, 481 ms"**
- **Verdict:** CONFIRMED

**"0 camera requests before the click in all 18 r19 runs and all 42 judged r20 runs"**
- **Verdict:** CONFIRMED
- **Evidence:** re-read in each run's own summary.json: 0 camera requests and 0 device lists before
  the click, exactly 1 camera request in all, in 18 of 18 PJ-*, 42 of 42 WJ-* and also 12 of 12
  WK-* runs. Limit (r19 3.7): the fake-camera flags answer the permission prompt, so the prompt
  itself is not seen; what is shown is that the page never asked.
- **Suggested addition:** "(and in the 12 later combination runs; the permission prompt itself is
  not seen in this test, r19 3.7)"

### 8.58 (graphics chip: the page freezes; a quick click is only partly helped)

**Title "freezes the shop page for about 2 s, and a quick click is only partly helped"**
- **Verdict:** CONFIRMED
- **Evidence:** blocks 1.9 to 2.7 s (two per run, below); B with the click at 2 s 2,502 to 3,007 ms
  against A's 4,449 to 4,789 ms.

**"r19 mode B (click at 30 s): the longest block of the page's work 1,933 to 2,677 ms"**
- **Verdict:** CONFIRMED (2,677, 1,933, 2,010 ms)

**"the moving offer strip stopped up to 1,933 to 2,667 ms"**
- **Verdict:** CONFIRMED (2,666.5, 1,933.3, 1,999.7 ms)

**"a test click on the shop page waited up to 1,771 to 2,549 ms to show"**
- **Verdict:** CONFIRMED (sent-to-frame largest 2,548.5, 1,774.0, 1,771.3 ms)

**"r20 mode B again: blocks 2,133 to 2,352 ms, wishlist clicks waited up to 1,934 to 2,195 ms"**
- **Verdict:** CONFIRMED (2,352, 2,165, 2,133; 2,195.3, 1,956.9, 1,933.9 ms)

**"Today's page (nothing prepared): no block, the strip stopped at most about 18 ms"**
- **Verdict:** CONFIRMED
- **Evidence:** 0 long tasks in all 6 A runs at 30 s (load to 5 s before the click) and in all 6 at
  2 s (load to click); strip 17.3 to 18.5 ms.

**"Each tracker's first 'warm-up' on the graphics chip is one block of about 1.7 to 2.7 s"**
- **Verdict:** CONFIRMED
- **Evidence:** warm-up lengths on the page in r19's 12 A and B runs (prepare_times_page_ms): face
  1,695 to 1,872 ms, hand 1,697 to 2,678 ms; in each B run at 30 s the longest long task equals the
  hand warm-up within 1 ms (2,677 / 2,677.9; 1,933 / 1,933.4; 2,010 / 2,010.7). r20's small-face
  check: one task of 1,716 to 1,807 ms for a warm-up of 1,671 to 1,753 ms.
- **Suggested wording:** "... is one block on the page's own thread of about 1.7 to 2.7 s" (in a
  worker it is not a block of the page; 8.60).

**"r19 saw two such stops per run (face and hand)"** (the lead had not re-read it)
- **Verdict:** CONFIRMED
- **Evidence:** in each of r19's 3 B runs at 30 s: 2 long tasks and 2 strip stops over 100 ms in the
  shop window; the same (2 and 2) in each of r20's 3 B runs at 30 s. Mode C: 1 and 1.
- **Change for the lead:** the Checked line may say "two stops per run re-read by checker v8 in
  the run files (r19 and r20 mode B at 30 s)".

**"and found that a low download priority or waiting for idle moments does not split them"**
- **Verdict:** CONFIRMED, as r19's reading
- **Evidence:** mode B already fetched at low priority and waited for an idle moment between its
  steps (r19 1.2), and still had the two blocks; r19 3.4 labels the cause JUDGEMENT from matching
  lengths. Suggested: "r19's reading: mode B already used both and still had the two blocks".

**"A click 2 s after the page opened: 2,502 to 2,994 ms (r19) and 2,835 to 3,007 ms (r20)"**
- **Verdict:** CONFIRMED (2,993.7, 2,576.2, 2,502.0; 2,834.6, 2,993.8, 3,006.9 ms)

**"because the click landed inside a warm-up"**
- **Verdict:** PARTLY RIGHT
- **Evidence:** r19 3.2: the click landed inside the warm-up (handled 93 to 179 ms late; r20 214 to
  359 ms), "then waited for the rest of the background load (hand model and its warm-up) before it
  asked for the camera". Most of the 2.5 to 3.0 s is that wait, not the late handling.
- **Corrected wording:** "because the preparation was not finished: the click landed inside a
  warm-up (handled 0.09 to 0.18 s late in r19, 0.21 to 0.36 s in r20) and then waited for the rest
  of the preparation before the camera was asked"

**"Cost before the click: 28.6 MB downloaded (as served here, not compressed; about 13.7 MB
compressed, r18)"**
- **Verdict:** PARTLY RIGHT
- **Evidence:** 28,566,924 bytes (r19) and 28,573,503 (r20) is everything before the click,
  including the shop page's own 816,796 / 818,827 bytes that today's page loads too. The try-on files
  are 27,679,480 bytes (27.7 MB). r18 7.1's 13,705,460 bytes is the gzip size of the try-on files
  (27,748,846 bytes as stored), computed by a script, not served; compression was not measured in
  r19 or r20 (r19 8).
- **Corrected wording:** "Cost before the click: 27.7 MB of try-on files downloaded (as served
  here, not compressed; about 13.7 MB if compressed, r18's computed gzip size)"

**"about 311 MB more memory than today's page (915 against 604 MB, medians)"**
- **Verdict:** CONFIRMED
- **Evidence:** r19: 915.1 - 603.9 = 311.2 MB (working set of all the test Chrome's processes, 4 s
  before the click). r20 gives 906.6 - 601.1 = 305.5 MB.

### 8.59 (the processor path)

**Title "the cure is to prepare the AI on the processor instead of the graphics chip"**
- **Verdict:** PARTLY RIGHT (the word "cure" says more than the evidence)
- **Evidence:** every case that removed the freeze (Wc, Bc, Jc, Ic, Wck, Jck) failed r20's own
  limit on the time per picture: whole picture 137 to 188% of today's (L5 FAIL in all ten of those
  cases); r20 6.4: "No case passes ALL limits". Only this laptop.
- **Corrected wording (title):** "what removed the freeze in these tests: preparing the AI on the
  processor instead of the graphics chip; the warm-up becomes about 20 times shorter and no stop of
  the shop page is longer than the 200 ms limit (the cost is in 8.62)"

**"the warm-up becomes about 20 times shorter"**
- **Verdict:** CONFIRMED
- **Evidence:** face model alone: 1,670.9 to 1,752.7 ms against 70.0 to 79.3 ms, 21 to 25 times
  (medians 23); in the worker, both trackers: 1,867 to 2,596 ms against 70 to 122 ms (medians 24).

**"and the shop page no longer freezes"**
- **Verdict:** PARTLY RIGHT
- **Evidence:** no stop over the 200 ms limit in any processor run. But on the page (Bc) long tasks
  of 76 to 97 ms and strip stops up to 85 ms remain (today's page: none and 18 ms); in a worker
  (Wck) none and up to 33 ms.
- **Corrected wording:** "no stop of the shop page longer than the 200 ms limit (on the page, stops
  of up to about 0.1 s remain; in a worker, none)"

**"the face model's first warm-up: 1,671 to 1,753 ms on the graphics chip, 70 to 79 ms on the
processor"**
- **Verdict:** CONFIRMED (land-gpu warm1 1,752.7, 1,739, 1,670.9; land-cpu 70, 79.3, 75.6 ms)

**"Mode Bc ...: background set-up 605 to 737 ms"**
- **Verdict:** CONFIRMED
- **Evidence:** 678.3, 620.3, 700.3 (click at 30 s); 605.2, 736.6, 722.2 (2 s). r20 4.5 wrote 620 to
  700 for the 30-s runs only.

**"longest block 76 to 92 ms; the strip stopped at most 50 to 83 ms"**
- **Verdict:** PARTLY RIGHT
- **Evidence:** these are the three 30-s runs only (76, 83, 92; 49.8, 66.7, 83.3). The three 2-s
  runs, from load to click: 97, 97, 84 ms and 84.9, 83.4, 83.4 ms.
- **Corrected wording:** "longest block 76 to 97 ms; the strip stopped at most 50 to 85 ms (all 6 Bc
  runs)"

**"wishlist clicks on screen within 21 to 86 ms (limit 200 ms)"**
- **Verdict:** CONFIRMED (20.6, 85.7, 21.1 ms)

**"first glasses 434 to 501 ms after a click at 30 s and 498 to 538 ms after a click at 2 s"**
- **Verdict:** CONFIRMED (459.7, 433.7, 500.6; 500.9, 498.2, 538.1 ms)

**"Mode Wck (the same in a separate worker thread): 0 blocks on the page, strip at most 18 to 33 ms,
first glasses 439 to 497 ms"**
- **Verdict:** PARTLY RIGHT (numbers right, the description leaves out three things)
- **Evidence:** 0, 0, 0; 33.2, 18.0, 17.9; 438.9, 472.5, 497.2 ms. But Wck carries a fix to the
  page's loop (`catchup=1`), was run only with the click at 30 s (3 runs), and was added after r20 had
  seen its first two judged rounds (not blind). The same worker way without the fix (Wc, 6 runs,
  judged blind) gave first glasses 428.7 to 913.6 ms (one run 914 ms, on the busiest machine of its
  case) and 9.0 to 20.0 pictures a second.
- **Corrected wording:** "Mode Wck (the same in a separate worker thread, with a fix so that no
  camera picture is dropped; 3 runs, click at 30 s only, added after the first two judged rounds had
  been seen): 0 blocks on the page, strip at most 18 to 33 ms, first glasses 439 to 497 ms. Without
  the fix (Wc): 429 to 914 ms"

### 8.60 (what did not remove the freeze)

**Title "what did NOT cure the freeze: a worker thread alone, a late start alone, smaller files"**
- **Verdict:** CONFIRMED (W failed L2b and L2c; I failed L2a, L2d and L3; the smaller files kept a
  warm-up over 200 ms on the graphics chip). Suggested word: "remove" instead of "cure", as r20 7.

**"worker on the graphics chip (W): the page's own thread was free (0 blocks)"**
- **Verdict:** CONFIRMED (0 long tasks in all 6 W runs)

**"but the strip still stopped 467 to 567 ms, wishlist clicks waited up to 286 to 417 ms"**
- **Verdict:** CONFIRMED (466.7, 516.6, 566.6; 285.7, 417.3, 357.1 ms)

**"and the live try-on fell to 10 to 21 pictures a second"**
- **Verdict:** PARTLY RIGHT
- **Evidence:** numbers right (10.25 to 20.62 in 6 runs). But r20 3.6c and 6.2 found that the drop
  in its worker modes was its own page loop dropping camera pictures (with the fix, the processor
  worker went from 9.0 to 20.0 to 24.1 to 29.6 a second); the fix was never run with W.
- **Corrected wording:** "and the live try-on ran 10 to 21 pictures a second, at least partly
  because the test page's loop dropped camera pictures while it waited for the worker (r20 3.6c;
  the fix was not tried with W)"

**"the pointer gave only about 0.5 s of warning"**
- **Verdict:** CONFIRMED (497.5 to 514.6 ms in 6 runs)

**"so the 1.7 s warm-up landed on the click itself"**
- **Verdict:** PARTLY RIGHT (small)
- **Evidence:** the one block was 1,718 to 1,837 ms in the 30-s runs; in the 2-s runs the face
  warm-up was 1,959 to 2,092 ms (longest task before the click 1,953 to 2,085 ms).
- **Corrected wording:** "the 1.7 to 2.1 s warm-up"

**"(the click answered 1.56 to 1.98 s late; glasses 3.9 to 4.7 s)"**
- **Verdict:** CONFIRMED (1,558.3 to 1,980.4 ms; 3,882.4 to 4,737.2 ms)

**"Google publishes no smaller runtime"**
- **Verdict:** PARTLY RIGHT
- **Evidence:** r20 3.3 checked only version 1.3.0 of Google's tasks-vision package (the version in
  use), in jsDelivr's file list: two runtime builds of the same size. Other versions not checked.
- **Corrected wording:** "Google's runtime package (version 1.3.0, the one in use) has no smaller
  build"

**"the face bundle without its unused expressions part is 2.80 MB instead of 3.76 MB, with the same
eye positions but the same 1.7 s warm-up on the graphics chip"**
- **Verdict:** CONFIRMED
- **Evidence:** 2,803,152 and 3,758,596 bytes; eye error 2.94 / 8.37 / 12.47 px for both on the 28
  still pictures; warm-up 1,670 to 1,683 ms. Suggested addition (r20 5.2): "re-packed by us from
  Google's parts, not a file Google publishes".

**"the face detector alone (0.23 MB) still warms up 0.81 to 0.83 s"**
- **Verdict:** PARTLY RIGHT
- **Evidence:** 814 to 828 ms on the graphics chip; on the processor 44 to 51 ms.
- **Corrected wording:** "... still warms up 0.81 to 0.83 s on the graphics chip"

**"places the eyes worse (9 in 10 within 12.0 px, against 8.4 px)"**
- **Verdict:** CONFIRMED (graphics chip: 11.99 against 8.37 px; median 4.25 against 2.94 px). On the
  processor the detector gave 8.70 px, inside r20's limit, but its largest error was 28.63 px.

**"and cannot turn the glasses with the head"**
- **Verdict:** PARTLY RIGHT
- **Evidence:** r20's reading of what the model outputs (6 flat points; r20 3.3 and 5.3 label it
  JUDGEMENT), not tested. The two eye points do give the head's tilt within the picture (measured
  roll error median 1.62 degrees); they give no turn sideways or up and down.
- **Corrected wording:** "and gives no 3D points, so the glasses could not follow the head turning
  sideways or up and down (r20's reading of the model's output, not tested)"

**"JUDGEMENT (r20): the warm-up time depends on where the model runs, not on the file size"**
- **Verdict:** PARTLY RIGHT
- **Evidence:** the same face model in a 25% smaller file kept the same 1.7 s. But the detector, a
  different and 94% smaller model, warmed up in 0.82 s on the graphics chip, half the full model's
  time.
- **Corrected wording:** "JUDGEMENT (r20): the warm-up time depends mostly on where the model runs;
  making the same model's file smaller did not shorten it"

### 8.61 (the ways side by side)

**Title "the ways that passed the freeze and speed limits, side by side"**
- **Verdict:** PARTLY RIGHT
- **Evidence:** Wc and Jc also passed the freeze and speed limits (r20 4.4, 4.7, 6.4); the four
  listed are the ones that also kept about today's pictures a second. Wck was run only with the
  click at 30 s and Jck only at 2 s, so each was judged at one click time. All four failed r20's
  limit on the time per picture (8.62).
- **Corrected wording:** "the ways that passed the freeze and speed limits and kept about today's
  pictures a second, side by side (none passed r20's limit on the time per picture, 8.62)", and
  after the numbers "(Wck: click at 30 s only; Jck: click at 2 s only)"

**"Bc (on the page) 434 to 538 ms to glasses, Wck (worker) 439 to 497 ms"**
- **Verdict:** CONFIRMED (Wck: 30-s runs only)

**"Ic (on the page) 556 to 688 ms, Jck (worker) 646 to 693 ms"**
- **Verdict:** CONFIRMED (556.0 to 688.2; 645.8 to 692.6 ms; Jck: 2-s runs only)

**"with these two nothing of the try-on is downloaded and no extra memory is held until the pointer
comes near"**
- **Verdict:** PARTLY RIGHT
- **Evidence:** memory was measured 4 s before the click (before the sign) for Ic (603.4 to 616.1
  MB) and Jc (600.1 to 609.0 MB), not for Jck (2-s runs only, no memory reading). "Nothing
  downloaded" was not measured: r20 4.8 and 8 say no run of a shopper who never comes near was made
  and that it "follows from the code"; in the runs, all 28.6 MB came in the 0.5 s between the sign
  and the click.
- **Corrected wording:** "with these two nothing of the try-on loads until the pointer comes near
  (from the code, not measured: no run without the sign was made); Chrome's memory before the sign,
  measured for Ic: 603 to 616 MB, about as today's page"

**"(Chrome's memory before that, measured for Ic: 603 to 616 MB, as today's page)"**
- **Verdict:** CONFIRMED (today's page 591.7 to 604.9 MB; Ic up to 11 MB more; r20 says "as A")

**"Memory held before the click with Bc: 761 to 782 MB, about 155 to 190 MB more than today's page
(592 to 605 MB)"**
- **Verdict:** CONFIRMED (760.8 to 782.3 MB; differences between extremes 156 to 191 MB; medians
  780.2 - 601.1 = 179 MB)

**"with B on the graphics chip 897 to 913 MB"**
- **Verdict:** CONFIRMED (913.2, 906.6, 897.1 MB)

**Left out:** Wck's memory before the click, 811.6 to 813.9 MB, about 210 MB more than today's page
(medians 813.6 - 601.1 = 212.5). Wck is one of the four ways listed, so it should be given.

### 8.62 (the cost of the processor path)

**Title "though the try-on stays at about 25 to 30 pictures a second on this laptop"**
- **Verdict:** PARTLY RIGHT
- **Evidence:** in the runs of Bc, Ic, Wck and Jck: 24.1 to 30.0. The processor path in a worker
  without the fix (Wc, Jc): 9.0 to 20.6.
- **Corrected wording:** "though in Bc, Ic, Wck and Jck the try-on stays at about 24 to 30 pictures a
  second on this laptop"

**"hand tracker per picture: 22.9 to 31.6 ms on the processor (runs of Bc, Ic, Wck, Jck) against
16.1 to 19.4 ms on the graphics chip (today's page)"**
- **Verdict:** CONFIRMED
- **Evidence:** run medians: Bc 24.2 to 30.0, Ic 22.9 to 27.4, Wck 23.8 to 25.9, Jck 28.7 to 31.6;
  A 16.1 to 19.4 over both click times.

**"the face tracker about the same on both (about 15 to 21 ms)"**
- **Verdict:** PARTLY RIGHT (small)
- **Evidence:** processor 14.9 to 20.7 ms, graphics chip (A) 14.3 to 19.5 ms.
- **Corrected wording:** "(about 14 to 21 ms)"

**"The whole picture, from camera picture to drawn glasses as the page measures it: 27 to 43.5 ms
against 22.2 to 30.1 ms today"**
- **Verdict:** PARTLY RIGHT (numbers CONFIRMED as run medians; the description is wider than the
  measure)
- **Evidence:** app.js: total_ms runs from the start of the page's work on one camera picture
  (line 484) to the end of drawing (line 621). The wait between the camera's capture and that start
  is not in it. In 8.53 (same prototype) the capture-to-drawing time was 45.7 ms against 31.9 ms for
  the whole picture.
- **Corrected wording:** "The whole picture (the page's own work on one camera picture, from taking
  it to the drawn glasses; run medians): 27 to 43.5 ms against 22.2 to 30.1 ms today"

**"So on the processor the 33 ms budget (8.48) is often exceeded"**
- **Verdict:** CONFIRMED
- **Evidence:** the run median was over 33 ms in 12 of 18 runs (Bc 4 of 6, Ic 3 of 6, Wck 3 of 3, Jck
  2 of 3); today's page 0 of 6. My read of the frames: 9 in 10 pictures within 40.0 to 58.5 ms on the
  processor, 39.2 to 56.3 ms on today's page, so today's page also passes 33 ms at 9 in 10.

**"it is still under the about 75 ms felt as 'at the same time' (8.49), the webcam's and the screen's
own delays not included"**
- **Verdict:** PARTLY RIGHT
- **Evidence:** the measured part is under 75 ms (medians 27 to 43.5 ms; 9 in 10 at most 58.5 ms).
  But the wait from the camera's capture to the start of the page's work is also not included, and
  the time from movement to screen was not measured in r19 or r20 (their saved frames hold no
  capture time).
- **Corrected wording:** "the measured part stays under the about 75 ms felt as "at the same time"
  (8.49; 9 in 10 pictures within 59 ms), but the wait from the camera's capture to the page's work
  and the webcam's and screen's own delays are not included: the time from movement to screen was
  not measured"

**"Pictures a second: Bc 24.5 to 29.5, Ic 27.4 to 30.0, Wck 24.1 to 29.6, Jck 25.0 to 27.0, today
26.8 to 29.8"**
- **Verdict:** CONFIRMED (Bc 24.5 to 29.5; Ic 27.38 to 30.0; Wck 24.12 to 29.62; Jck 25.0 to 27.0;
  A 26.75 to 29.75, over both click times)

**"r20's own limit (at most 15% slower per picture than today) failed in every case that removed the
freeze, so no way passed all of its limits"**
- **Verdict:** CONFIRMED (L5 FAIL in Wc, Bc, Jc, Ic, Wck, Jck; A, B, W and I each fail an L2, L3 or L4
  limit)

**Checked line "r20 wrote '29 to 40 ms' and '24.2 to 29.1 ms'; the result file gives the wider
ranges"**
- **Verdict:** CONFIRMED (r20 4.5 gives Bc's hand 24.2 to 29.1 ms; the file has 24.2 to 30.0)

### 8.63 (what the two tests did not answer)

**"only this laptop, Chrome, files from its own disk (... the 'start on a sign of interest' ways are
measured at their best case)"**
- **Verdict:** CONFIRMED (r20 8)

**"a rendered still head; one scripted pointer movement, not real shoppers; touch screens (no pointer
before the tap) not tested"**
- **Verdict:** CONFIRMED (r20 8)

**"switching to the graphics chip after the start ... not tested"**
- **Verdict:** CONFIRMED that it was not tested; but this item is not in r19's or r20's own lists,
  while the Checked line says the rest is "what the tests' own files say they did not do". r20's
  own "Not tried" list (face on the processor with the hand on the graphics chip; the hand on the
  processor in its own worker; a pipelined worker loop) is not given.

**"(where it would help)"**
- **Verdict:** UNSUPPORTED
- **Evidence:** no test and no source. The nearest evidence points the other way: in r19's mode C a
  tracker set up after the first glasses froze the live picture 1.9 to 2.5 s (r19 3.7).
- **Corrected wording:** "switching to the graphics chip after the start not tested (the lead's own
  idea, not in the tests' files; whether it helps is unknown: in r19 a tracker set up after the
  first glasses froze the live picture 1.9 to 2.5 s)"

**"the hand gestures not re-tested on the processor path"**
- **Verdict:** CONFIRMED (r20 8)

**"placement on the processor checked on 28 still rig pictures only (eye error median 2.92 px, 9 in
10 within 9.96 px, against 2.94 and 8.37 px on the graphics chip; eye distance about 70 px)"**
- **Verdict:** CONFIRMED (land-cpu 2.92 / 9.96; land-gpu 2.94 / 8.37; 28 of 28 found; the 70 px is
  r20's text, the JSON gives only ratios)

**"no phone, cheap PC or other browser (outside this R&D stage)"**
- **Verdict:** CONFIRMED (r19 8, r20 8)

**Left out of 8.63 (in the tests' own files, or found by me):**
- Over a real network, the "prepared at page open" ways depend on the download finishing before
  the click. Here the preparation finished within about 0.75 s of the page loading (from the disk),
  which is why even a click 2 s after the page opened got 0.50 to 0.54 s; with 13.7 to 27.7 MB over
  a network that is not measured.
- Ic, Wck and Jck were added after the first two judged rounds had been seen (not blind); Wck was
  run only at 30 s and Jck only at 2 s; they were judged against A runs 15 to 40 minutes earlier.
- No run of a shopper who never comes near "Try on" (r20 8).
- Compression not measured; the 13.7 MB is r18's computed gzip size (r19 8).
- Graphics memory not measured apart from the browser's total (r19 8).
- A real shop page has more script of its own; it could freeze longer or shorter (r19 8).
- Why r19's mode A ran 2.5 times slower when started from the agent's own shell: not found (r19 8).
- Why the screen stops while a worker warms up on the graphics chip: not proven (r20 8).
- The permission prompt itself is not seen in these tests (r19 8).

### S.3 bullet "First glasses in under 1.5 s and under 5 MB"

**"First glasses in under 1.5 s and under 5 MB (target, 10.1)"**
- **Verdict:** CONFIRMED (the same target in 8.54)

**"With the AI prepared on the processor before the click, our prototype's first glasses came 0.43
to 0.54 s after 'Try on' on this laptop"**
- **Verdict:** PARTLY RIGHT
- **Evidence:** 433.7 to 538.1 ms covers the 9 runs of Bc (6) and Wck (3), both prepared when the
  page opened. Not covered: Wc (prepared at page open on the processor in a worker, without the
  fix) 428.7 to 913.6 ms; prepared only on a sign of interest on the processor (Ic, Jc, Jck) 556.0 to
  753.7 ms. The bullet also leaves out that the files came from the laptop's own disk (see the first
  point under "Left out of 8.63").

**"without freezing the shop page (8.59)"**
- **Verdict:** PARTLY RIGHT
- **Evidence:** no stop over the 200 ms limit; on the page, stops of up to 97 ms remain (8.59).

**"the 5 MB target is not met (about 13.7 MB compressed, 8.58)"**
- **Verdict:** CONFIRMED (r18 7.1: 13,705,460 bytes after gzip, computed)

**Corrected bullet:** "First glasses in under 1.5 s and under 5 MB (target, 10.1). On this laptop,
with the files from its own disk and the AI prepared on the processor when the page opened (Bc on
the page, Wck in a worker), our prototype's first glasses came 0.43 to 0.54 s after "Try on", with
no stop of the shop page over the 200 ms limit (8.59); the price is a slower picture (8.62). The
5 MB target is not met (about 13.7 MB compressed, 8.58)."

### S.4 bullet "Our start time (this laptop"

**"(this laptop, files from its own disk, section 8e)"**
- **Verdict:** CONFIRMED

**"nothing prepared before the click, first glasses 4.2 to 4.8 s after 'Try on' (8.56)"**
- **Verdict:** CONFIRMED

**"The owner's idea, the AI prepared in the background before the click: 0.42 to 0.48 s"**
- **Verdict:** PARTLY RIGHT
- **Evidence:** only when the preparation had finished (click 30 s after the page opened); a click
  2 s after the page opened: 2.5 to 3.0 s (8.58).

**"but on the graphics chip the shop page froze about 2 s (8.57, 8.58)"**
- **Verdict:** CONFIRMED (blocks 1.9 to 2.7 s, two per run). Suggested: "froze twice for about 2 s".

**"Prepared on the processor: 0.43 to 0.54 s and no freeze"**
- **Verdict:** PARTLY RIGHT
- **Evidence:** as in S.3: Bc and Wck only (Wc up to 0.91 s); no stop over 200 ms, not none.

**"the cost is the hand tracker at 23 to 32 ms instead of 16 to 19 ms"**
- **Verdict:** CONFIRMED (22.9 to 31.6 against 16.1 to 19.4 ms)

**"each picture 27 to 44 ms instead of 22 to 30 ms"**
- **Verdict:** CONFIRMED (run medians 27.0 to 43.5 against 22.2 to 30.1 ms; the page's own work per
  picture, see 8.62)

**"still about 25 to 30 pictures a second (8.59, 8.62)"**
- **Verdict:** PARTLY RIGHT (24.1 to 30.0, and only in Bc, Ic, Wck and Jck)

**Corrected bullet:** "Our start time (this laptop, files from its own disk, section 8e): nothing
prepared before the click, first glasses 4.2 to 4.8 s after "Try on" (8.56). The owner's idea, the
AI prepared in the background before the click: 0.42 to 0.48 s when the click came after the
preparation had finished (2.5 to 3.0 s for a click 2 s after the page opened), but on the graphics
chip the shop page froze twice for about 2 s (8.57, 8.58). Prepared on the processor when the page
opened (Bc, Wck): 0.43 to 0.54 s and no stop of the shop page over 200 ms; the cost is the hand
tracker at 23 to 32 ms instead of 16 to 19 ms and each picture's work 27 to 44 ms instead of 22 to
30 ms (over r20's own limit of at most 15% slower), still about 24 to 30 pictures a second (8.59,
8.62)."

### 8.54 sentence "its start time was measured later, in section 8e ..."

**"its start time was measured later, in section 8e"**
- **Verdict:** CONFIRMED

**"(4.2 to 4.8 s with nothing prepared"**
- **Verdict:** PARTLY RIGHT (the number is right; its place is not)
- **Evidence:** it stands beside Fittingbox's 3.4 to 4.9 s, measured over the internet; ours came
  with the files from the laptop's own disk (no network time). Without saying so, the two read as
  measured the same way.

**"0.43 to 0.54 s with the AI prepared on the processor before the click)"**
- **Verdict:** PARTLY RIGHT (Bc and Wck, prepared when the page opened; Wc up to 0.91 s)

**Corrected sentence:** "its start time was measured later, in section 8e, with the files from this
laptop's own disk, not over the internet as Fittingbox's (4.2 to 4.8 s with nothing prepared; 0.43
to 0.54 s with the AI prepared on the processor when the page opened, modes Bc and Wck)"

## Round 5 totals (checker v8)

- Claims checked: 90 (8e opening 4; 8.56 6; 8.57 7; 8.58 13; 8.59 9; 8.60 13; 8.61 7; 8.62 9, its
  Checked line included; 8.63 7; S.3 4; S.4 8; 8.54 sentence 3). Counted by
  `scripts/report/checker_v8_count.py` from the Verdict lines of this round.
- CONFIRMED: 61. PARTLY RIGHT: 28. WRONG: 0. UNSUPPORTED: 1 ("where it would help", 8.63).
- Left out (no verdict, to be added): Wck's memory (8.61); nine items in 8.63.

## Corrections the lead must make (docs/07)

1. 8e opening: "All runs valid, none failed" -> "All judged runs valid, none failed (r19: 18; r20:
   54 shop-page runs and 15 model checks)", with r19's failed design run and the unexplained slow A
   named; the limits sentence as corrected above (r19 after one smoke run; Ic, Wck, Jck not blind).
2. 8.57 title: "about 9 to 10 times faster than with nothing prepared (8.56)", click 30 s after the
   page opened, files from disk; Fittingbox's 3.4 to 4.9 s marked as measured over the internet,
   not the same way. Add the 12 combination runs and the unseen permission prompt to the camera
   sentence.
3. 8.58: "because the click landed inside a warm-up" -> "because the preparation was not finished
   ..."; "28.6 MB downloaded" -> "27.7 MB of try-on files"; Checked line: two stops per run now
   re-read (checker v8).
4. 8.59: title without "cure" and "no longer freezes" (no stop over the 200 ms limit); Bc "76 to 97
   ms" and "50 to 85 ms"; Wck described with its fix, 30 s only, not blind; Wc's 429 to 914 ms given.
5. 8.60: W's 10 to 21 pictures a second partly the test loop; "1.7 to 2.1 s"; runtime "version
   1.3.0"; the smaller bundle re-packed by us; the detector's 0.81 to 0.83 s "on the graphics chip";
   "cannot turn" -> "no turn sideways or up and down (r20's reading, not tested)"; the JUDGEMENT
   with "mostly".
6. 8.61: title (also kept today's pictures a second; none passed the per-picture limit); Wck 30 s
   only, Jck 2 s only; "nothing downloaded" from the code, not measured; Jck's memory not measured;
   add Wck's memory 812 to 814 MB.
7. 8.62: title "in Bc, Ic, Wck and Jck ... about 24 to 30"; face "about 14 to 21 ms"; "whole picture"
   = the page's own work on one picture; the 75 ms sentence as corrected.
8. 8.63: replace "(where it would help)"; fix the Checked line; add the nine left-out items.
9. S.3 and S.4 bullets and the 8.54 sentence: replace with the corrected wording above.

## Round 5: not done, not checked

- Nothing re-run: no prototype run, no Chrome. Screenshots in `results/proto/preload/shots/` not
  opened.
- Not re-checked: Fittingbox's 3.4 to 4.9 s and 0.7 to 2.4 MB (8.54, checked in docs/06); target
  10.1 itself; r18's gzip computation (read, not recomputed); r19 and r20 numbers outside the text
  in scope (mode C, the smoke runs, r20's per-run machine load).
- The per-run memory and fps of r19 were read from its summary file only, not from shop-log frames.
- `work/lead_check_r20.txt` not opened, as asked.
- Nothing on D: opened or changed. Only this section of docs/09 written; three read-only scripts
  added in `scripts/report/` (dump, extra, p90) plus one that counts the verdicts (count), and
  three outputs in `work/`.

FINISHED 09:21 (clock read 09:21:18 before writing this line)

## Round 6: checker v9 on r21 (real frame to 3D model)

Started 2026-12-12 21:26:27 (clock). Checker v9, an AI agent that did not write r21, did not run any
of its methods and is not monitor A or B. Writing began 21:26:50 (clock). Work in progress: this
section is written as the checks are done; the totals and the corrections list come at the end.

What is checked: `docs/research/r21-frame-to-3d.md` (1,013 lines, status FINISHED 21:24, with the
lead's correction to S.5, dated 21:30 in its text; the file's last write is 21:27:41, so that time was
probably not read from the clock), sections S, R, W, N and C and the numbers in P and E that S or R
rely on; the desk research quotes against `work/pages/`; an independent re-measure of three judging
results; the cheating checks; the clean-up against the disk. I edited nothing in the r21 file.

How (tools of this round, all read-only on r21's files; kept in `scripts/report/` at the end):
- `checker_v9_remeasure.py`: my own geometry measure, written from P.6's text before I read
  `measure.py`. It does not import `measure.py` or `glb_io.py`; it has its own GLB reader. Same rule
  as r21: 200,000 points per surface by area, rigid fit without scaling (trimmed ICP, pairs at 5 mm
  or more ignored, 30 rounds), whole model, true points hidden inside another closed true part left
  out of the recall side (P.8 change 2; my own ray-parity test). Distances in two ways: to a dense
  sample of 1,500,000 points (as r21) and exactly to the triangles.
- `checker_v9_lens_width.py`: the true J1's lens width and bridge from the geometry.
- `checker_v9_limits.py`: re-applies P.7's limits to the raw numbers of all 35 `summary_v2.json`
  files and reads all 36 judging time files.
- `checker_v9_quotes.py`: searches quotes in `work/pages/`.

### Re-measurement (brief item 3)

**3a. Three judging results measured again with my own script (between clock reads 21:26:50 and 21:38:04).**
- **M1 J1 clean** (`results/frame3d/m1/judging/clean/J1.glb` against `gt/J1/J1.glb`): mine Chamfer
  0.204 mm, H95 0.774, max 2.453, F@0.5 0.894, F@1 0.974 (precision@1 0.968, recall@1 0.980); fit
  0.157 degrees, shift (-0.10, +0.41, -0.09) mm. r21 v2 (`eval/m1_judging_clean_J1/summary_v2.json`):
  0.204, 0.772, 2.443, 0.896, 0.974 (0.969 / 0.979); fit 0.19 degrees, (-0.12, +0.42, -0.10).
- **M2b J2 backlit** (clean lighting): mine 0.602, 1.351, 3.970, 0.402, 0.848; r21 v2 0.601, 1.356,
  3.939, 0.403, 0.849.
- **M4 J1 clean**: mine 4.620, 15.386, 35.621, 0.119, 0.220 (fit 3.01 degrees, shift (4.17, 0.06,
  5.07) mm); r21 v2 4.626, 15.39, 35.749, 0.121, 0.222 (3.07 degrees, (4.28, 0.04, 5.12)).
- Size of the difference: Chamfer at most 0.006 mm, H95 at most 0.005 mm, F-scores at most 0.002,
  maximum distance at most 0.13 mm. This is sampling noise; it changes no pass or fail.
- With exact point-to-triangle distances instead of a dense sample, Chamfer falls by 0.026 mm on
  M1 J1 (0.178), 0.005 on M2b J2 (0.596) and 0.004 on M4 J1 (4.615); F-scores move by at most 0.002.
  So r21's sampled measure adds about 0.03 mm to small Chamfer values: it makes results slightly
  worse, not better. M1 J1 clean passes the 0.25 mm Chamfer limit either way.
- Hidden-point rule: my test finds 8.85% of J1's true sample hidden (r21: 8.93%, `true_hidden_share`)
  and 6.95% of J2's (r21: 6.86%). Without that rule, M1 J1's F@1 would be 0.972 (not 0.974) and M4
  J1's Chamfer 4.44 (not 4.63): the rule changes little.
- Floor check of my script: J1 against itself, exact distances, Chamfer 0.003 mm, F-scores 1.0.
- **Verdict on "r21's v2 geometry numbers can be reproduced": CONFIRMED** for these 3 runs.

**3b. Lens width A of the true J1.**
- Printed 52-18-140; P.2 says true lens width +0.3, bridge -0.2, temple +0.8; `gt/J1/truth.json`:
  true_A_mm 52.3, true_DBL_mm 17.8, true_temple_path_mm 140.8.
- My measurement of `gt/J1/J1.glb`: lens parts 52.300 mm wide each, gap between them 17.800 mm; the
  visible lens opening of the rims (seen from the front, 0.05 mm grid) 52.150 mm wide, gap 17.950
  mm, centre distance 70.100 mm. r21's measure gives the true model A 52.15 and DBL 17.95
  (`dims_true` in every J1 summary): equal to mine.
- Why two numbers: `gt_frames.py` line 165 cuts the rim's inner edge 0.05 mm inside the lens outline
  (the "groove"), on both sides, and the grid takes another 0.05 mm.
- **Verdict on P.2 "J1: lens width +0.3, bridge -0.2, temple +0.8": CONFIRMED** for the lens shape.
  Note for readers: by P.6's own rule (the visible opening) the true J1 is +0.15 mm (A) and -0.05 mm
  (DBL) off the printed size. Errors are always reconstruction minus true model under the same rule,
  so no result changes.
- Found while checking: P.6 says the temple rule (from 15 mm behind the front) makes "the true
  model's number ... smaller than its printed temple length". The floor files show the opposite for
  3 of the 6 frames made in code: J1 142.65 mm (printed 140), J3 146.12 (145), T1 141.03 (140); it
  is smaller for J2 141.26 (145), T2 137.59 (140), T3 144.28 (145) (`floor/<ID>_vs_itself_v2.json`,
  `dims_true.temple_L15`). **Verdict: WRONG** as a general statement. It changes no result (the
  temple error is reconstruction minus true model under the same rule).

**3c. Pass limits (P.7) applied correctly; "0 of 35 passed".**
- I re-applied every P.7 limit to the raw numbers of the 35 `summary_v2.json` files (dimensions,
  Chamfer, H95, both F-scores, components, IoU and SSIM per view, and the 10-minute time limit from the
  time files, which r21's `summarize.py` does not test). Result: 0 of 35 pass. My per-limit verdicts
  equal r21's `checks` in every run; the only differences are labels ("FAIL (not measurable)" for
  "FAIL", "n/a" for rimless rim and front depth).
- The judging runs number 36, not 35: 36 time files, of which M1 J2 degraded has exit 1 and no 3D
  file. So the exact count is "0 of 36 judging runs passed: 35 measured, 1 failed with no file".
- **Verdict on "no run met every limit (35 of 35 judged runs PASSED ALL: no)" (R.7, W): CONFIRMED**,
  with the wording note above.
- Found while checking (records): the CSV files that R cites are incomplete.
  `scripts/frame3d/results_blocks.py` line 54 rewrites `<method>_judging_summary_v2.csv` with only
  the conditions of its last call. On disk now: m1 7 of 7 measured rows; m2 4 of 8 (clean only); m2b
  4 of 8 (backlit_degraded only); m4 4 of 8 (degraded only); m5 2 of 4 (degraded only). The complete
  record is the 35 `eval/*/summary_v2.json` files and `methods_overview_v2.json` (it has all of
  them). The lead's S.5 correction says "the lead re-read the clean rows of the CSV files": the m2b,
  m4 and m5 CSV files have no clean rows.

### Section S (summary for the owner), claim by claim

Numbers below come from the 35 `results/frame3d/eval/*_judging_*/summary_v2.json` files (read by
`checker_v9_limits.py`), unless another file is named.

**1. "Everything measured below is on SYNTHETIC renders of 7 known 3D frames, not on real photos"**
- **Verdict:** CONFIRMED
- **Evidence:** P.1, P.2; every input is a render (`results/frame3d/renders/`, `cameras.json`).

**2. "'Pass' means every limit of P.7 (ISO 12870: lens width and bridge ±0.5 mm, temple ±2 mm; my own limits for the rest)"**
- **Verdict:** CONFIRMED
- **Evidence:** `work/pages/cdn.standards.iteh.ai/iteh-ISO-12870-2016-sample.txt` lines 326 to 332.

**3. S.1 "SOURCE: the market uses three inputs: 2 product photos (Fittingbox Basic, ...), a studio turntable with a backlit background and a calibration target (Fittingbox's patent; about 3 weeks per order), or the maker's CAD drawings"**
- **Verdict:** PARTLY RIGHT
- **Evidence:** the quotes are in the saved pages ("about 30 seconds" and "cannot ensure quality
  rendering for thin-framed or rimless glasses" in `fittingbox.com/fittingbox-3d-from-photo.html`;
  "backlit neutral background" and the calibration spheres in
  `patents.google.com/gpatents-US9357204B2.html`). But (a) Fittingbox's own pages are COMPANY CLAIM,
  as D.1 labels them, not SOURCE; (b) "the market uses three inputs" is r21's own JUDGEMENT (D.1's
  last bullet), drawn mostly from one vendor; (c) "3 weeks" is Fittingbox's Standard/Premium service
  ("usually requires 3 weeks after reception of the frames", `fittingbox-3d-digitization.html`); the
  patent gives no time, and the source says after the frames arrive, not "per order".
- **Corrected wording:** "JUDGEMENT from D.1: the market uses three inputs: 2 product photos
  (Fittingbox Basic, COMPANY CLAIM: "about 30 seconds", "cannot ensure quality rendering for
  thin-framed or rimless glasses"), a studio turntable with a backlit background and a calibration
  target (SOURCE: Fittingbox's patent US9357204B2; Fittingbox's studio service "usually requires 3
  weeks after reception of the frames", COMPANY CLAIM), or the maker's CAD drawings (Fittingbox
  Premium from CAD, COMPANY CLAIM)."

**4. S.1 "Real size: one caliper width measurement 'to two decimal places' (Fittingbox), or the calibration target."**
- **Verdict:** CONFIRMED (label: COMPANY CLAIM for Fittingbox's requirement, SOURCE for the patent)
- **Evidence:** `fittingbox.com/fittingbox-frame-width-measurement.html` ("to two decimal places");
  `fittingbox-vto-photography-requirements.html` ("A caliper measurement of the frame width is
  required in order to scale the 3D model to real-life dimensions").

**5. S.1 "MEASURED here: 3 product photos + the printed size were enough for M1 to get lens width and bridge within ±0.5 mm on some frames (R.1)"**
- **Verdict:** CONFIRMED
- **Evidence:** both within ±0.5 mm in 3 of 7 measured M1 runs: J1 clean (A -0.08, DBL +0.10), J1
  degraded (-0.08, +0.10), J3 clean (-0.33, -0.19).

**6. S.1 and S.2 "a lit turntable (49 photos) lost thin silver rims and all clear lenses (R.2)"**
- **Verdict:** CONFIRMED
- **Evidence:** M2 J2 clean and degraded: rim_L and rim_R "missing" (coverage 0.185 and 0.215 on
  clean); M2 J1 clean lens coverage 0.109 / 0.113, J2 0.019 / 0.020.

**7. S.1 "a BACKLIT turntable kept the thin rims (E.3, R.3)"**
- **Verdict:** CONFIRMED
- **Evidence:** M2b J2 backlit and backlit_degraded: rim_L, rim_R "present".

**8. S.1 and S.2 "feature matching found surface points on only 3 to 10% of a frame (E.4)"**
- **Verdict:** CONFIRMED
- **Evidence:** `results/frame3d/m3/judging/<cond>/<ID>_m3_eval.json`, coverage_1.0 0.0295 to 0.1011.

**9. S.2 "no method met every limit on any judging frame"**
- **Verdict:** CONFIRMED
- **Evidence:** 3c above (0 of 35 measured runs pass; the 36th run made no file).

**10. S.2 "Closest: M1 ... on the frames made by me: Chamfer 0.20 to 0.34 mm, F@1 0.96 to 0.97 (v2, R.1b)"**
- **Verdict:** CONFIRMED
- **Evidence:** M1 J1 to J3, both conditions: Chamfer 0.204 to 0.339 mm, F@1 0.958 to 0.974. Note:
  the 0.25 mm Chamfer limit is met in 3 of these 5 runs (J1 clean, J2 clean, J1 degraded).

**11. S.2 "but nose pads never right, arms too long by up to 6 mm"**
- **Verdict:** CONFIRMED
- **Evidence:** nose_pads "distorted" or "missing" in all 7 M1 runs; temple errors -0.83 to +6.14 mm.

**12. S.2 "it failed on the thin silver frame with noisy photos and was poor on the Khronos aviator (F@1 0.63)"**
- **Verdict:** CONFIRMED
- **Evidence:** `results/frame3d/m1/judging/degraded/J2_time.json` exit 1, `logs/r21-judging-m1.log`
  lines 38 to 41; M1 J4 F@1 0.625 (clean), 0.622 (degraded).

**13. S.2 "Visual hulls get the outline almost exactly (silhouette IoU 0.95 to 0.98 with the backlit capture) but not the depth of the front (+2.4 to +2.6 mm on J1) and give lumpy surfaces"**
- **Verdict:** CONFIRMED
- **Evidence:** M2b minimum IoU per run 0.953 to 0.979; front depth on J1: M2 +2.41 / +2.56, M2b +2.37
  / +2.58; lumpy surfaces: I opened `results/frame3d/sheets/final_J1.png` (M2, M2b, M5 bumpy).

**14. S.2 "Adding lenses into the hull's openings (M5) fixed the clear-lens case on J1 (F@1 0.735 -> 0.956, both v2)"**
- **Verdict:** PARTLY RIGHT
- **Evidence:** the numbers are right (M2 J1 clean 0.735, M5 J1 clean 0.956). "Fixed" reads as solved,
  but M5 J1 still fails Chamfer (0.389 mm, limit 0.25), F@0.5 (0.759, limit 0.80), B, front width,
  front depth, rim thickness, temple, components and SSIM.
- **Corrected wording:** "Adding lenses into the hull's openings (M5) put the missing clear lenses
  back on J1 (F@1 0.735 -> 0.956, Chamfer 1.824 -> 0.389 mm, both v2), still above the 0.25 mm
  Chamfer limit."

**15. S.2 "Single-photo AI (M4, TripoSR): far off on every judging run (Chamfer 3.3 to 23.9 mm, F@1 at most 0.25; R.5)"**
- **Verdict:** CONFIRMED
- **Evidence:** M4 Chamfer 3.260 to 23.917 mm, F@1 0.023 to 0.246. My own re-measure of M4 J1 clean
  gives 4.620 mm and 0.220 (r21 4.626, 0.222).

**16. S.2 "SOURCE: research agrees that thin, texture-less, shiny or transparent parts are the hard part (desk-b C4, D1 to D5)"**
- **Verdict:** CONFIRMED
- **Evidence:** quotes found: "significant noise and missing parts" (`arxiv.org/arxiv-html-2408.05402-
  thin-eyeglasses.html`), "lack of features, thin elements, and severe self-occlusions"
  (`geometry.cs.ucl.ac.uk/ucl-wire-art-reconstruction.html`), "cannot model reflective objects"
  (`arxiv.org/arxiv-html-2408.00653-sf3d.html`), "transparent or reflective objects"
  (`www.3dnatives.com/3dnatives-aesub-spray.html`).

**17. S.3 "SOURCE: ISO 12870:2016 allows a real frame ±0.5 mm on lens width and bridge and ±2 mm on temple length against its own marking, so a printed size cannot give better than that."**
- **Verdict:** CONFIRMED (the second half is r21's reasoning from the clause)
- **Evidence:** ISO sample lines 327 to 332 ("tolerances shall apply to the marked dimensions").

**18. S.3 "with the printed A + DBL as the scale (M1), lens width was within ±0.5 mm on 4 of 7 measured runs and the bridge on 5 of 7"**
- **Verdict:** CONFIRMED
- **Evidence:** A: -0.08, +0.68, -0.33, -0.85, -0.08, +0.05, -0.58 (4 within); DBL: +0.10, -0.70, -0.19,
  +0.10, +0.10, -0.52, -0.45 (5 within). The 8th run (J2 degraded) made no file.

**19. S.3 "the lit hull (M2) had lens width and bridge within ±0.5 mm on 1 of 8 runs (J1 clean: -0.40, +0.45; not measurable on 6 of 8 ...)"**
- **Verdict:** CONFIRMED
- **Evidence:** M2: J1 clean -0.40 / +0.45; J1 degraded -0.85 / +0.95; the other 6 A = null.

**20. S.3 "the backlit hull (M2b) had lens width within ±0.5 mm on 2 of 8 runs and the bridge on 2 of 8 (both J1: -0.30 and +0.40 mm); the lens parts were 0.9 to 3.2 mm too wide on J2 and J3, and on J4 the lens split failed (A -39 mm)"**
- **Verdict:** CONFIRMED
- **Evidence:** M2b A: J1 -0.30 (both conditions), J2 +2.86 / +3.22, J3 +0.89 / +2.78, J4 -38.96 / -33.10;
  DBL J1 +0.40 (both).

**21. S.3 "with TripoSR's own camera assumption the size was about 12% small on the tuning frame"**
- **Verdict:** PARTLY RIGHT
- **Evidence:** `results/frame3d/m4/tuning/base/clean/T1_compare_v2.json`: front width -16.73 of 128.69
  mm (13%), temple -18.34 of 141.03 (13%), overall depth -15.48 of 150.79 (10%), lens width A -10.95
  of 50.05 (22%); the printed-size run had to scale by 1.2433 to fit the lens spacing
  (`m4/tuning/printed/clean/T1_m4.json`). One frame only (T1).
- **Corrected wording:** "with TripoSR's own camera assumption the frame came out 10 to 13% too small
  overall and 22% too small in lens width on the one tuning frame measured (T1)."

**22. S.3 "SOURCE (not tested by us): Fittingbox scales its photo-made models from one caliper width 'to two decimal places' (desk-a 1.11)"**
- **Verdict:** PARTLY RIGHT (label)
- **Evidence:** quote found (`fittingbox.com/fittingbox-frame-width-measurement.html`); it is
  Fittingbox's own instruction: D.1 labels it COMPANY CLAIM.
- **Corrected wording:** "COMPANY CLAIM (not tested by us): Fittingbox scales ..."

**23. S.3 "its patent gets real size from calibration spheres of known diameter (desk-a 1.6)"**
- **Verdict:** CONFIRMED
- **Evidence:** "a calibration target composed of colored metallic spheres with a precisely known
  diameter" in `patents.google.com/gpatents-US9357204B2.html`.

**24. S.3 "JUDGEMENT: measuring size in the capture and then checking the model against the printed size automatically (P.6's script does that) looks like the right order; neither a caliper nor a calibration target was tried here."**
- **Verdict:** PARTLY RIGHT
- **Evidence:** labelled JUDGEMENT and NOT TRIED, correctly. But "P.6's script does that" is more than
  the script does: `measure.py` measures A, DBL and temple of any model and compares them with the
  TRUE model, not with the printed size.
- **Corrected wording:** "(P.6's script measures A, DBL and temple of any model, so such a check
  could be built on it)".

**25. S.4 "glTF 2.0 has what frames need (...), and three.js r160 renders all of them (desk-a 3.2 to 3.13)"**
- **Verdict:** CONFIRMED
- **Evidence:** `scripts/frame3d/web/vendor/three.module.min.js` line 6 `const t="160"`;
  `GLTFLoader.js` lines 493 to 501 and 753 to 1118 handle clearcoat, ior, transmission,
  iridescence, volume; no dispersion handler found.

**26. S.4 "every file made here loaded and rendered"**
- **Verdict:** CONFIRMED
- **Evidence:** all 35 judging folders have a `render.log` with the 8 held-out images and no failure.

**27. S.4 frame colours and lens tints (M1 black acetate and silver close; gun-metal 0.85 against 0.42; lens tint J3 too light from lit photos; M2b J3 (0.70, 0.59, 0.44) against (0.68, 0.50, 0.32); clear lenses false grey; dark aviator lenses clear (M2b) or flat grey (M1))**
- **Verdict:** CONFIRMED
- **Evidence:** `results/frame3d/materials_m1.json` (J1 (0.020, 0.017, 0.017) vs (0.030, 0.025, 0.025);
  J2 (0.890, 0.890, 0.90) vs (0.88, 0.88, 0.90); J3 frame 0.854 vs 0.42; J3 lens (0.996, 0.817, 0.583)
  vs (0.682, 0.500, 0.319)); `m2b/judging/backlit/J3_m2b.json` (0.701, 0.593, 0.443); J1 and J2 0.818;
  J4 (1.0, 1.0, 1.0). M1's flat grey J4 lenses: SEEN by r21 and monitor A, not opened by me.

**28. S.4 "No method rebuilt logos, patterns or iridescence"**
- **Verdict:** CONFIRMED
- **Evidence:** `m1_parametric.py` writes only clearcoat, transmission, ior and volume (lines 443 to
  452); M2, M2b, M4, M5 give one colour (R.2, R.3, R.5).

**29. S.4 "held-out SSIM stayed 0.71 to 0.97"**
- **Verdict:** PARTLY RIGHT
- **Evidence:** per-view SSIM over all 35 runs (140 views): 0.711 to 0.979.
- **Corrected wording:** "held-out SSIM stayed 0.71 to 0.98".

**30. S.4 "JUDGEMENT: 'realistic' materials were not reached; the format is not the limit, estimating the parameters is."**
- **Verdict:** CONFIRMED (labelled JUDGEMENT; supported by items 25 to 28)

**31. S.5 "every method except M3 wrote a GLB in metres that loads and renders in three.js r160"**
- **Verdict:** CONFIRMED
- **Evidence:** 35 render logs; my reader of three of the files gives sizes in mm that match r21 after
  multiplying metres by 1000. (One M1 run, J2 degraded, made no file; R.1 says so.)

**32. S.5 "M1's parts are all watertight and separate (frame, lenses, arms, hinges)"**
- **Verdict:** CONFIRMED
- **Evidence:** `faults` in the 7 M1 summaries: every part watertight; the front part in 3 pieces in 4
  of 7 runs (W.2 says so).

**33. S.5 "hull files are one watertight part each (M2: in 3 to 16 separate pieces), with lenses separate only in M2b and M5"**
- **Verdict:** PARTLY RIGHT
- **Evidence:** M2: one part "hull", 3 to 16 pieces (correct). M2b and M5 files have three parts
  (frame hull, lens_L, lens_R) where lenses were made: M2b's frame hull is in 1 to 12 pieces and its
  lens parts in 1 to 3; M5's hull in 3 to 16; M5 on J2 has no lens parts.
- **Corrected wording:** "hull files have one watertight hull part (M2: 3 to 16 separate pieces; M2b:
  1 to 12; M5: 3 to 16); M2b and M5 add separate lens parts where lenses were found (not M5 on J2)".

**34. S.5 "None met the Khronos mobile web budget of 3 MB and 150,000 triangles"**
- **Verdict:** WRONG (already marked WRONG by the lead at 21:30)
- **Evidence:** 12 of 35 files are within both: all 8 M4 (130,036 to 1,064,512 bytes, 5,322 to 44,308
  triangles), M2 J2 clean and degraded (1,434,872 / 59,732; 916,712 / 38,120), M5 J2 clean and
  degraded (1,435,252 / 59,732; 917,092 / 38,120).

**35. S.5 sizes "M1 5.9 to 13.6 MB, M2 0.9 to 14.4 MB, M2b 7.1 to 16.1 MB, M5 up to 47.5 MB (1.98 million triangles)"; "Reducing triangles was NOT TRIED"**
- **Verdict:** CONFIRMED
- **Evidence:** bytes from the summaries; no simplification script in `scripts/frame3d/`.

**36. S.5 lead's correction (21:30): "12 of the 35 judging files met the 3 MB / 150,000-triangle budget: all 8 of M4 (0.13 to 1.06 MB, 5,322 to 44,308 triangles; R.5 says the same), and the J2 runs of M2 ... and of M5 ... None of the usable shapes (M1, M2b, M5 on J1) met the budget. ... the lead re-read the clean rows of the CSV files."**
- **Verdict:** PARTLY RIGHT (every number right; two side remarks not)
- **Evidence:** the counts and sizes are right (item 34). But R.5's "Usable file" line gives the older
  ranges "0.18 to 1.03 MB, 7,292 to 42,716 triangles" (clean runs only), so it does not "say the
  same"; and the CSV files of m2b, m4 and m5 hold no clean rows (3c), so the clean rows of those
  three were not in the CSV files.
- **Corrected wording:** "(R.5 says they are inside the budget; its ranges were written before the
  degraded runs)"; "Source: the 35 `eval/*_judging_*/summary_v2.json` files (the `_v2.csv` files of
  m2, m2b, m4 and m5 are incomplete)."

**37. S.6 "the same script measures the true and the made model: Chamfer, 95th-percentile and maximum distance, F-score at 0.5 and 1 mm after a rigid fit without scaling; 8 dimensions in mm; a component checklist by surface coverage; silhouette IoU and SSIM on 4 views no method saw"**
- **Verdict:** CONFIRMED
- **Evidence:** `measure.py` lines 395 to 445 (rigid fit `icp()` lines 277 to 296, no scale);
  `capture_io.py` line 30 removes the held-out cameras; my own re-measure reproduces the geometry.

**38. S.6 "(1) the measure itself needs a floor test (true model against itself) and that test found a bug in my own code (P.8 change 3)"**
- **Verdict:** PARTLY RIGHT (credit)
- **Evidence:** P.8 change 3 itself says "found by the lead's checker"; monitor A round 1 (S1) found
  that the cited floor numbers did not match the floor file and traced the cause.
- **Corrected wording:** "the floor test (true model against itself) showed a bug in my own code,
  which the lead's checker noticed (P.8 change 3)".

**39. S.6 "(2) SSIM was high (0.955) on a model whose rims were missing (M2 J2) while silhouette IoU was 0.108"**
- **Verdict:** CONFIRMED
- **Evidence:** M2 J2 clean min SSIM 0.955, min IoU 0.108, rims "missing".

**40. S.6 "(3) ... the gap between an aviator's two bridge bars was read as a lens opening (MEASURED: a box x -18.3 to +18.3 mm, y 40.3 to 55.5 mm ...)"**
- **Verdict:** CONFIRMED
- **Evidence:** `eval/m2_judging_clean_J4/geometry_dims_components_v2.json` lines 96 to 103: box
  [-18.30, 40.27, 18.30, 55.47], from "opening".

**41. S.6 "For REAL frames the same measures need a reference shape (...): none was available here"**
- **Verdict:** CONFIRMED (P.1; no real frame or scan in the project)

### Section R (judging results)

**42. R heading: "Numbers come from `results/frame3d/eval/<method>_judging_<condition>_<ID>/summary.json` and `results/frame3d/<method>_judging_summary.csv`"**
- **Verdict:** PARTLY RIGHT
- **Evidence:** the v2 numbers that R now uses are in `summary_v2.json` (v1 in `summary.json`); the
  `<method>_judging_summary_v2.csv` files are incomplete (3c: m2 4 of 8 rows, m2b 4 of 8, m4 4 of 8,
  m5 2 of 4), because `results_blocks.py` line 54 rewrites the CSV per call.
- **Corrected wording:** "Numbers come from `.../summary_v2.json` (v1 numbers, where marked, from
  `summary.json`) and `results/frame3d/methods_overview_v2.json`; the `_v2.csv` files of m2, m2b, m4
  and m5 hold only the last condition summarised."

**43. R.1 and R.1b: every number of the 7 M1 runs (time, Chamfer, H95, max, F-scores, 8 dimension errors, components, IoU and SSIM, bytes, triangles, failed limits), v1 and v2**
- **Verdict:** CONFIRMED
- **Evidence:** v2: `m1_judging_summary_v2.csv` (complete for m1) and the 7 `summary_v2.json`; v1: the
  same numbers in `logs/r21-judging-m1.log` lines 5 to 50 (e.g. J1 clean 0.219 / 0.847 / 2.504 /
  0.877 / 0.970). My own re-measure of J1 clean: 0.204 / 0.774 / 2.453 / 0.894 / 0.974. The failed-limit
  lists equal my recomputation.

**44. R.1 "M1 J2 degraded: FAILED. Error: 'lens openings not found in the front photo (found [])'; no 3D file"**
- **Verdict:** CONFIRMED
- **Evidence:** `logs/r21-judging-m1.log` lines 39 to 41; `m1/judging/degraded/J2_time.json` exit 1;
  no `eval/m1_judging_degraded_J2`.

**45. R.1 "5.9 to 13.6 MB and 243,616 to 566,540 triangles: 2 to 4.5 times the 3 MB budget and 1.6 to 3.8 times the 150,000 triangle budget"**
- **Verdict:** CONFIRMED (13.60 / 3 = 4.5; 566,540 / 150,000 = 3.8)

**46. R.1 materials (J1, J2, J3 frame colour, J3 lens transmission)**
- **Verdict:** CONFIRMED (`materials_m1.json`, item 27)

**47. R.2: the 8 M2 blocks and "Usable file" (pieces 16, 8, 4, 15; 3, 16, 4, 16; 0.9 to 14.4 MB; 38,120 to 600,220 triangles)**
- **Verdict:** CONFIRMED
- **Evidence:** spot-checked against the summaries: J1 clean 1.824 / 10.979 / 19.504 / 0.566 / 0.735,
  A -0.40, B -0.98, DBL +0.45, IoU 0.509, 8,967,620 bytes; J2 clean 7.362, IoU 0.108; J3 clean 0.758 /
  0.700; J4 clean 1.571 / 0.409, rim +50.63; J2 degraded temple -34.48, IoU 0.067; pieces as written.

**48. R.3: the 8 M2b blocks, lens tint, usable file (7.1 to 16.1 MB, up to 5.4 times)**
- **Verdict:** CONFIRMED, one omission
- **Evidence:** J1 1.180 / 0.615, A -0.30, DBL +0.40, IoU 0.974; J2 0.601 / 0.849, A +2.86; J3 0.610 /
  0.850; J4 1.398 / 0.451, A -38.96, SSIM 0.714; my re-measure of J2: 0.602 / 0.848. Omission: the J4
  backlit block does not list nose pads, which are "distorted" in its summary (monitor A saw this too).

**49. R.4: M5's 4 blocks and "Against M2 alone on the same 3D hull (R.2, J1 clean, both v2): Chamfer 1.824 -> 0.389 mm, F@1 0.735 -> 0.956, IoU min 0.509 -> 0.965"**
- **Verdict:** CONFIRMED
- **Evidence:** M5 J1 clean 0.389 / 0.956, IoU 0.965, 47,530,292 bytes, 1,980,310 triangles; J2 clean
  7.362 / 0.336; J1 degraded 0.432 / 0.944; J2 degraded 7.801 / 0.300.

**50. R.5: the 8 M4 blocks**
- **Verdict:** CONFIRMED
- **Evidence:** e.g. J1 clean 4.626 / 15.39 / 35.749 / 0.121 / 0.222, A +0.52, B -4.02, DBL +1.25; J2 clean
  23.917 / 0.046; J4 degraded 4.351 / 0.234, 1,064,512 bytes, 44,308 triangles.

**51. R.5 heading "(written 20:52; degraded runs still running)" and the time note "the clean runs took 135 to 154 s and the last two 67 s"**
- **Verdict:** PARTLY RIGHT (stale)
- **Evidence:** all 8 runs finished (time files 20:26 to 21:05); clean runs 138.3 to 153.8 s; 135.4 and
  130.7 s are J1 and J2 degraded; J3 and J4 degraded 67.0 and 66.8 s.
- **Corrected wording:** "judged 20:23 to 21:06 (all 8 runs)"; "the clean runs took 138 to 154 s, J1
  and J2 degraded 135 and 131 s, J3 and J4 degraded 67 s".

**52. R.5 "Usable file: small (0.18 to 1.03 MB, 7,292 to 42,716 triangles: inside the web budget), one watertight part (in 1 to 25 pieces: J1 2, J2 17, J3 25, J4 1, J1 degraded 1)"**
- **Verdict:** PARTLY RIGHT (written before the last three runs)
- **Evidence:** all 8: 130,036 to 1,064,512 bytes, 5,322 to 44,308 triangles; pieces J1 2, J2 17, J3 25,
  J4 1, J1 degraded 1, J2 degraded 26, J3 degraded 18, J4 degraded 1.
- **Corrected wording:** "small (0.13 to 1.06 MB, 5,322 to 44,308 triangles: inside the web budget),
  one watertight part in 1 to 26 pieces (J1 2, J2 17, J3 25, J4 1; degraded J1 1, J2 26, J3 18, J4 1)".

**53. R.0 "All 35 judging runs now have summary_v2.json; the 16 tuning 3D files ... The tuning numbers moved by at most 0.03 mm Chamfer and 0.02 in F-score"**
- **Verdict:** CONFIRMED
- **Evidence:** 35 `summary_v2.json`; 16 tuning files in `logs/r21-cleanup-list.txt`; my comparison of
  the 12 tuning `_compare.json` / `_compare_v2.json` pairs: largest Chamfer change 0.027 mm, largest
  F-score change 0.017 (`checker_v9_extra.py`).

**54. R.7 the Chamfer / F@1 pairs and times of all methods (v2)**
- **Verdict:** CONFIRMED
- **Evidence:** equal to the summaries and `methods_overview_v2.json`; times M1 1.0 to 1.6 s, M2 24.1 to
  43.2, M2b 63.4 to 107.8, M5 24.8 to 47.3, M4 66.8 to 153.8.

**55. R.7 "Met together only by M1 on J1 and J2 clean and J1 degraded"**
- **Verdict:** CONFIRMED
- **Evidence:** Chamfer at most 0.25 and F@1 at least 0.95: M1 J1 clean 0.204 / 0.974, J2 clean 0.233 /
  0.974, J1 degraded 0.231 / 0.970; next closest M5 J1 clean 0.389 / 0.956.

**56. R.7 "no run met every limit (35 of 35 judged runs 'PASSED ALL: no')"**
- **Verdict:** CONFIRMED (count wording)
- **Evidence:** 3c. There were 36 judging runs; 35 have a result file.
- **Corrected wording:** "no run met every limit (35 of 35 measured runs 'PASSED ALL: no'; the 36th,
  M1 J2 degraded, failed with no file)".

**57. R.7 "JUDGEMENT on the pattern: M1 is best where its built-in idea of a frame matches (my own frames J1 to J3) and drops on the frame made by someone else (J4); the hulls are steadier ... ; M4 is far off everywhere"**
- **Verdict:** CONFIRMED (labelled JUDGEMENT; numbers support it)

**58. R.6 SEEN `final_J1.png`: "every method gives a recognisable frame. M1 is the cleanest but its rim edges are uneven; M2, M2b and M5 have lumpy (voxel) surfaces ...; M4 is lumpy, its arms start in the wrong place and bend wrongly"**
- **Verdict:** CONFIRMED
- **Evidence:** I opened `results/frame3d/sheets/final_J1.png`: as described. (`final_J4.png` was opened
  by monitor A, not by me.)

### Section W (most promising ways)

**59. W heading "JUDGEMENT ... evidence for and against each"; intro "All evidence below is from synthetic renders"; "M5 was judged on 4 of its 8 planned runs"**
- **Verdict:** CONFIRMED
- **Evidence:** W.1 to W.5 each give "For" and "Against" (W.3 one line each); the final reading is
  marked JUDGEMENT and "not built or tested here".

**60. W intro "No method passed every limit on any judging frame (checked at 21:08:43 by reading all 35 judging summaries ...: passed_all true in 0 ...)"**
- **Verdict:** CONFIRMED (3c)

**61. W.1 For "the backlit capture kept thin silver rims that the lit capture lost (J2 clean: minimum silhouette IoU ... 0.953 against 0.108; Chamfer 0.60 mm against 7.36 mm, both v2)"**
- **Verdict:** CONFIRMED (M2b J2 0.953 / 0.601; M2 J2 0.108 / 7.362)

**62. W.1 For "real size comes from the camera calibration, without the printed size (M2b J1 A -0.30, DBL +0.40 mm, inside ISO's ±0.5)"**
- **Verdict:** PARTLY RIGHT
- **Evidence:** true for J1 only. M2b's A was within ±0.5 mm in 2 of 8 runs (both J1); the lens parts
  were 0.9 to 3.2 mm too wide on J2 and J3; on J4 the split failed; front width was +0.60 to +0.99 mm
  too wide in all 8 M2b runs (limit 0.5). W.1's "Against" names only J4.
- **Corrected wording:** "real size comes from the camera calibration, without the printed size: on
  J1, A -0.30 and DBL +0.40 mm (inside ISO's ±0.5); but A was within ±0.5 mm in only 2 of 8 M2b runs
  (lens parts 0.9 to 3.2 mm too wide on J2 and J3) and the front width was 0.6 to 1.0 mm too wide in
  all 8".

**63. W.1 For "it is plain CPU work (63.4 to 107.8 s per frame here) and it is what Fittingbox's own patent describes (backlit background, silhouettes, calibration spheres, lenses modelled separately; desk-a 1.6, 1.7)"**
- **Verdict:** CONFIRMED
- **Evidence:** M2b times 63.4 to 107.8 s; quotes in `gpatents-US9357204B2.html` ("backlit neutral
  background", "independent parametric modeling of the lenses", calibration spheres).

**64. W.1 Against "the front came out 2.4 to 2.6 mm too deep on the acetate frame J1, and F@1 stayed at 0.45 to 0.85 (limit 0.95); dark sunglass lenses look like frame ... (J4: the lens split failed); surfaces are lumpy and files are 7 to 16 MB; ... NOT TRIED"**
- **Verdict:** CONFIRMED (front depth 2.37 to 2.58; M2b F@1 0.449 to 0.850; 7.09 to 16.09 MB)

**65. W.2 For "J1 Chamfer 0.20 mm, F@1 0.97; J2 0.23 mm, 0.97; J3 0.33 mm, 0.96 (v2, R.1b); lens width A within ±0.5 mm on 4 of 7 measured runs (v1); 1 to 2 s per frame; every part watertight ... (but the front part itself is in 3 pieces in 4 of the 7 measured runs)"**
- **Verdict:** CONFIRMED
- **Evidence:** item 10, 18, 32. The "(v1)" after "4 of 7" is not needed: dimensions are the same in
  v1 and v2.

**66. W.2 Against (J2 degraded failed; J4 Chamfer 1.09, F@1 0.63; nose pads never right; arm length off by up to +6 mm; Fittingbox's own warning for thin, rimless, sports frames)**
- **Verdict:** CONFIRMED (items 11, 12; quote in `fittingbox-3d-from-photo.html`)

**67. W.3 "The maker's CAD files ... NOT TRIED (no CAD available)"**
- **Verdict:** CONFIRMED

**68. W.4 numbers "Chamfer 3.26 to 23.9 mm, F@1 0.02 to 0.25, silhouette IoU min 0.005 to 0.44; ... (IoU 0.05) ... small files (0.13 to 1.06 MB), 67 to 154 s ... about 4.2 GB of committed memory"**
- **Verdict:** CONFIRMED
- **Evidence:** summaries (IoU min 0.0053 to 0.439; J2 clean 0.048); the 4.2 GB comes from readings
  copied by hand into `m4/memory_and_time_readings.json` (E.5 says so).

**69. W.4 "JUDGEMENT: not usable for frames as it is; a general image-to-3D model at this size does not keep 1 to 5 mm thin parts"**
- **Verdict:** PARTLY RIGHT
- **Evidence:** labelled JUDGEMENT, but the second half speaks of all such models; one model (TripoSR,
  on CPU, 256-cube grid) was tested.
- **Corrected wording:** "JUDGEMENT: not usable for frames as it is; TripoSR, as run here, did not keep
  the 1 to 5 mm thin parts (other image-to-3D models were NOT TRIED)".

**70. W.5 "Classic photogrammetry (M3): covered 3 to 10% of the frame surface with points"**
- **Verdict:** CONFIRMED (item 8)

**71. W "My reading (JUDGEMENT): the evidence points to a studio-style capture ... feeding a parametric part model ... FITTED to the silhouettes ... It was not built or tested here"**
- **Verdict:** CONFIRMED (labelled JUDGEMENT and NOT TRIED; it is a proposal, not a result)

### Section N (not answered)

**72. N "Nothing here was measured on a REAL frame or a real photo. All numbers are on synthetic renders of 7 known 3D frames (6 of them made by me in code) ... The optional check against real product photos ... was NOT TRIED"**
- **Verdict:** CONFIRMED

**73. N "Only 4 judging frames (J1 to J4) and 3 tuning frames. No sports / wrap-around frames, no semi-rimless ..., no clear-acetate ..."**
- **Verdict:** CONFIRMED (`gt_frames.py` lines 40 to 61; J4 is the Khronos aviator)

**74. N "Real size was tested only from the printed numbers (M1, M4) and from known camera geometry (M2, M2b, M5, M4)"**
- **Verdict:** PARTLY RIGHT
- **Evidence:** M4's printed-size scale was used in one tuning run only (T1, 19:03); all 8 judged M4
  runs use the camera size (`PRINTED_SCALE: false` in every `m4/judging/*/*_m4.json`).
- **Corrected wording:** "only from the printed numbers (M1; M4 in one tuning run) and from known
  camera geometry (M2, M2b, M5, M4)".

**75. N "A real turntable's calibration error was not simulated (the cameras here are exact)"; temple rule different from ISO 8624; LPIPS, mesh reduction, texture, GPU methods, human fixing time not done**
- **Verdict:** CONFIRMED
- **Evidence:** the methods read the render cameras (`capture_io.py` lines 27 to 43); the GPU and gated
  models are in `docs/research/skipped-and-why.md` lines 89 to 91.

**76. N "Dense photogrammetry (COLMAP patch-match) was NOT TRIED (needs CUDA); only its feature step (M3)"**
- **Verdict:** PARTLY RIGHT
- **Evidence:** COLMAP's dense step does need CUDA (`work/pages/colmap.github.io/colmap-faq.txt` lines
  440 to 443), but the same FAQ continues: "However, you can use external dense reconstruction
  software as an alternative" (lines 442 to 444). No CPU dense tool was tried, and no reason is given
  (D.3 lists OpenMVS, AGPL-3.0; whether it runs on this CPU was not checked by r21 or by me).
- **Corrected wording:** "Dense photogrammetry was NOT TRIED: COLMAP's own dense step needs CUDA; a
  separate dense tool (COLMAP's FAQ points to one; OpenMVS is AGPL-3.0) was not tried."

**77. N "Run times on this laptop changed by about 2 times with the other load (M4: 67 to 154 s), so every time here is one reading, not an average"**
- **Verdict:** PARTLY RIGHT
- **Evidence:** the spread 66.8 to 153.8 s is measured. Its cause ("the other load") was not measured
  for the judged runs; E.5's idle and loaded tuning runs (62.7, 71.5 against 122.8 s, hand-copied)
  are the only support.
- **Corrected wording:** "Run times changed by about 2 times between runs (M4: 67 to 154 s), probably
  with the other load on the laptop (JUDGEMENT; not measured per run)".

**78. N "M5 was judged on 4 of its 8 planned runs; M2b was tuned with ONE run; M3 was not tuned; M1's six tuning runs could not be re-measured ...; the 'fit a parametric frame' way ... was NOT built"**
- **Verdict:** CONFIRMED
- **Evidence:** `m2b/tuning/tuning_log.csv` (one label "base", 3 rows); `m1/tuning/tuning_log.csv` (6
  labels, 17:42 to 18:00); 4 M5 judging GLBs.

### Section C (clean-up), checked against the disk (run twice: between clock reads 21:38:04 and 21:48:29, and again 21:54:08 to 21:54:12, same results)

**79. C "Free space on E: ... 8.769 GB at 21:22:49 ..., 10.681 GB at 21:23:11 (after)"; "1,957.0 MB freed by the disk's own count"**
- **Verdict:** CONFIRMED
- **Evidence:** E: 10.682 GB free at 21:54; (10.681 - 8.769) x 1024 = 1,958 MB.

**80. C "C: 2.53 GB free at 21:23 (3.8 GB at 16:24; C: holds Windows' page file, which grew under memory pressure ...)"**
- **Verdict:** PARTLY RIGHT
- **Evidence:** the readings are r21's; C: was 2.73 GB at 21:54. The cause is not shown: monitor B saw
  the page file allocation fall from 16,823 MB (19:08) to 15,428 MB (19:18) and stay there, while C:
  lost 0.92 GB between 19:35 and 19:46 "not the page file" (monitor B round 5, cause not found).
- **Corrected wording:** "C: 2.53 GB free at 21:23 (3.8 GB at 16:24; cause of the drop not found;
  monitor B found nothing of r21 on C:)".

**81. C "nothing of r21 was written to C:, checked at 21:23: no `C:\Users\Lenovo\.cache\huggingface`, TEMP and TMP were inside `work/`"**
- **Verdict:** CONFIRMED (as far as checked)
- **Evidence:** the Hugging Face cache folder does not exist (Test-Path False); every r21 run
  script sets TEMP and TMP to `work/frame3d-tmp` (e.g. `run_judging.ps1` line 7); monitor B rounds 1
  to 12 found nothing new from r21 in C: site-packages, Temp, .cache or pip.

**82. C "Deleted at 19:03: ... `work/frame3d-tmp` (about 32.6 MB) and the pip cache `work/pip-cache` (1.51 MB)"; "Deleted at 19:12: the 35 M1 tuning 3D files (273.7 MB)"**
- **Verdict:** CONFIRMED
- **Evidence:** `work/pip-cache` absent; 35 = 36 tuning runs in `m1/tuning/tuning_log.csv` minus the
  failed one; monitor B saw `m1/tuning/` fall from 274.6 MB (19:08) to 1.0 MB (19:18). The 32.6 MB
  cannot be checked now.

**83. C "Deleted at 21:23 ... (list with sizes: `logs/r21-cleanup-list.txt`, 39 items, 1,951.2 MB listed ...): the TripoSR weights ..., the TripoSR code, the `work/pylib` packages, the DINO config, the headless-Chrome profile, the degraded input pictures and the ring / backlit-ring input pictures of all 7 true models ..., the 16 tuning 3D files ..., M5's intermediate copies of the hull, and `work/frame3d-tmp`"**
- **Verdict:** CONFIRMED
- **Evidence:** the list has 39 items and "TOTAL ... (1,951.2 MB)"; at 21:54 every listed path is absent
  (`models/triposr/model.ckpt`, `work/pylib`, `work/frame3d-tmp`, `work/chrome-rig/frame3d`,
  `work/downloads/triposr-code`, `work/hf-cache`, `results/frame3d/renders_degraded`, all ring and
  ring_backlit folders, 0 tuning GLB files left).

**84. C "re-download URL in `work/downloads/RECORD.md` and `memory/already-on-this-pc.md`"**
- **Verdict:** CONFIRMED
- **Evidence:** `RECORD.md` lines 49 to 54 and `already-on-this-pc.md` line 215 give
  https://huggingface.co/stabilityai/TripoSR/resolve/main/model.ckpt and the code URL.

**85. C "(`degrade.py` and `render.js` make them again from the kept true models and scripts)"**
- **Verdict:** UNSUPPORTED
- **Evidence:** not tested. A re-render needs `render.js`, `web/render.html`, `server.js` and headless
  Chrome on this GPU, and nothing shows the pictures would come out the same bit for bit. Effect: the
  exact pictures that 31 of the 35 measured judging runs used (all except M1 clean) no longer exist,
  so those runs cannot be repeated exactly or audited from their inputs. (Monitor A made the same
  point as a JUDGEMENT.)
- **Corrected wording:** "(`degrade.py` and `render.js` should make them again from the kept true
  models and scripts; not tested, and a re-render may not be identical)".

**86. C "Kept ... (375.0 MB in `results/frame3d`): every judging 3D file (M1 71.1 MB, M2 60.3, M2b 86.9, M4 4.9, M5 92.9), ..., the comparison sheets (11.8 MB), the true models (3.3 MB, and ... 0.4 MB), the product and held-out pictures ... (42.9 MB), the scripts (1.1 MB), the logs (26 r21 logs, 0.19 MB) and `models/triposr/config.yaml` + `README.md` (3.5 KB)"**
- **Verdict:** CONFIRMED
- **Evidence:** at 21:54: `results/frame3d` 374.96 MB; m1 71.12, m2 60.27, m2b 86.87, m4 4.93, m5 92.89;
  sheets 11.84; gt 3.34; sunglasses-khronos 0.37; renders 42.90; scripts/frame3d 1.10; 24 `logs/r21-*`
  files plus `find-frame3d-20261212-171352.txt` and `frame3d-server.log` = 26 files, 0.189 MB;
  `models/triposr` 987 + 2,488 bytes.

**87. C "Programs I started and stopped at the end ... none left"**
- **Verdict:** CONFIRMED
- **Evidence:** at 21:54 no python.exe, node.exe or chrome.exe process, and no PowerShell process
  whose command line names frame3d, r21 or run_chain.

### P and E numbers that S or R rely on

**88. P.2 "J1: lens width +0.3, bridge -0.2, temple +0.8"**
- **Verdict:** CONFIRMED (3b)

**89. P.6 "this script measures from 15 mm behind the front, so the true model's number is smaller than its printed temple length"**
- **Verdict:** WRONG
- **Evidence:** 3b: larger than printed for J1 (142.65 vs 140), J3 (146.12 vs 145), T1 (141.03 vs 140).
- **Corrected wording:** "this script measures from 15 mm behind the front along the side-view
  skeleton, so the true model's number differs from its printed temple length (larger for J1, J3,
  T1; smaller for J2, T2, T3); the error is always reconstruction minus true model under the same
  rule."

**90. P.7 limits and the ISO quote ("I re-read lines 327 to 332 in the saved copy")**
- **Verdict:** CONFIRMED (lines 326 to 332 hold clause 4.4; the three tolerances are lines 330 to 332)

**91. P.8 "Change 3 ... Fixed: hidden points are now removed only from the recall and coverage side (`measure.py` v2 ...)"**
- **Verdict:** CONFIRMED
- **Evidence:** `measure.py` lines 419 to 430: `gp` loses the hidden points, `gp_dense` (precision
  target and rigid-fit target) stays whole; my independent measure, written to that rule, gives
  r21's v2 numbers (3a).

**92. E.0b floors "Chamfer 0.041 to 0.059 mm, H95 0.079 to 0.115 mm, maximum 0.157 to 0.236 mm, F@0.5 and F@1 1.000 for all seven"**
- **Verdict:** CONFIRMED (`floor/<ID>_vs_itself_v2.json`, all 7)

**93. P.8 is complete (brief item 4)**
- **Verdict:** PARTLY RIGHT
- **Evidence:** every change I found is in P.8 or E with its time, except: (a) the new BACKLIT capture
  (a change to P.3, "what a method may see"): `capture_io.py` and `degrade.py` were changed at 18:40:32
  and the backlit pictures rendered by 18:39:50 (`logs/r21-render-backlit.log`), after M1's and M3's
  judging; E.3 describes it, P.8 does not list it. (b) `summarize.py` never tests P.7's 10-minute time
  limit (lines 14 to 55); no run came near it (longest 153.8 s), so no result changes.
- **Corrected wording (to add to P.8):** "Change 0, about 18:39 (after M2's tuning lost T2's rims, after
  M1's and M3's judging): a second capture, backlit turntable (P.3 had only the lit one), made for M2b
  and M5; `capture_io.py` and `degrade.py` gained the backlit set. No earlier result used it."

### Cheating checks (brief item 4)

**94. No method read the ground truth**
- **Verdict:** CONFIRMED
- **Evidence:** in `m1_parametric.py`, `m2_visual_hull.py`, `m2b_backlit.py`, `m4_triposr.py`,
  `m5_hull_lenses.py` the only file reads are pictures through `capture_io.py` (which removes the
  held-out cameras and never opens masks or `results/frame3d/gt/`), their own params from the
  environment, and M5's own hull. `m3_eval.py` reads the truth, but it is the measurement, run after
  `m3_features.py`. M4 imports `measure.py` only for the printed-size scale, which is off in every
  judged run.

**95. The judging frames were run only after each method's freeze, with the frozen settings**
- **Verdict:** CONFIRMED
- **Evidence:** SHA-256 of each method script equals its FROZEN copy (m1 953b39f2..., m2 cc8bafad...,
  m2b c61a3d06..., m4 889072a4..., m5 aeab64ed...); first judging GLB after the freeze in every
  method (M1 freeze 18:00:45, first GLB 18:01:00; M2 18:42:50 / 19:11:35; M2b 18:58:44 / 19:39:25; M4
  19:10:47 / 20:26:05; M5 18:58:44 / 20:13:20); every judging json holds one settings set, equal to
  the frozen defaults; `tune.py` line 22 refuses non-T frames.

**96. Nothing was hand-fixed**
- **Verdict:** CONFIRMED (as far as files can show)
- **Evidence:** every judging GLB has creation time = last write time (one write); my re-measure of 3
  GLBs gives r21's numbers; my re-application of the limits gives r21's verdicts in all 35 runs. Hand
  work that is disclosed: the M4 memory readings copied by hand (E.5), the fetch-log rows added by
  hand (P.8).

**97. Every failed run in the logs is reported**
- **Verdict:** PARTLY RIGHT
- **Evidence:** every failed or stopped METHOD run is in the file (M1 J2 degraded; M2 smooth12 three
  JSON errors and the T2 measure; M4 stops for memory; the killed M5 start; the M1 J2 diagnostic
  re-run). Not reported: the first `pip install` failed on the network (`logs/r21-pip-install.log`
  line 28, "Could not install packages due to an OSError ... getaddrinfo failed"), then a retry
  worked. (The many "NativeCommandError" lines in the judging logs are PowerShell's wrapping of
  stderr, not failures.)

**98. One judged run per method, frame and condition**
- **Verdict:** CONFIRMED
- **Evidence:** one GLB per frame and condition (creation = write); the two extra starts (M1 J2
  degraded diagnostic, killed M5 J1 clean) wrote no result and are disclosed (P.8, E.7b).

### Desk research: quotes and labels checked in `work/pages/` (brief item 2)

`checker_v9_quotes.py` searched 53 strings from S and D in 2,273 saved files (367 written after
16:00), after normalising case, HTML entities, quotes and dashes. All 53 were found. The 30 quotes
below are verbatim checks; the label after each is r21's.

**99. 30 quotes from S and D are in the saved copies**
- **Verdict:** CONFIRMED
- **Evidence (file in `work/pages/`):** "about 30 seconds", "cannot ensure quality rendering for
  thin-framed or rimless glasses, sports-style frames, or images with strong reflections or shadows",
  "upon request with additional fees" (`fittingbox.com/fittingbox-3d-from-photo.html`); "powered by
  Artificial Intelligence", "patented StudioBox", "bespoke adjustments", "less 1 minute", "usually
  requires 3 weeks after reception of the frames", "€9 to €250 per frame"
  (`fittingbox.com/fittingbox-3d-digitization.html`); "VTO Frames with basic renderings", "Some type
  of frames are not suitable to be digitized from photos" (`info.fittingbox.com/fittingbox-shopify-
  digitize.html`); "A caliper measurement of the frame width is required ...", "at least 200mm",
  "Required for Wraparounds" (`fittingbox.com/fittingbox-vto-photography-requirements.html`); "to two
  decimal places", "perform the measurement three times and average"
  (`fittingbox.com/fittingbox-frame-width-measurement.html`); "backlit neutral background",
  "transparent/reflective parts (for example: lenses and nose pads)", "independent parametric
  modeling of the lenses", "a calibration target composed of colored metallic spheres with a precisely
  known diameter" (`patents.google.com/gpatents-US9357204B2.html`); "Sub-millimeter modeling preserves
  accurate dimensions" (`fittingbox.com/fittingbox-our-technology.html`); "from your product page
  pictures" (`jeeliz.com/jeeliz-home.html`); "a 2D model positioned in space"
  (`auglio.com/auglio-semi-3d-vs-full-3d.html`); "images or CAD files"
  (`www.glamar.io/glamar-industry-eyewear.html`); "3D artists"
  (`techcrunch.com/techcrunch-warby-parker-vto-2019.html`); "partially transparent or highly
  reflective" (`www.zeiss.com/zeiss-frame-scanning-interview.html`); "as poor as +/-1 mm or more"
  (`patents.google.com/gpatents-US11366343B2.html`); "the width of the thickest part of the frame is
  usually less than 5 mm", "due to the difficulty of obtaining accurate measurements of real
  eyeglass frames", "significant noise and missing parts", "average 0.1016 0.9275"
  (`arxiv.org/arxiv-html-2408.05402-thin-eyeglasses.html`); "around 8 hours" (`arxiv.org/arxiv-html-
  2302.04868-megane.html`); "88% of measures under 1 mm", 0.4238, 1.8466 (`arxiv.org/arxiv-html-
  2602.16281-submm-frame.html`); "the largest object that produces the same silhouettes"
  (`cgvg.polito.it/polito-visual-hull.html`); the three ISO tolerances
  (`cdn.standards.iteh.ai/iteh-ISO-12870-2016-sample.txt`); "single-item mobile AR or 3D web
  catalogue view 3MB 150,000 ... 2K" (`registry.khronos.org/khronos-3dc-AssetCreationGuidelines-1.0.txt`).
- Fittingbox's pages disagree as D.1 says: "up to 4,000 frames per month" (`fittingbox-3d-assets`)
  and "5,000 frames per month" (`fittingbox-3d-studio`, `fittingbox-3d-digitization`); "€9 to €250"
  (`fittingbox-3d-digitization`) and "€22 to €250" (`fittingbox-3d-studio`).

**100. Labels in D (SOURCE / COMPANY CLAIM)**
- **Verdict:** CONFIRMED in D; two labels in S are wrong (items 3 and 22)
- **Evidence:** D.1 marks every Fittingbox, Jeeliz, Zakeke, Auglio, Camweara, GlamAR, Warby Parker and
  ZEISS statement COMPANY CLAIM and the patents SOURCE; D.2's papers SOURCE; the spray statement
  COMPANY CLAIM; the Bespoke patent "SOURCE (patent; the writer's estimate, not a test)". The Warby
  Parker "3D artists" quote is a TechCrunch article, not Warby Parker's own page: "COMPANY CLAIM" is
  acceptable only if TechCrunch quotes the company (not checked by me). No "SEARCH RESULT ONLY" label
  is used in S or D.

**101. Licences in D.3: TripoSR MIT; SF3D and SPAR3D Stability AI Community License, free under US $1M revenue, after registering, gated; TRELLIS / TRELLIS.2 MIT but 16 to 24 GB NVIDIA GPU; Hunyuan3D-2 excludes EU, UK and South Korea; COLMAP BSD (dense needs CUDA); Meshroom / AliceVision MPL-2.0; OpenMVS AGPL-3.0; RealityScan free under US $1M**
- **Verdict:** CONFIRMED
- **Evidence (`work/pages/`):** `huggingface.co/hf-triposr-card.txt` "License: mit" and
  `stability.ai/stability-news-triposr.txt` "MIT license"; `huggingface.co/hf-sf3d-card.txt` "annual
  revenue exceeds US $1M" and "Log in or Sign Up to review the conditions and access this model
  content"; `stability.ai/stability-community-license.txt` line 133 "register with Stability AI";
  `hf-api-blobs-stabilityai__stable-point-aware-3d.txt` gated "auto", licence
  "stabilityai-ai-community"; `hf-api-blobs-microsoft__TRELLIS-image-large.txt` and `...TRELLIS.2-4B`
  licence "mit"; `raw.githubusercontent.com/readme-microsoft__TRELLIS.txt` line 24 "at least 16GB",
  `readme-microsoft__TRELLIS.2.txt` line 36 "at least 24GB"; `raw.githubusercontent.com/hunyuan3d-2-
  license.txt` "does not apply in the European Union, United Kingdom and South Korea";
  `colmap.github.io/colmap-license-page.txt` "licensed under the new BSD license",
  `colmap-faq.txt` lines 440 to 443; `raw.githubusercontent.com/lic-alicevision.txt` "MPL-2.0";
  `raw.githubusercontent.com/lic-openmvs.txt` "AFFERO GENERAL PUBLIC LICENSE";
  `www.realityscan.com/realityscan-license.txt` "$1 million". TripoSR's checkpoint size 1,677,246,742
  bytes is in `huggingface.co/hf-api-triposr-tree.html`. Not checked: Zero123++ CC-BY-NC (its API
  copy has no licence field), Wonder3D's tag conflict (its API copy says agpl-3.0), the 3DGS / 2DGS
  research-only licences.

### Sentences a reader could take as stronger than the evidence (brief item 5)

Like with like: R.7, S.2, W.1 and R.4 compare v2 with v2 on the same frames (checked); M1's six
tuning runs stay v1 and are marked so. Every section that gives results says "synthetic" (S intro,
R heading, E heading, W intro, N). "Most promising" (W) is marked JUDGEMENT with For and Against.
The sentences below still read stronger than the evidence:
1. S.1 "SOURCE: the market uses three inputs": a JUDGEMENT drawn mostly from one vendor's own pages
   (item 3).
2. S.2 "(M5) fixed the clear-lens case on J1": M5 J1 still fails 9 limits (item 14).
3. S.3 "SOURCE (not tested by us): Fittingbox scales ...": a company instruction, not a tested fact
   (item 22).
4. S.3 "(P.6's script does that)": the script compares with the true model, not with the printed
   size (item 24).
5. S.5 "None met the Khronos mobile web budget": wrong, already corrected by the lead (item 34).
6. S.6 "that test found a bug": the lead's checker found it (item 38).
7. W.1 "real size comes from the camera calibration ... (M2b J1 ... inside ISO's ±0.5)": J1 only; 2 of
   8 runs (item 62).
8. W.4 "a general image-to-3D model at this size does not keep 1 to 5 mm thin parts": one model tested
   (item 69).
9. N "changed by about 2 times with the other load": the cause was not measured (item 77).
10. C "`degrade.py` and `render.js` make them again": not tested (item 85).
11. R.7 / W "35 of 35 judged runs": 36 runs were judged; one failed with no file (item 56).
12. For the investor report (not a sentence in r21): every M1 number (for example "Chamfer 0.20 mm,
    F@1 0.97") must keep the words "synthetic renders of frames made in code by the same agent";
    on the one frame made by someone else (J4) M1 fell to Chamfer 1.09 mm, F@1 0.63.

## Round 6 totals (checker v9)

- Claims checked: 101 numbered items (S 41, R 17, W 13, N 7, C 9, P and E 6, cheating checks 5,
  desk research 3), plus the re-measurement 3a to 3c. Counted by `scripts/report/checker_v9_count.py`
  from the Verdict lines of this round.
- CONFIRMED: 78. PARTLY RIGHT: 20. WRONG: 2. UNSUPPORTED: 1.
- WRONG: item 34 (S.5 "None met" the web budget: 12 of 35 did; already corrected by the lead at
  21:30 [lead's note, 21:57: the lead's correction was made at about 21:25; "21:30" was a time the
  lead wrote without reading the clock, corrected in r21 at about 21:27; see mistake 31]) and item 89 (P.6: the true model's temple number is not always smaller than the printed
  temple length).
- UNSUPPORTED: item 85 (C: the deleted input pictures "can be made again": not tested).
- Re-measurement: my own script reproduces r21's v2 geometry on M1 J1 clean, M2b J2 backlit and M4 J1
  clean within 0.006 mm Chamfer and 0.002 F-score; P.7's limits re-applied from the raw numbers give
  0 passes in 35 measured runs, the same verdicts as r21's; the true J1's lens width is 52.30 mm as a
  lens (printed 52 + 0.3) and 52.15 mm as a visible opening (the measure's rule).

## Corrections to make in r21 (`docs/research/r21-frame-to-3d.md`)

The old text is quoted exactly as in the file version of 21:27:41 (line breaks of the file shown as
line breaks; `checker_v9_oldtext.py` found each old text exactly once). For P (items 10 and 11) r21's own rule applies: keep the old text, add the new text below it
with the time. Numbers in brackets are the claim items above.

1. S.1 (3). Old:
   ```
   **S.1 Input acquisition.** SOURCE: the market uses three inputs: 2 product photos (Fittingbox Basic,
   "about 30 seconds", "cannot ensure quality rendering for thin-framed or rimless glasses"), a studio
   turntable with a backlit background and a calibration target (Fittingbox's patent; about 3 weeks per
   order), or the maker's CAD drawings (Fittingbox Premium from CAD).
   ```
   New:
   ```
   **S.1 Input acquisition.** JUDGEMENT from D.1: the market uses three inputs: 2 product photos
   (Fittingbox Basic, COMPANY CLAIM: "about 30 seconds", "cannot ensure quality rendering for
   thin-framed or rimless glasses"), a studio turntable with a backlit background and a calibration
   target (SOURCE: Fittingbox's patent US9357204B2; Fittingbox's studio service "usually requires 3
   weeks after reception of the frames", COMPANY CLAIM), or the maker's CAD drawings (Fittingbox
   Premium from CAD, COMPANY CLAIM).
   ```
2. S.2 (14). Old: `Adding lenses into the hull's openings (M5) fixed` + line break + `the clear-lens case on J1
   (F@1 0.735 -> 0.956, both v2).` New: `Adding lenses into the hull's openings (M5) put the missing
   clear lenses back on J1 (F@1 0.735 -> 0.956, Chamfer 1.824 -> 0.389 mm, both v2), still above the
   0.25 mm Chamfer limit.`
3. S.3 (21). Old: `the size was about 12% small on the tuning frame.` New: `the frame came out 10 to 13% too
   small overall and 22% too small in lens width on the one tuning frame measured (T1).`
4. S.3 (22). Old: `SOURCE (not tested by us): Fittingbox scales` New: `COMPANY CLAIM (not tested by us):
   Fittingbox scales`
5. S.3 (24). Old: `against the printed size automatically (P.6's script does that)` New: `against the printed
   size automatically (P.6's script measures A, DBL and temple of any model, so such a check could be
   built on it)`
6. S.4 (29). Old: `held-out SSIM stayed 0.71 to 0.97.` New: `held-out SSIM stayed 0.71 to 0.98.`
7. S.5 (33). Old: `hull files are one watertight part each (M2: in 3 to 16 separate pieces), with lenses separate
   only in` + line break + `M2b and M5.` New: `hull files have one watertight hull part (M2: 3 to 16
   separate pieces; M2b: 1 to 12; M5: 3 to 16); M2b and M5 add separate lens parts where lenses were
   found (not M5 on J2).`
8. S.5, lead's correction (36). Old: `R.5 says the same)` New: `R.5 says they are inside the budget; its
   ranges were written before the degraded runs)`. Old: `the lead re-read the clean rows of the CSV
   files.` New: `the 35 per-run summary_v2.json files are complete; the _v2.csv files of m2, m2b, m4 and
   m5 hold only the last condition summarised (checker v9).`
9. S.6 (38). Old: `and that test found a bug in my own code (P.8 change 3)` New: `and that test showed a bug in
   my own code, which the lead's checker noticed (P.8 change 3)`
10. P.6 (89), as a dated correction below the temple bullet. Old: `so the true model's number is
    smaller than its printed temple length;` New (added below): `- CORRECTED (<time the lead adds it>,
    found by checker v9): the true model's number is not always smaller than its printed temple length: larger for
    J1 (142.65 vs 140), J3 (146.12 vs 145), T1 (141.03 vs 140), smaller for J2, T2, T3
    (floor/<ID>_vs_itself_v2.json, dims_true.temple_L15). Errors stay reconstruction minus true model
    under the same rule.`
11. P.8 (93, 97), two items to add at its end: `- Not listed before (added after checker v9): about
    18:39, after M2's tuning lost T2's rims and after M1's and M3's judging, a second capture was
    added (backlit turntable, P.3 had only the lit one) for M2b and M5; capture_io.py and degrade.py
    gained the backlit set at 18:40:32. No earlier result used it.` and `- Failed install (added after
    checker v9): the first pip install of TripoSR's helpers failed on the network
    (logs/r21-pip-install.log line 28, "getaddrinfo failed"); a retry succeeded.`
12. R heading (42). Old: `Numbers come from \`results/frame3d/eval/<method>_judging_<condition>_<ID>/summary.json\` and`
    + line break + `` `results/frame3d/<method>_judging_summary.csv` (printed by `scripts/frame3d/results_blocks.py`). ``
    New: `Numbers come from results/frame3d/eval/<method>_judging_<condition>_<ID>/summary_v2.json (v1
    numbers, where marked, from summary.json) and results/frame3d/methods_overview_v2.json; the _v2.csv
    files of m2, m2b, m4 and m5 hold only the last condition summarised (results_blocks.py rewrites
    them per call).` (keep the code marks of the file)
13. R.3 J4 backlit (48). Old: `bridge distorted, lens openings missing; IoU min 0.957` New: `bridge and nose
    pads distorted, lens openings missing; IoU min 0.957`
14. R.5 heading and time note (51). Old: `judged from 20:23 (written 20:52; degraded runs still running).`
    New: `judged 20:23 to 21:06, all 8 runs (written 20:52, completed 21:08).` Old: `the clean runs took
    135 to 154 s and the last two 67 s` New: `the clean runs took 138 to 154 s, J1 and J2 degraded 135
    and 131 s, and the last two 67 s`
15. R.5 usable file (52). Old: `small (0.18 to 1.03 MB, 7,292 to 42,716 triangles: inside the web
    budget), one watertight part (in 1 to 25` + line break + `pieces: J1 2, J2 17, J3 25, J4 1, J1
    degraded 1)` New: `small (0.13 to 1.06 MB, 5,322 to 44,308 triangles: inside the web budget), one
    watertight part (in 1 to 26 pieces: J1 2, J2 17, J3 25, J4 1; degraded J1 1, J2 26, J3 18, J4 1)`
16. R.7 (56). Old: `no run met every limit (35 of 35 judged runs "PASSED ALL: no").` New: `no run met every
    limit (35 of 35 measured runs "PASSED ALL: no"; the 36th, M1 J2 degraded, failed with no file).`
17. W.1 (62). Old: `(M2b J1 A -0.30, DBL +0.40 mm, inside ISO's ±0.5);` New: `(on J1: A -0.30, DBL +0.40 mm,
    inside ISO's ±0.5; but A was within ±0.5 mm in only 2 of 8 M2b runs, the lens parts were 0.9 to
    3.2 mm too wide on J2 and J3, and the front width was 0.6 to 1.0 mm too wide in all 8);`
18. W.2 (65). Old: `mm on 4 of 7 measured runs (v1);` New: `mm on 4 of 7 measured runs (dimensions are the
    same in v1 and v2);`
19. W.4 (69). Old: `a general image-to-3D model at this size does not keep 1 to 5 mm thin parts.` New:
    `TripoSR, as run here, did not keep the 1 to 5 mm thin parts (other image-to-3D models were NOT
    TRIED).`
20. N (74). Old: `- Real size was tested only from the printed numbers (M1, M4) and from known camera geometry
    (M2,` New: `- Real size was tested only from the printed numbers (M1; M4 in one tuning run only) and
    from known camera geometry (M2,`
21. N (76). Old: `- Dense photogrammetry (COLMAP patch-match) was NOT TRIED (needs CUDA); only its feature step
    (M3).` New: `- Dense photogrammetry was NOT TRIED: COLMAP's own dense step needs CUDA; a separate
    dense tool (COLMAP's FAQ points to one; OpenMVS is AGPL-3.0) was not tried; only the feature step
    (M3).`
22. N (77). Old: `Run times on this laptop changed by about 2 times with the other load (M4: 67 to 154 s),` New:
    `Run times on this laptop changed by about 2 times between runs (M4: 67 to 154 s), probably with
    the other load (JUDGEMENT; not measured per run),`
23. C (80). Old: `C: holds Windows' page file, which grew under memory pressure;` New: `cause of the drop not
    found (monitor B: a 0.92 GB drop at 19:35 to 19:46 was not the page file);`
24. C (85). Old: `` `render.js` make them again from the kept true models and scripts) `` New: `` `render.js`
    should make them again from the kept true models and scripts; not tested, and a re-render may not
    be identical, so the exact inputs of 31 of the 35 measured judging runs are gone) ``

## Round 6: not done, not checked

- No method was run again; no picture was rendered. The deleted inputs (ring, backlit-ring and
  degraded pictures) could not be checked.
- Re-measured with my own script: 3 of 35 judging results (geometry only). Dimensions, components,
  IoU and SSIM of the other runs were read from r21's files, not recomputed (my lens-width check
  covers the true J1 only).
- Pictures opened by me: `sheets/final_J1.png` only. The other SEEN pictures (M1 J4, M2 J2, M2 J4,
  M2b J2, M5 J1, final_J4, backlit_check) were not opened by me; monitor A opened some of them.
- Not checked: E.5's memory readings (hand-copied, as r21 says); the 17:33 floor (overwritten); the
  times of 16:24 to 19:03 disk readings; Zero123++, Wonder3D, 3DGS / 2DGS licence statements; the
  desk-a / desk-b blocks beyond the 30 quotes and the licences above; whether TechCrunch's "3D artists"
  quote is Warby Parker's own words; whether a CPU dense tool runs on this laptop.
- Nothing on C: or D: changed. Only this section of docs/09 written. Scripts kept in `scripts/report/`
  (all read-only on r21's files): `checker_v9_remeasure.py`, `checker_v9_lens_width.py`,
  `checker_v9_limits.py`, `checker_v9_params.py` (freeze hashes, settings, output times),
  `checker_v9_extra.py`, `checker_v9_quotes.py`, `checker_v9_licences.py`, `checker_v9_disk.ps1`,
  `checker_v9_count.py`. `work/checker-v9/` deleted at the end.

FINISHED 21:55 (clock read 21:54:56 before writing this line)

## Round 7: checker v10 on r22 (real frame) and r23 (page stop, slow network)

Started 2026-12-13 03:31:09 (clock). Checker v10, an AI agent that did not write r22 or r23 and is not
monitor M22 or M23. Writing began 03:49:09 (clock); the checks below were made 03:31 to 03:49 and are
written in the order they were made.

What is checked:
- `docs/research/r22-real-frame-test.md` (FINISHED 01:50; the lead's E.1 correction; file last
  written 03:33:18, the lead's fix of the "about 01:55" time): E.1 and E.3 to E.5, the A.5 verdicts,
  and the numbers they rely on (B.1, C.2, C.3, D.1b, D.2, D.3). Monitor M22's 88 numbers are not
  checked again, except where my recomputation covers them.
- `docs/research/r23-page-stop-and-slow-network.md` (FINISHED 03:30:19): sections 3, 5, 6, 7 and 8,
  and the numbers they rely on. Monitor M23's checks (last round 02:51) are not repeated, except by
  the recomputation.
- The lead's message during this round (monitor M23's two open MINOR points): both hold; they are
  r23 items 34 and 35 below.

I edited nothing in r22 or r23. Labels: MEASURED (my own script, file named), SEEN (a picture I
opened), JUDGEMENT (my reading).

Tools (my own small scripts; none imports r22's or r23's code; kept in `scripts/report/` at the end):
- `checker_v10_t1_recompute.py`, `checker_v10_t1_l2.py`: test 1 from each run's raw `run.json` and
  `shop-log.json`.
- `checker_v10_t2_recompute.py`, `checker_v10_t2_ready.py`: test 2 from the same raw files.
- `checker_v10_t2_sizes.py`: the 13 try-on files read from the paths `serve-r23.js` serves them from
  (read only; three of them on D:): unpacked bytes and gzip level 9 by Python's zlib.
- `checker_v10_urls.py`: the page path and every address option of each judged run.
- `checker_v10_card12_width.py`: card #12's right edge and the card's width at r22's own scale.
- `checker_v10_keys.py` (prints a JSON file's keys) and `checker_v10_montage.py` (two 4 x 4 sheets of
  r22's 31 mask overlays, for my viewing only; the sheets were deleted).

### Recomputation (brief item 2)

**R1. r23 test 1, all 30 runs, from the raw files (MEASURED, `checker_v10_t1_recompute.py`).** My
definitions: click = `run.json` tryClick.pageMs; first glasses = `shop-log.json` proto.firstGlassesAt;
long tasks = rec.longtasks, "before the click" = start before the click; pictures = frames whose
done_at is in the 8 s after the first glasses; picture time = median of frames[].total_ms.
- Click to first glasses: equal to r23's `summary.json` within 0.1 ms in 30 of 30 runs. c1: 422.6,
  406.9, 443.5 ms (click 30 s), 412.7, 447.5, 449.9 ms (click 2 s); b: 410.8, 471.0, 398.3 and
  439.8, 468.3, 448.2 ms.
- Long tasks before the click: identical lists in 30 of 30. c1: none in 6 of 6; b: one each, 79, 81,
  86, 80, 78, 74 ms; REF two each (69 to 85 ms); a: one of 50 ms in T1-a-2-1 only.
- Per-picture median: equal within 0.15 ms in 29 of 30. c1: 16.8, 30.6, 30.8 ms (30 s) and 17.7,
  30.6, 17.0 ms (2 s); face tracker 15.4, 29.5, 29.6 and 16.1, 29.5, 15.4 ms; 90th percentile 19.4,
  31.8, 32.1 and 20.9, 33.3, 20.6 ms. b: 15.2 to 15.6 ms. The one difference: T1-REF-30-1, mine 30.5
  ms against r23's 33.0 ms, because my window holds 239 pictures and r23's 240 (the window's edge).
  Picture counts differ by one in 8 runs for the same reason; no limit or verdict changes (the closest:
  T1-REF-2-2, 238 pictures in both counts, at L4's 238).
- L2's other parts (`checker_v10_t1_l2.py`): longest strip stall over the whole run b at most 183.3
  ms, c1 and c2 at most 133.4 ms; longest gap between worked pictures at most 80.4 ms (all cases);
  click handled within 1.8 to 5.1 ms. REF's 2-s runs also stalled the strip 216.6 ms at the first
  drawing (the same event as its 219 to 225 ms task).
- Result: every test 1 number in r23's sections 3 and 6 that I recomputed is reproduced, and
  re-applying section 1.5's limits to my numbers gives the same verdict for each of the 5 cases.

**R2. r23 test 2, all 36 runs (MEASURED, `checker_v10_t2_recompute.py`, `checker_v10_t2_sizes.py`,
`checker_v10_t2_ready.py`).**
- Bytes, two sources that do not depend on each other. (1) The server's own list (`run.json`
  serverSent): 13 try-on files, 6,462,037 bytes sent (brotli), 20,324,624 unpacked, in 36 of 36
  runs. (2) The browser's Resource Timing (`shop-log.json` resources, transferSize of the try-on
  files done by the first glasses): 6,465,937 bytes in 36 of 36 (6,462,037 + 13 x 300 bytes of
  headers). No hand model; no download by the worker itself (all worker entries come from the cache);
  the frame file 50,055 bytes sent, 240,900 unpacked.
- Unpacked size read from the disk by my own script: 20,324,624 bytes, the same.
- gzip level 9 by Python's zlib: 8,024,574 bytes; r23's `sizes.js` (Node's zlib): 8,054,071. The two
  zlib builds differ by 0.37%. The gzip figure is "about 8.0 MB", not exact to 0.01 MB.
- Shop page bytes: 805,240 = shop.html 2,217 + shop.js 4,150 + four photos 798,873 (on the wire).
- Slow 4G "ready at" (c1 preload.doneAt), 9 runs: 48.44, 48.80, 48.46 s (click 5 s); 49.44, 49.18,
  49.06 s (15 s); 49.47, 48.98, 49.33 s (30 s) after page open. The last try-on file arrived 0.31 to
  0.36 s before that (48.13 to 49.14 s). Load event 5.64 to 5.71 s. r23: "48.4 to 49.5 s".
- Fast 4G ready: 10.24 to 10.57 s. Click to glasses and page open to glasses for all 12
  configurations: equal to r23's 5.2 and 5.3 ranges.
- Throttling check (largest file = the face model, 3,147,397 bytes): 1.016 to 1.171 times
  (latency + bytes / throughput), as r23 says.
- Long tasks: 0 before the click in 36 of 36; after the click exactly 2 in every run, 92 to 145 ms
  and 351 to 401 ms; the second ends within 0.7 ms of the first glasses (it is the first drawing);
  0 after the glasses. Strip 16.9 to 20.8 ms; click handled 2.1 to 7.5 ms; 0 camera requests before
  the click; 0 errors.
- Picture time: slow group 22 of 36 runs (c1 12 of 18, A1 10 of 18), median 31.7 to 33.05 ms, face
  tracker 30.1 to 31.3 ms, 90th percentile 34.6 to 36.1 ms, so OVER 33.3 ms in 22 of 22; fast group
  14 runs, median 19.2 to 20.1 ms, face tracker 18.1 to 18.9 ms. Pictures 239 to 242 in 8 s.

**R3. r22 card-#12 size check.**
- From r22's saved point data: NOT POSSIBLE. The 845 rim points of card #12 are made inside
  `check_card12.py` from the photo and are not saved; `check_card12.json` keeps only the fitted
  results. Re-running r22's rim-point code would not be independent, and an automatic rim finder of my
  own on this photo is not light work (my own automatic card-edge search on it picked wrong edges in
  one try; I did not try again).
- The arithmetic from the saved results (MEASURED, my own lines): card #12 lens width = copy 46.160 x
  stretch 1.02214 = 47.18 mm; height 43.711 x 1.01542 = 44.39; centre distance 68.259 x 1.02214 =
  69.77; bridge 22.099 x 1.02214 = 22.59; U95 of the lens width = 2 x sqrt(0.824^2 + 0.044^2 +
  0.624^2) = 2.07 mm. All as r22.
- What this shows: lens width, centre distance and bridge on card #12 all come from ONE fitted number
  (the stretch along the lens line, 1.0221). They are one size check, not three.
- The medians: `check_card12.py` lines 94 to 95 and `build_frame_v4.py` line 150 take the median and
  RMS over the points within 1 mm only. So "median 0.31 mm" is the median of the 583 of 845 points
  (69%) that are already within 1 mm, and card #9's "median 0.23 mm" that of 503 of 782 (64%). The
  median over all points was not saved; it is larger (it is the 73rd percentile of the 583).
- An independent check of card #12's scale (MEASURED, `checker_v10_card12_width.py`; SEEN on an
  enlarged crop): r22 (B.1) found 3 card edges and says the right one is under the hand. Above the
  right lens, rows 40 to 62, there is a straight light-to-dark step at x 769.7 to 772.4 (23 rows,
  line rms 0.43 px), continuing through the lens to about row 166. JUDGEMENT: this is the card's right
  edge. With r22's own top and left lines, the card's top width is 220.8 px = 86.23 mm at r22's scale
  (0.3905 mm/px), against the assumed 85.60 mm: +0.7%. So r22's scale along the lens line agrees
  with the card's own width within r22's 1.05% line term; this supports, not changes, r22's card-#12
  numbers. The card size is still ASSUMED (ID-1).

### r22 claims (E.1, E.3 to E.5, A.5 verdicts)

1. **E.1: one frame, hand-held laptop photos, card size ASSUMED, some inputs set by eye, arm length
   ASSUMED 140 mm.** CONFIRMED (A.1, B.4 change 3, C.4; `build_config_v4.json` "flip" by eye,
   `card_sides.json`, `lens_centres_by_eye.json`; `build.json` arms ASSUMED).
2. **E.1: 0.24 MB, 9,544 triangles.** CONFIRMED (`build_v8/build.json` glb_bytes 240,900, triangles
   9,544).
3. **E.1: "built in 22 s on this laptop".** PARTLY RIGHT. `build.json` seconds 22.44 is the computing
   from the photos to the GLB AFTER the inputs set by eye (card edges, rough lens centres, the up-down
   mirror: "minutes of my own work, not timed", D.4) and without the masks (0.08 and 0.12 s, D.4). A
   reader can take "built in 22 s" as the whole making of the copy. Correction 1.
4. **E.1: it loads in three.js.** CONFIRMED (`logs/realframe-render-check.log`, D.5; r23 4.2 also drew
   it in the try-on page, lenses milky white).
5. **E.1 size: about 2% small; 46.2 against 47.2 (-1.0, U95 2.1), 43.7 against 44.4 (-0.7, U95 1.6),
   22.1 against 22.6 (-0.5, U95 0.9).** CONFIRMED by recomputation (R3; `check_card12.json`
   dimensions). Can read stronger than it is: lens width and bridge are one check (R3). Correction 2.
6. **E.1: all inside the card's own uncertainty; +-0.5 mm cannot be judged with a card.** CONFIRMED
   (`check_card12.json` agrees_within_U95 true for A, B, C, DBL; D9_10A_judgeable false).
7. **E.1: 0 of 28 "fit", v1 and v2.** CONFIRMED (`heldout_v1_f600_summary.json`,
   `heldout_v2_f600_summary.json`; monitor M22 checked the numbers).
8. **E.1: mostly the pose tool, wrong places in 16 of 19 posed photos.** CONFIRMED as r22's
   JUDGEMENT by eye. SEEN by me: `sheet_004.jpg` (the copy placed on the window grille, far from the
   glasses) and `sheet_027.jpg` (front on both rims, arms not following). With the 9 "pose not found",
   the tool failed in 25 of 28.
9. **E.1: in the 3 photos chosen by eye the rims sit 0 to 1.4 px (median), the bridge about 5 px off,
   the arms do not match.** CONFIRMED (`heldout_v2_f600_subset_front_on_rims.json` parts: rim_L 0.0,
   rim_R 1.4, 3 of 3 views each; bridge 5.0 px, 0 of 3; arm_L 17.0, arm_R 18.8 px, 0 views), with the
   lead's label (3 photos by eye, copy to photo only).
10. **E.1: even build photo #2 fails.** CONFIRMED (`fscan_v1/f600/summary.csv`: tolerance IoU 0.357,
    11.54 mm; M22).
11. **E.1 plain answer: "(a few tenths of a mm of shape error where checked)".** PARTLY RIGHT. The
    0.23 and 0.31 mm are medians of the points already within 1 mm (R3); 31% of card #12's rim
    points (262 of 845) are more than 1 mm from the copy's outline at its own size. The lead's
    bracket corrects "+-2%" but not this. Correction 3.
12. **E.1, the lead's correction (lens width -1.02 mm, U95 2.07 mm; "0 to 1.4 px" from 3 photos by
    eye, one way only).** CONFIRMED (`check_card12.json`; subset file; the part distance is from the
    part's pixels to the photo's frame pixels).
13. **E.3: card edges residual 0.3 to 0.5 px on card #9.** CONFIRMED (B.1: 0.30 to 0.48 px,
    `card/edges_009.json`).
14. **E.3: "on held-out card #12 the copy's outline lies within 0.31 mm (median) of the rims at its
    own size".** PARTLY RIGHT: the median of the 583 of 845 points within 1 mm (R3). The same holds
    for C.2 (v8 "median 0.23 mm") and D.2 ("median 0.31 mm", "median 0.32 mm"). Corrections 4 to 6.
15. **E.3 and C.1: masks find the rims, bridge and arms on plain paper ("SEEN on all 31";
    "wherever they lie on the paper").** PARTLY RIGHT. SEEN by me at full size on
    `masks/004_front_overlay.jpg`: most of both rims lying on the paper are NOT in the frame mask (only
    short pieces, the arms and the bridge are). On my thumbnail sheets of all 31 overlays (JUDGEMENT at
    that size) a large part of a rim on the paper also looks missing in #17, #25 and #30. r22 itself
    saw "gaps in the rims" on #4, #7, #11 (D.1). The masks are the reference the held-out photos are
    judged against; no verdict changes (all 28 already fail). Corrections 7 and 8.
16. **E.3: the file small, separate parts, hand-set materials, loads in three.js.** CONFIRMED (D.6).
17. **E.4: the list of what failed.** CONFIRMED (folders `card_auto_v1_FAILED/`,
    `ref_v1_ellipse_FAILED/`, `build_v1/` to `build_v7/`, `heldout_v1_f600/` kept; v1 openings in 2 of
    28; v2 right pose in 3 of 28 by eye).
18. **E.5: size known only to about +-2.5% (U95 per card); the not-answered list.** CONFIRMED
    (`ref_uncertainty_v1.json` U95_rel 0.0256 and 0.0249).
19. **A.5 verdicts: file PASS; dimensions "cannot be judged"; silhouette FAIL; components (D.3) on the 3
    right poses: rims present, pad arms 5 of 5, hinge R 2 of 3, hinge L one view, bridge 0 of 3, arms
    0 of 2 and 0 of 3.** CONFIRMED (240,900 bytes at most 3 MB, 9,544 at most 150,000 triangles;
    subset file parts as listed).
20. **B.1: "card #12: only 3 edges ...; the right edge is under the hand (SEEN)".** PARTLY RIGHT: about
    20 rows of the right edge show above the right lens (R3). r22 did not use them; with them, r22's
    scale is supported (+0.7%). Correction 9.

Cheating and misleading (brief item 3):

21. **No build used a held-out photo.** CONFIRMED: `build_v8/build.json` names only `002_front.jpg`,
    `edges_009` and `card009` (my search of the file); M22 found the same for v3 to v7 and the pose
    trials.
22. **The scale is not circular.** CONFIRMED: scale from card #9, check on card #12, a different photo;
    card #12 left out of the focal-length fit (A.3 amendment; M22 round 4).
23. **The 0 of 28 verdict is stated.** CONFIRMED: D.1 (added 01:47), D.1b, E.1, E.4.
24. **"Inputs set by eye", "arm length assumed", "card size assumed" where results are summarised.**
    CONFIRMED for E.1 (all three in its first lines) and E.5. E.3's mm figures do not repeat "card
    size assumed" (in the reads-stronger list below).
25. **Changes of the measuring tool after seeing held-out photos are disclosed.** CONFIRMED: C.4 (masks
    judged on all 31 overlays, frozen 01:26), D.1 (opening finder revised 01:40, the lead's WRONG note
    kept), D.6b.

### r23 claims (sections 2.6, 3, 4.8, 5, 6, 7, 8)

1. **2.6: test 1, 30 of 30 runs VALID, none repeated.** CONFIRMED (every `run.json` validity VALID;
   each of the 30 run names appears for one run only in `logs/r23-batch-t1-judged-20261213-020911.log`).
2. **3.1 REF: glasses 462, 439, 467 / 494, 453, 488 ms; two tasks before the click; strip up to 66.5
   to 66.8 ms; wishlist 19.4 to 21.7 ms; after the click 93 to 113 and 186 to 225 ms; 4 to 20 tasks of
   50 to 65 ms after the glasses; p90 40 to 48.5 ms; 223 to 240 pictures; L2, L4, G1 FAIL.** CONFIRMED
   (R1; my p90 40.4 to 48.7 ms; judged file for the wishlist).
3. **3.2 b: glasses 398 to 471 ms; one task 74 to 86 ms; strip 50.0 to 83.5 ms; wishlist 20.2 to 33.1
   ms; after the click 97 to 118 and 160 to 189 ms; 0 after the glasses; 240 to 241 pictures; median
   15.2 to 15.6 ms; only G1 FAIL.** CONFIRMED (R1).
4. **3.3 a: glasses; 0 tasks before the click in 5 of 6, 50 ms in T1-a-2-1; three tasks after the
   click (89 to 130, 95 to 127, 164 to 232 ms, as corrected at 02:44); medians 458 and 513 ms against
   b's 411 and 448 ms; L2 FAIL (232, 203 ms), G1 FAIL.** CONFIRMED (R1).
5. **3.4 c1: glasses 407 to 450 ms; 0 tasks before the click in 6 of 6; strip 17.0 to 17.6 ms; worker
   set-up 112 to 136 and 81 to 103 ms; after the click 97 to 115 and 127 to 147 ms; slow in 3 of 6
   (median 30.6, 30.8, 30.6 ms, face 29.5 to 29.6 ms, p90 31.7, 32.1, 33.3 ms); c2 slow in 1 of 6
   (31.2, 29.8, 35.8 ms); b's face tracker 14.6 to 15.0 ms; margin 2.5 to 2.7 ms.** CONFIRMED (R1;
   worker_ms in the judged file).
6. **3.4: "So on the worker path about half of the pictures' time doubled in 4 of 12 runs".** PARTLY
   RIGHT: it is the median picture time of the whole run that about doubled (16.8 to 17.7 ms to 30.6
   to 31.2 ms), not half of the pictures. Correction 10.
7. **3.5 c2: glasses 411 to 465 ms; 0 tasks before; strip 17.0 to 19.2 ms; after the click 99 to 112
   and 128 to 147 ms; medians 15.7 to 17.5 ms in 5 runs, 31.2 ms in 1.** CONFIRMED (R1).
8. **3.6: c1 goes to test 2 (c1 447.5 ms, c2 461.6 ms at the 2-s click).** CONFIRMED (R1; the 1.4 rule
   applied in its order).
9. **3.7: the worker removes every stop before the click, 0 long tasks in 12 of 12 runs, glasses 0.41
   to 0.46 s.** CONFIRMED (R1).
10. **3.7 and 7: "as smooth as a page with no try-on".** PARTLY RIGHT: the page with no try-on was not
    run in r23; the comparison is with r20's A (17.8 to 18.5 ms, another session); c2 reached 19.2 ms.
    Corrections 11 and 12.
11. **3.7: "the picture time came within 2.5 ms of the 33.3 ms budget (once over it at the 90th
    percentile)".** PARTLY RIGHT: medians 30.6 to 31.2 ms, so 2.1 to 2.7 ms under; the 90th percentile
    was 33.3 ms (T1-c1-2-2) and 35.8 ms (T1-c2-2-2). Correction 13.
12. **3.7: way (a) twice made the after-click stop longer than 200 ms.** CONFIRMED (232 and 203 ms).
13. **3.7 and 7: "in EVERY way there are two stops AFTER the click".** PARTLY RIGHT: way (a) has
    three (its warm-up, 89 to 130 ms, first). Corrections 14 and 15.
14. **6, test 1: L1 PASS all; L2 PASS b, c1, c2, FAIL a (2 of 6), REF (3 of 6); L3 PASS all (398 to
    571 ms); L4 FAIL REF only; L6 PASS all; G1 PASS c1, c2 only.** CONFIRMED (limits of 1.5 applied to
    my R1 numbers; `judge_r23.py` lines 59 to 70 use the same limits).
15. **7, test 1: b one stop of 74 to 86 ms; today's Bc two of 69 to 85 ms; 0 stops in 12 of 12 worker
    runs; strip 17 to 19 ms; glasses 0.41 to 0.46 s; (a) worse.** CONFIRMED (R1).
16. **7, test 1: "in 4 of 12 runs its face tracker took about 29.5 ms a picture instead of about 15
    ms, right at the 33.3 ms budget".** PARTLY RIGHT: the face tracker 29.5 to 29.8 ms, the whole
    picture 30.6 to 31.2 ms (median), 2.1 to 2.7 ms under the budget; see also item 34. Correction 16.
17. **4.8: test 2, 36 of 36 VALID, throttling 1.016 to 1.171 times the formula, none repeated.**
    CONFIRMED (R2; each run name once in `logs/r23-batch-t2-judged-20261213-024511.log`).
18. **5.1: 6,462,037 bytes of body on the wire, 6,465,937 with headers, 20,324,624 unpacked, the same
    in all 36 runs, two sources agree.** CONFIRMED (R2).
19. **5.1: gzip only, 8,054,071 bytes.** CONFIRMED for Node's zlib; Python's zlib gives 8,024,574
    (R2). "8.05 MB" in section 7 is better "about 8.0 MB" (in correction 17).
20. **5.1: per-file sizes; runtime and face model 94.7% of the wire bytes; the face model hardly
    packs.** CONFIRMED (`run.json` serverSent; (2,973,827 + 3,147,397) / 6,462,037 = 94.7%).
21. **5.1: "The shop page's own HTML and four photos: 805,240 bytes".** PARTLY RIGHT: the figure also
    holds shop.js (4,150 bytes on the wire), the script with the background-download code (R2).
    Correction 18.
22. **5.2 Slow 4G: load 5.64 to 5.71 s; c1 ready 48.4 to 49.5 s, before no click; bytes before the
    click 0, 241,723, 3,215,850; click to glasses 44.06 to 44.49, 34.69 to 35.14, 19.62 to 20.15 s;
    page open to glasses 49.06 to 50.15 s; A1 43.94 to 44.43 s, page open 48.95 to 74.44 s.**
    CONFIRMED (R2; the bytes before the click are the browser's transferSize, headers included).
23. **5.2 arithmetic: 35.9 s of transfer plus 7.3 s, about 43 s; 5 MB would take about 28 s.**
    CONFIRMED (6,462,037 / 180,000 = 35.9 s; 13 x 0.5625 = 7.3 s; c1's downloads ran from 5.7 s to
    48.1 to 49.1 s; 5,000,000 / 180,000 = 27.8 s).
24. **5.2: "leaves room for about 1.7 MB".** PARTLY RIGHT: (15.0 - 5.7) s x 180,000 B/s = 1.67 MB is
    transfer alone; the 562.5 ms per request and the set-up after the download leave less.
    Correction 19.
25. **5.3 Fast 4G: load 1.18 to 1.22 s; c1 ready 10.24 to 10.57 s; c1 5.90 to 6.23 s (click 5 s),
    0.63 to 0.68 and 0.67 to 0.72 s (15 and 30 s); A1 9.52 to 10.44 s.** CONFIRMED (R2).
26. **5.3: "c1 needed 0.63 to 0.72 s here against 0.41 to 0.45 s in test 1: the first drawing of the
    real frame".** PARTLY RIGHT: the longer first drawing (351 to 381 ms in these 6 runs against 127
    to 147 ms) accounts for most of the difference; that the real frame causes it is JUDGEMENT (4.2
    says so): test 2 also differs in compressed files, page-side downloads and throttling, and no run
    drew the code-made frame under test 2's settings. Correction 20.
27. **5.4: 0 long tasks before the click in 36 of 36; strip 16.9 to 20.8 ms; click 2.1 to 7.5 ms; 0
    camera requests before; after the click 92 to 145 and 351 to 401 ms; 0 after the glasses;
    239 to 242 pictures; 0 errors.** CONFIRMED (R2).
28. **5.4: "median 31.7 to 33.0 ms in 22 of 36 runs and 19.2 to 20.1 ms in 14 (... the same split as
    in test 1, 3.4)".** PARTLY RIGHT: the counts and ranges are right (R2), but it is not the same
    split: slow in 22 of 36 runs here against 4 of 12 worker runs in test 1, and here the 90th
    percentile was over 33.3 ms in all 22 (34.6 to 36.1 ms). Correction 21.
29. **6, test 2: N1 FAIL in 36 (6,465,937 bytes with headers); N2 PASS only c1 Fast 4G 15 and 30 s
    (0.63 to 0.72 s), FAIL the other 30 (5.90 to 44.49 s); N3 FAIL in 18 of 18 (48.95 to 74.44 s); N4
    FAIL in 36, only the first drawing.** CONFIRMED (R2; `judge_r23.py` lines 90 to 93).
30. **7, test 2: Fast 4G ready after about 10.2 to 10.6 s; then 0.63 to 0.72 s; a 5-s click waits 5.9
    to 6.2 s; Slow 4G download until about 48 to 50 s; glasses about 49 to 50 s after page open; A1
    about 44 s and 10 s.** CONFIRMED (R2). The sentences say "On Fast 4G" and "On Slow 4G" without
    "simulated" (the paragraph's first line has it): reads-stronger list, correction 22.
31. **7: "The true size: 6.46 MB on the wire (brotli), 20.3 MB unpacked (8.05 MB if the host only used
    gzip), with the face part only and the real frame (the frame file itself only 0.05 MB)".** PARTLY
    RIGHT: "true" says more than one prototype's version-1 files with one small frame; the frame file
    is 0.05 MB on the wire but 0.24 MB unpacked, and D10 allows up to 3 MB (item 35). Correction 17.
32. **7: runtime and face model 95%; "under 5 MB" FAILS; 15 s on Slow 4G FAILS; both cannot hold with
    files this size (arithmetic, JUDGEMENT).** CONFIRMED (R2, item 23).
33. **7: "the real frame's first drawing stops the page for 0.35 to 0.40 s after the click (the
    code-made frame: 0.13 to 0.15 s)".** PARTLY RIGHT: the numbers are right (351 to 401 ms; c1 in
    test 1 127 to 147 ms), but that the frame causes the difference is JUDGEMENT, not isolated (item
    26). Correction 23.
34. **The lead's point 1: section 7 gives the slow worker path only for test 1.** HOLDS (counted as
    PARTLY RIGHT, incomplete): in test 2, with the real frame drawn, the slow path came in 22 of 36
    runs, median 31.7 to 33.05 ms (0.3 to 1.6 ms under 33.3 ms), 90th percentile 34.6 to 36.1 ms, over
    the budget in 22 of 22 (R2). Section 7 is milder than the evidence on target 2. In correction 16.
35. **The lead's point 2: section 8 does not say that the tested frame file is small.** HOLDS (counted
    as PARTLY RIGHT, incomplete): 50,055 bytes on the wire, 240,900 unpacked (R2); D10 (docs/11 line
    174) allows a frame file of up to 3 MB, so a catalogue frame could add up to about 3 MB (less after
    packing; not measured). Correction 24.

Cheating and misleading (brief item 3):

36. **Limits written before the runs (01:58) and not changed silently.** CONFIRMED. M23 read 1.5 at
    01:59:50 with no code yet. Today `judge_r23.py` lines 59 to 93 hold exactly 1.5's limits (L2 200
    ms, L3 1,500 ms, L4 238 pictures and 33.3 ms, G1 none and 50 ms, N1 5,000,000 bytes, N2 1,500 ms,
    N3 max(15,000, click + 1,500), N4 200 ms). Note: `judge_r23.py` was last changed at 02:09:58,
    after the judged batch started (02:09:11) but before its first run ended (02:10:11) and before any
    judged result; its limits still equal 1.5. The two written changes (2.1 the throttling check, at
    02:04 before any run; 2.3 the L2 split, reporting only) are in the file.
37. **The cases differ only in what is named.** CONFIRMED (`checker_v10_urls.py`): test 1 REF = `/app/`
    with hdel=CPU; b adds nohand=1; a adds warmlate=1; c1 = mode W with trackworker=1 and catchup=1; c2
    adds pipe=1; all with the same video, afterS, click times and probe setting per click time. Test 2:
    c1 and A1 differ only in mode (W, A). (trackworker=1 is not named in 1.2's case list; it is what
    mode W means in the driver, and the same for c1, c2.)
38. **No case re-run until it passed.** CONFIRMED (items 1 and 17; the smoke runs are named S1-, S2-,
    S2b-, S2c- and written as NOT judged).
39. **The simulated network is never called "real".** CONFIRMED (lines 14, 474, 555 say SIMULATED; line
    586 lists "a real network" as not answered). Section 7's "On Fast 4G" and "On Slow 4G" in item 30.
40. **The Chrome presets are quoted from an opened source.** CONFIRMED: the saved copy
    `work/pages/raw.githubusercontent.com/devtools-networkmanager-ts.txt` has line 73 `fastG: 'Slow
    4G'`, lines 674 to 675 the "renamed in May 2024" note, 676 to 686 and 689 to 699 the quoted
    download, upload and latency lines word for word; `logs/fetch-log.csv` line 1152 (01:53:35). The
    runs used 562.5 ms, 180,000 and 84,375 bytes a second (`run.json` netConditions). The W3C quote is
    on line 70 of the saved spec. Section 9's "two lines in logs/fetch-log.csv": there are three
    (lines 1152 to 1154; 1153 is the moved-page stub). Correction 25.
41. **The MB figures say on the wire or unpacked and whether the frame is in.** CONFIRMED for 5.1 and 6
    (N1 counts the frame file, on the wire, headers in); section 7's "0.05 MB" for the frame is not
    labelled (item 31).

### Clean-up and processes (brief item 4)

- r22, deleted as E.7 says: `work/realframe-tmp/`, `work/chrome-rig/realframe/`,
  `scripts/realframe/__pycache__/` are gone. Kept: `results/realframe/` 238 files, 27,607,080 bytes
  (26.3 MiB, as E.7's "26.3 MB"); 23 `logs/realframe-*.log`. `build_v8/frame.glb` last written
  01:24:16 (r23 read it only).
- r23, deleted as section 11 says: `scripts/proto/r23/__pycache__/`,
  `work/pages/w3c.github.io/w3c-longtasks-spec.html` and `.txt`, `results/proto/r23/judged-t1-t1-smoke.json`
  are gone; no r23 or realframe profile in `work/chrome-rig/`. Kept, exactly as stated:
  `results/proto/r23/` 251 files, 10,609,979 bytes; `logs/r23-*` 86 files, 147,679 bytes;
  `scripts/proto/r23/` 27 files, 982,899 bytes.
- E: free space figures of both tests were not re-read (time has passed).
- Processes at 03:46:20 whose command line contains "try-ON": only PID 40152,
  `powershell ... scripts\watch-progress.ps1`, started 00:52:59 (the lead's progress window, as
  expected). No node.exe; no Chrome with a `chrome-rig` profile. My own scripts ran in the foreground
  and ended; I started no background process.

### Sentences a reader could take as stronger than the evidence (brief item 3)

r22:
- E.1 "built in 22 s on this laptop": the inputs set by eye (minutes, not timed) are not in the 22 s
  (correction 1).
- E.1 size bullet: lens width, bridge (and C) read as separate checks; they are one stretch
  (correction 2).
- E.1 "a few tenths of a mm of shape error where checked", E.3 "within 0.31 mm (median)", C.2 and D.2
  medians: medians of the points already within 1 mm (corrections 3 to 6).
- E.3 and C.1 "rims, bridge and arms found": not in all photos (corrections 7, 8).
- E.1 "Mostly because my pose-finding tool picked wrong places": true for 25 of 28, but in the 3
  photos with a right pose the copy also fails (tolerance IoU 0.15 to 0.36, mean edge 13.9 to 43.4
  mm), from the assumed arms and specks in the masks; D.1b says so, E.1 only for the arms. No
  correction asked; the lead may add "and the copy also fails on the 3 right poses".
- E.3's mm figures do not repeat "card size assumed" (in corrections 4).

r23:
- 3.7 and 7 "as smooth as a page with no try-on": compared with r20's run, not re-run (11, 12).
- 7 "right at the 33.3 ms budget", and test 2's slow path left out of section 7 (16).
- 7 "The true size" and "the frame file itself only 0.05 MB" (17); section 8 silent on the frame
  size (24).
- 5.3 and 7 "the real frame's first drawing": the cause is JUDGEMENT (20, 23).
- 5.4 "the same split as in test 1" (21).
- 7 "On Fast 4G yes ... On Slow 4G NO" without "simulated" in the sentence (22). The file's title,
  "the start-up over a slow network", also has no "simulated"; no correction asked for the title.

## Round 7 totals (checker v10)

- r22: 25 numbered items (E.1, E.3 to E.5, A.5 verdicts, B.1, and 5 cheating checks).
  CONFIRMED 20, PARTLY RIGHT 5, WRONG 0, UNSUPPORTED 0. PARTLY RIGHT: items 3, 11, 14, 15, 20.
- r23: 41 numbered items (sections 2.6, 3, 4.8, 5, 6, 7, 8, the lead's two points, and 6 cheating
  checks). CONFIRMED 28, PARTLY RIGHT 13 (6, 10, 11, 13, 16, 21, 24, 26, 28, 31, 33, 34, 35), WRONG 0,
  UNSUPPORTED 0.
- Counted by `scripts/report/checker_v10_count.py` from this round's items.
- Recomputation: r23 test 1 reproduced from the raw files in all 30 runs (click to glasses within 0.1
  ms, long tasks before the click identical, picture medians within 0.15 ms except one run at the
  window's edge, no verdict change); r23 test 2 bytes reproduced from two independent records and the
  disk (6,462,037 / 6,465,937 / 20,324,624), the Slow 4G ready times of all 9 c1 runs 48.44 to 49.47 s;
  r22's card-#12 check could not be recomputed from saved points (none saved); its arithmetic was, and
  the card's own width at r22's scale came out +0.7% (supports r22's scale).

## Corrections to make (exact old text, exact new text)

Old texts are quoted from the files as they were at 03:49 (r22 last written 03:33:18, r23 03:30:19);
`scripts/report/checker_v10_oldtext.py` found each of the 28 old texts exactly once. A line break in
the file is shown as a line break with the file's indentation. Item numbers in brackets.

In r22 (`docs/research/r22-real-frame-test.md`):

1. E.1 (r22 item 3). Old:
   ```
   0.24 MB, 9,544 triangles, built in
     22 s on this laptop)
   ```
   New: `0.24 MB, 9,544 triangles, built in 22 s of computing on this laptop after the inputs set by eye,
   which took minutes of work and were not timed)`
2. E.1 (r22 item 5). Old: `U95 0.9). All inside the card's own uncertainty.` New: `U95 0.9). All
   inside the card's own uncertainty. Lens width and bridge are one check, not two: both come from the
   one stretch fitted along the lens line (1.0221).`
3. E.1 (r22 item 11). Old: `real photos with a card to about +-2% (a few tenths of a mm of shape error
   where checked), but this` New: `real photos with a card: its sizes agree with a second card photo
   (#12) within that check's own 95% uncertainty (about 2% small, U95 3.6%), and at the copy's own size
   583 of 845 rim points (69%) on card #12 lie within 1 mm of the copy's outline (median 0.31 mm among
   those 583); but this`
4. E.3 (r22 item 14). Old: `on held-out card #12 the copy's outline lies within 0.31 mm (median) of the
   rims at its own size.` New: `on held-out card #12, at the copy's own size, 583 of 845 rim points
   (69%) lie within 1 mm of the copy's outline, median 0.31 mm among those 583 (card size assumed).`
5. C.2 (r22 item 14). Old:
   ```
   503 of 782 rim points within 1 mm, median 0.23 mm,
     RMS 0.33 mm;
   ```
   New: `503 of 782 rim points within 1 mm, median 0.23 mm and RMS 0.33 mm among those 503;`
6. D.2 (r22 item 14). Old: `583 points within 1 mm, median 0.31 mm, RMS 0.47 mm;` New: `583 of 845
   points within 1 mm, median 0.31 mm and RMS 0.47 mm among those 583;`. Old: `then 667 points within
   1 mm, median 0.32 mm.` New: `then 667 of 845 points within 1 mm, median 0.32 mm among those 667.`
7. E.3 (r22 item 15). Old: `- Frame masks on plain paper: rims, bridge and arms found (SEEN on all 31).`
   New: `- Frame masks on plain paper: rims, bridge and arms found in most photos (SEEN on all 31); in
   some, most of a rim lying on the paper is not in the mask (checker v10: #4 at full size; #17, #25,
   #30 at thumbnail size).`
8. C.1 (r22 item 15). Old:
   ```
   rims, bridge and arms are found wherever they lie on the paper or a plain
   wall;
   ```
   New: `rims, bridge and arms are found on the paper or a plain wall in most photos (checker v10: most
   of a rim on the paper is missing in #4, and at thumbnail size in #17, #25, #30);`
9. B.1 (r22 item 20). Old: `the right edge is under the hand (SEEN).` New: `the right edge is under the
   hand (SEEN), except about 20 rows above the right lens (found by checker v10, not used here; with
   this file's scale they give a card width of 86.2 mm against the assumed 85.60, +0.7%).`

In r23 (`docs/research/r23-page-stop-and-slow-network.md`):

10. 3.4 (r23 item 6). Old: `on the worker path about half of the pictures' time doubled in 4 of 12
    runs;` New: `on the worker path the median picture time about doubled (16.8 to 17.7 ms to 30.6 to 31.2
    ms) in 4 of 12 runs;`
11. 3.7 (r23 item 10). Old: `as a page with no try-on (stalls of 17.0 to 19.2 ms, about one screen
    frame)` New: `as r20's page with no try-on (stalls of 17.0 to 19.2 ms here, about one screen frame;
    r20's A: 17.8 to 18.5 ms, not re-run in r23)`
12. 7 (r23 item 10). Old: `(strip stalls 17 to 19 ms)` New: `(strip stalls 17 to 19 ms; r20's page with
    no try-on 17.8 to 18.5 ms, not re-run here)`
13. 3.7 (r23 item 11). Old:
    ```
    and the picture time came within 2.5 ms of
      the 33.3 ms budget (once over it at the 90th percentile)
    ```
    New: `and the median picture time came within 2.1 to 2.7 ms of the 33.3 ms budget (90th percentile
    33.3 ms in T1-c1-2-2 and 35.8 ms, over it, in T1-c2-2-2)`
14. 3.7 (r23 item 13). Old: `in EVERY way there are two stops AFTER the click,` New: `in EVERY way there
    are at least two stops AFTER the click (three in (a): its warm-up of 89 to 130 ms comes first),`
15. 7 (r23 item 13). Old:
    ```
    New: after the click every way has
    two stops while the try-on layer opens
    ```
    New: `New: after the click every way has at least two stops while the try-on layer opens ((a) has
    three)`
16. 7 (r23 items 16 and 34). Old:
    ```
    The price of the worker: in 4 of 12 runs its face tracker took about 29.5 ms a picture instead of
    about 15 ms, right at the 33.3 ms budget (cause not proven).
    ```
    New: `The price of the worker: in 4 of 12 runs its face tracker took about 29.5 ms a picture
    instead of about 15 ms, and the whole picture 30.6 to 31.2 ms (median), 2.1 to 2.7 ms under the
    33.3 ms budget. In test 2, with the real frame drawn, this slow path came in 22 of 36 runs: whole
    picture median 31.7 to 33.0 ms (0.3 to 1.6 ms under the budget) and 90th percentile over it in all
    22 (34.6 to 36.1 ms). Cause not proven.`
17. 7 and 5.1 (r23 items 19 and 31). Old:
    ```
    **The true size: 6.46 MB on the wire (brotli), 20.3 MB unpacked** (8.05 MB if the host only used
    gzip), with the face part only and the real frame (the frame file itself only 0.05 MB).
    ```
    New: `**The measured size of version 1's try-on files: 6.46 MB on the wire (brotli), 20.3 MB
    unpacked** (about 8.0 MB if the host only used gzip), with the face part only and r22's one small
    frame (its file 0.05 MB on the wire, 0.24 MB unpacked; D10 allows a frame file of up to 3 MB, which
    was not tested).` And old: `**5.1 The true download size (the same` New: `**5.1 The measured
    download size (the same`
18. 5.1 (r23 item 21). Old: `- The shop page's own HTML and four photos: 805,240 bytes (not counted in
    the try-on's bytes)` New: `- The shop page's own HTML, its script shop.js (4,150 bytes; it holds the
    background-download code) and four photos: 805,240 bytes on the wire (not counted in the try-on's
    bytes)`
19. 5.2 (r23 item 24). Old: `load event at 5.7 s, leaves room for about 1.7 MB` New: `load event at
    5.7 s, leaves room for at most about 1.7 MB (transfer alone; the 562.5 ms per request and the
    set-up after the download leave less)`
20. 5.3 (r23 item 26). Old:
    ```
    against 0.41 to 0.45 s in test 1: the
      first drawing of the real frame (5.4)
    ```
    New: `against 0.41 to 0.45 s in test 1, mostly from the longer first drawing (351 to 381 ms in
    these runs against 127 to 147 ms; that the real frame causes it is JUDGEMENT, 4.2: no run drew the
    code-made frame under test 2's settings) (5.4)`
21. 5.4 (r23 item 28). Old: `(both c1 and A1 use the worker; the same split as in test 1, 3.4)` New:
    `(both c1 and A1 use the worker; the same two groups as in test 1, 3.4, but the slow group came
    more often, 22 of 36 runs against 4 of 12 worker runs in test 1, and its 90th percentile was over
    33.3 ms in all 22: 34.6 to 36.1 ms)`
22. 7 (r23 item 30). Old: `**Test 2: does the download finish before the click?** On Fast 4G yes,`
    New: `**Test 2: does the download finish before the click?** On Chrome's simulated Fast 4G yes,`.
    Old: `On Slow 4G NO:` New: `On the simulated Slow 4G NO:`
23. 7 (r23 item 33). Old:
    ```
    **Also new:** the real frame's first drawing stops the page for 0.35 to 0.40 s after the click (the
    code-made frame: 0.13 to 0.15 s), over the 200 ms limit in every test 2 run.
    ```
    New: `**Also new:** with the real frame, the first drawing stops the page for 0.35 to 0.40 s after
    the click (with the code-made frame in test 1, way c1: 0.13 to 0.15 s), over the 200 ms limit in
    every test 2 run; that the frame's see-through lenses cause the difference is JUDGEMENT (4.2), not
    isolated by a test.`
24. 8 (r23 item 35). Old: `- The real frame's placement and look were not judged (its lenses looked
    milky white, 4.2)` New: the same line, then a new line: `- Only one real frame file was tested, and
    it is small (50,055 bytes on the wire, 240,900 unpacked). D10 allows a frame file of up to 3 MB; a
    catalogue frame near that size would add up to about 3 MB to the 6.46 MB (less after packing): not
    measured`
25. 9 (r23 item 40). Old: ``two lines in `logs/fetch-log.csv` `` New: ``three lines in
    `logs/fetch-log.csv` (one for the moved-page stub, deleted)``

## Round 7: not done, not checked

- No run of r22 or r23 was repeated; no browser was started; no picture was rendered.
- r22: the card-#12 rim points (not saved) and so the stretch fit itself; the pose fits; builds v1 to
  v7; the focal scan; the nose pads; the three.js renders (D.5, not opened); the masks of all 31 at full
  size (only #4 at full size, the rest at thumbnail size); E.6's and E.7's times and E: readings; the
  owner's photo hashes (M22 did them).
- r23: the screenshots `shot.png` (not opened); the smoke runs; the wishlist delays (read from the
  judged file, not recomputed); the machine and gate lines (2.4, 4.6) beyond test 1's load range (3.8
  to 17.2%, 12.5 to 18.9%, 32.8 to 77.0%, reproduced); the code diff counts of 2.1; 4.1's compression
  totals (28,327,956 / 11,885,822 / 13,911,204); the brotli sizes by my own compressor (no brotli
  module on this PC; checked instead by two independent records); r19 and r20 numbers quoted for
  comparison; how the worker's own downloads behave on a real network.
- Nothing on C: or D: changed (three served files on D: only read). Only this round of docs/09
  written. Scripts kept in `scripts/report/` (all read-only on r22's and r23's files):
  `checker_v10_t1_recompute.py`, `checker_v10_t1_l2.py`, `checker_v10_t2_recompute.py`,
  `checker_v10_t2_ready.py`, `checker_v10_t2_sizes.py`, `checker_v10_urls.py`,
  `checker_v10_card12_width.py`, `checker_v10_keys.py`, `checker_v10_montage.py`,
  `checker_v10_count.py`, `checker_v10_oldtext.py`. `work/checker-v10/` (my scratch: the crop and
  montage pictures, 4 uncited trial scripts, 2 output files; 1.5 MB) deleted at the end.

Processes re-read at 03:53:11: only PID 40152 (`watch-progress.ps1`) has "try-ON" in its command line.

FINISHED 03:53 (clock read 03:53:11 before writing this line)
