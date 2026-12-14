# Step 1: what version 1 of the app will do (decisions and recommendations)

Written 2026-12-11, 23:54. Version 1 = the core live try-on only. Each point says whether the owner
DECIDED it or Claude RECOMMENDS it (with the reason and the evidence); recommendations wait for the
owner's word. Numbers come from our own tests on this laptop unless said otherwise; the report
statement or research file is in brackets.

## Test results behind these decisions: the AI prepared before the click (r19, r20)

Added 2026-12-12; corrected at 09:23 after checker v8 (round 5 of docs/09: 0 wrong, 28 said more
than the evidence, 1 without evidence). Full numbers with evidence: report section 8e (statements
8.56 to 8.63) and Appendices W and X. This laptop, Chrome, files from its own disk (no internet
time), rendered head, one scripted pointer, 3 runs per case, all judged runs valid.

- **Today, nothing prepared before the click:** first glasses 4.2 to 4.8 s after "Try on" (8.56).
- **Your idea, AI downloaded and warmed up in the background before the click (graphics chip):**
  first glasses 0.42 to 0.48 s when the click came after the preparation had finished, 9 to 10 times
  faster than today; the camera never asked before the click (8.57). Fittingbox's 3.4 to 4.9 s was
  measured over the internet, ours from the disk, so they are not compared like for like. BUT the
  shop page froze twice for about 2 s (longest block 1.9 to 2.7 s, clicks on the page waited up to
  2.5 s); a click 2 s after the page opened still got its glasses only after 2.5 to 3.0 s; 27.7 MB of
  try-on files downloaded before the click (about 13.7 MB if compressed); about 311 MB more memory
  (8.58).
- **What removed the freeze: preparing the AI on the processor (CPU):** the warm-up drops from about
  1.7 s to about 0.07 s; no stop of the shop page over the 200 ms limit (on the page, stops of up to
  about 0.1 s remain; in a worker thread, none); first glasses 0.43 to 0.54 s when prepared at page
  open (8.59).
- **What did not remove it:** a worker thread on the graphics chip (screen still stopped 0.47 to
  0.57 s); starting only when the pointer nears "Try on" on the graphics chip (only 0.5 s warning,
  so the click itself waited 1.6 to 2.0 s); smaller files (the warm-up depends mostly on where the
  model runs, not on its size) (8.60).
- **Ways that passed the freeze and speed limits and kept today's pictures a second:** prepared at
  page open on the processor, on the page (Bc, 0.43 to 0.54 s) or in a worker (Wck, 0.44 to 0.50 s,
  click at 30 s only); prepared only when the pointer nears "Try on", on the processor (Ic 0.56 to
  0.69 s, Jck 0.65 to 0.69 s); with these two nothing should load until then (from the code, not
  measured) (8.61).
- **The cost:** the hand tracker is slower on the processor (23 to 32 ms against 16 to 19 ms); the
  page's work per picture 27 to 44 ms against 22 to 30 ms, so the 33 ms budget is often exceeded;
  still about 24 to 30 pictures a second here. The time from movement to screen was not measured.
  No way passed every limit the test set itself (8.62).
- **Not answered:** a real network (with it, "prepare at page open" depends on the download finishing
  before the click), real shoppers, touch screens, switching to the graphics chip later (unknown
  whether it helps: in r19 a tracker set up after the first glasses froze the live picture about
  2 s), the hand gestures on the processor path, other devices (8.63).

## Decided by the owner

**D1. Real, live and fast is the goal of everything**
- The glasses must look real, follow the face live, and appear fast.

**D2. Version 1 runs on the web, in Chrome on a laptop first**
- Phones and other browsers come later (device tests are not part of this stage).

**D3. The processor (CPU) is the base; the graphics chip (GPU) is used when it helps**
- The owner's direction: the app must work on the CPU, and use the GPU where the device's GPU is
  good. Matches tonight's test: preparing the AI on the CPU removed the shop-page freeze (r20,
  docs/10 section I).

**D4. Nothing is bought for this product**
- No paid 3D models, tools, data or services. Only free material whose licence allows company use,
  and what we make ourselves.

**D5. Real camera for the real look; the rendered test head for measuring**
- The owner will judge the look and feel with his own laptop camera (his face stays on his laptop).
  The rendered test head stays for measuring, because there the true positions are known.

**D6. The whole head counts, not only the eyes and nose**
- Ears (where the arms rest), cheeks, lips, jaw and head shape matter for a real fit.

**D7. Start-up (Step 1 question 1, answered 2026-12-12): get the AI ready when the shop page opens,
chosen automatically per visitor**
- The owner's words: "yes i am agree to get the AI ready when the page opens (choosing automatically
  for slow connections or low memory)". So: on a fast connection with enough memory, prepare at page
  open; on a slow connection, data saver or low memory, wait for the first sign of interest. Camera
  only after "Try on" (as before). Processor (CPU) base (D3).
- NOT decided yet: where it runs (on the page or in a worker thread). The owner: "the stop 0.1 s you
  are saying for the main page freeze, that thing you need to recall before designing the system, one
  time look more deep into that", and "later will do once i will answer all the questions for step 1".
  So a deep look at the 0.1 s stop comes AFTER all Step 1 questions are answered, BEFORE the design.

**For that later deep look: what is already known (lead, 2026-12-12, from the saved r20 runs, no new
test; `scripts/report/lead_stop_parts.py`)**
- MEASURED: in all 6 runs of Bc (prepared at page open, on the page, processor) the shop page had
  exactly two stops before the click, and each is one tracker's first warm-up: the face warm-up
  76 to 97 ms and the hand warm-up 75 to 97 ms (long tasks; the animation stopped 50 to 85 ms). In the
  6 runs of Ic (started on the pointer's approach) only the face warm-up (77 to 102 ms) fell before
  the click; the hand warm-up came after it.
- Ideas to test then (JUDGEMENT, none tested): (a) run the two warm-ups after the click, while the
  camera is starting (the page waits for the camera anyway: 80 to 140 ms with the fake camera; a real
  webcam not measured); (b) version 1 without the hand tracker (R5) would leave one stop instead of
  two; (c) the worker way (no stops, about 8 ms more per picture), with a pipelined loop (r20's "not
  tried" list) to win the time back.
- Also to test then: the same start-up over a slowed network (Chrome's network throttling), to see
  whether the download finishes before the click (report 8.63).
- RESULTS (r23, 2026-12-13, checked by monitor M23 and checker v10; report 8.78 to 8.83; this laptop,
  test head, simulated network): face-only in a worker thread = 0 stops before the click in 12 of 12
  runs, glasses 0.41 to 0.46 s after the click, but its face step was about 2 times slower in 4 of 12
  runs (test 1) and 22 of 36 runs (test 2), at the edge of the 33 ms budget; face-only on the page = 1
  stop of 74 to 86 ms; every way still stops the page after the click (camera start about 0.1 s, first
  3D drawing 0.13 to 0.40 s). Download 6.46 MB on the wire (fails 5 MB); ready about 49 s after page
  open on simulated Slow 4G, about 10 s on simulated Fast 4G. "Where it runs" is still the owner's
  decision (Step 2 design).

**D8. Frame size (Step 1 question 2, answered 2026-12-12 at about 14:56): real size from the iris
for now; later a separate size application built by the owner's team mate is joined in**
- The owner's words: "yes i agree with real size from the iris, automatic, with an honest
  "approximate" fallback, an optional typed size, and the size remembered on the device but this is
  itself one separate application that my one team mate will build as separate project, once it
  will [be ready] then will integrate into this project", and "while currently development in this
  laptop i used your suggested approach only but in future when my team build stand alone
  application to get person actual dimensions then will integrate that project into my product".
- NOW (development on this laptop): the iris used as a ruler, automatically, over the first 1 to
  2 seconds; when the measurement is unsure, the average size with an honest "size approximate"
  note; an optional typed size from the shopper's own glasses (the numbers printed inside the arm,
  such as 52-18-140); the size kept on the shopper's own device for the next visit.
- LATER: the owner's team mate builds a stand-alone application that measures a person's real
  dimensions, as a separate project; when it is ready it is joined into this product.
- What this means for our code (Claude's JUDGEMENT, not a decision): keep the size part as one
  replaceable piece. The try-on asks it "what size is this face" and gets numbers back (for example
  the distance between the pupils in mm, the face width in mm, how sure it is, and where the number
  came from: iris, typed, average). Then the team mate's application can take its place without
  changing the rest. What exactly it hands over is to be agreed with the team mate.
- Still open for our part: the iris method needs the camera's focal length, which a web page does
  not get directly; how to get it, and how accurate the result is, is not tested (R2; docs/10 D1).

**D9. Version 1 is finished only when it passes 10 targets (Step 1 question 4, answered 2026-12-12
at about 17:34)**
- The owner's words: "yes i agree that version 1 is finished only when it passes these 10 targets,
  measured on the test head in Chrome on this laptop, with the look judged by your eye" (the eye is
  the owner's: the question offered "the look judged by your eye", D5). Before that he added
  "real / live / geometry correct", which became target 10, and asked whether this is like LeetCode
  test cases (yes, with the differences under "How the tests are run").
- How his words map to the targets: real = 6, 9, 10; live = 2; speed = 1; low latency = 2;
  reliable = 3; robust = 4 and the light part of 3; scalable = 1 and 8; geometry correct = 10 with 5.
- The 10 targets (Fittingbox's numbers measured on our rig, report section 8; "ours" = our prototype
  on 2026-12-12):
  1. Fast start: first glasses within 1.5 s of "Try on"; under 5 MB downloaded by the first glasses;
     usable within about 15 s on Chrome's simulated "Slow 4G". Fittingbox 3.4 to 4.9 s and 14.9 MB
     (8.24), about 95 s on Slow 4G (8.31). Ours 0.43 to 0.54 s from the laptop's disk (8.59); about
     13.7 MB compressed: FAILS the 5 MB today (8.58); Slow 4G not measured.
  2. Smooth and no delay: 30 pictures a second; picture at most 1 frame behind; glasses trail the
     face by 0.25 frame or less. Fittingbox 15 a second, 2.2 to 2.4 frames behind (8.25). Ours 24 to
     30 a second on the processor path (8.62): 30 not reached every time; 1 frame behind in r18 on
     the graphics chip path, not measured on the processor path.
  3. Never lose the glasses: 0% missing in the fast shake and under 5 px error during it; back
     within 0.3 s if the face is ever lost; no loss in side, dim or back light on the test head.
     Fittingbox missing in 67 to 83% of shake pictures, about 3 s each time (8.28); lost 2.9 s
     turning to the dark side (8.29). Ours not measured.
  4. Steady on turns and nods: error under 1.5 px. Fittingbox 1.3 to 2.2 px turns, 0.8 to 1.4 px
     nods (8.26). Ours not measured.
  5. Same size every visit: within 2% for the same head in every session. Fittingbox swung about
     10% (8.27). Ours not measured; depends on D8.
  6. Arms behind the ears: they go behind the ears and rest on them; judged by eye on the test head
     and on the owner's camera; no number yet. Others stop short or lie over the ear (8.22).
  7. Shop page and camera: no stop of the shop page over 200 ms; camera only after the shopper
     agrees; every failure says what went wrong and what to do. Ours: the first two pass on the
     processor path (8.59, 8.57); failure messages not built.
  8. The face never leaves the device: no face picture or face data sent anywhere, shown by a
     network log of each test; everything runs on the shopper's device.
  9. The look: shine of plastic or metal, see-through lenses with reflection, a shadow of the frame
     on the face; judged by the owner side by side with a real frame on his camera; details wait
     for his Q3 decision (r21).
  10. Geometry correct, checked picture by picture on the test head (its 3D shape and true head
     angle are known): nose pads on the nose and arms on the ears, no part floating off or cutting
     into the face at any angle; the frame's angle follows the head's true angle within a limit in
     degrees set before the test; the eyes sit behind the lenses where this frame would really put
     them (compared with the same 3D frame placed by contact on the 3D head); the frame's own shape
     and size from the Q3 research. Others: report 15.3; Fittingbox's lenses 9 to 13 px from the
     eye centres (8.27), ShopAR 17.3 px (8.34). Ours not measured (today a simple frame made in
     code). Limits in mm cannot be set yet: the test head's real size in mm is not fixed and its
     eyes are closed (10.6); until then pixels and degrees.
- How the tests are run (explained to the owner as the differences from LeetCode): each test
  compares a measured number with a limit; each runs several times (3 so far) and EVERY run must
  pass, not the average; targets 6 and 9 are judged by the owner's eye; the test cases and limits
  are fixed before building and never changed after a result, and the app is never tuned on the
  exact cases that judge it; the whole set runs again after every change; passing on the test head
  in Chrome on this laptop does not prove real faces, phones or other browsers (those come later).
- AMENDED 2026-12-12 at about 22:58 (the text above is kept as first decided). The owner's words: "yes
  i agree for your q4 all points", to the updated question 4 written after D10 and after his rule that
  computer-made results do not prove a real camera. Four changes:
  1. Target 1: the 5 MB by the first glasses INCLUDES the first frame's file (a frame file may be up to
     3 MB, D10), as Fittingbox's 14.9 MB included its frame. Fails today (about 13.7 MB with no real
     frame).
  2. Target 9 (the look) as decided in D10: materials set by hand per part; clear lenses with a soft
     reflection; a soft frame shadow on the face; simple room light; judged by the owner's eye side by
     side with his own real glasses on his camera.
  3. Target 10 split: (A) the frame itself: every 3D frame checked against the numbers printed inside
     its arm before use: lens width and bridge within ±0.5 mm, arm length within ±2 mm (ISO 12870, as
     in r21); nose pads the standard shape placed by a rule (D10); (B) it sits right on the face, as
     before, on the test head, plus the owner's eye check on the real camera. In r21 (computer-made
     pictures only) the frame builder met ±0.5 mm on lens width in 4 of 7 runs.
  4. Where measured: numeric targets on the test head; every target that needs no known truth (1
     start and download, 2 pictures a second, 5 same size, 7 shop page and consent and failure
     messages, 8 privacy, 6 and 9 by eye) ALSO on the owner's real camera with his own face on his
     laptop (D5); targets that need the exact true position (3, 4, 10B) get an eye check on the real
     camera. Version 1 is finished only when both pass. How to measure some targets on the real camera
     (for example the size between visits) is not built yet.
- Status on 2026-12-12: 2 targets fail (1 the download size, 2 the 30 a second on the processor
  path); 5 are not measured on our prototype (3, 4, 5, 10, and the light part of 3); 6 and 9 have
  no number. Phones, cheap PCs and other browsers are not in version 1's targets (D2). These targets
  were not checked by a separate checker.

**D10. Frames for version 1 (Step 1 question 3, answered 2026-12-12 at about 22:46, after the r21
research)**
- The owner's words: "yes i agree your all points", to the updated question 3 written after r21.
  Before that he set: "All seven frames were computer-generated, not physical glasses. so don't
  assume that this same maths, physic will going to work on real live camera" (saved as
  `memory/synthetic-results-not-real-camera.md`).
- Decided:
  1. FIRST a real-frame test: the owner's own glasses photographed front, side and top on a plain
     background (this laptop's camera or a phone); built with the way 2 code (r21's M1); size checked
     against the numbers printed inside the arm and a ruler; virtual copy compared with the real frame
     on his camera. Nothing bought. Reason: every r21 number is from computer-made pictures only.
  2. Shape: way 2, 3 photos (front, side, top) plus the printed size, 2 to 3 simple full-rim frames
     only; a standard nose-pad shape placed by a rule (no method rebuilt nose pads); every frame's size
     checked automatically against its printed numbers; each file shrunk to under 3 MB (not tried yet).
  3. Look on by default: materials chosen per part by hand and judged by the owner's eye against the
     real frame (reading them from photos failed in r21); clear lenses with a soft reflection; a soft
     frame shadow on the face; simple room light from the camera picture; small lighting files;
     quality levels per device by a speed check.
  4. The Khronos sunglasses (CC BY 4.0) only for testing, with the credit line.
  5. Later: way 5 (photos against a lit background behind the frame, with a part model fitted to the
     outlines) for thin metal and rimless frames; sports wrap and clear plastic frames; logos and
     patterns; tools for shops.
  6. Dropped: the AI photo-to-3D model (TripoSR: 3 to 24 mm off on computer-made pictures).
  7. Judged by the owner's eye on his camera (real frame against virtual copy) plus size against the
     printed numbers and a ruler; later a blind test against real photos.
  8. JUDGEMENT kept with the decision: the frame builder runs before the try-on, not live, so it can be
     its own separate piece (or project); the try-on only needs a finished glTF at real size in metres.
- Evidence: report section 8f (8.64 to 8.73) and Appendix Y; `docs/research/r21-frame-to-3d.md`.
  Not known: drawing time of the shadow and lenses; whether way 2 works on real photos at all (the
  real-frame test answers it).
- REAL-FRAME TEST RESULT (r22, 2026-12-13, the owner's thin metal glasses, one frame, card size
  assumed, some inputs set by eye; checked by monitor M22 and checker v10; report 8.74 to 8.77 and
  Appendix Z): a 3D copy was built (0.24 MB); its front's size agrees with a second card photo within
  that check's uncertainty (lens width -1.0 mm, U95 2.1 mm), but its 3D shape fit 0 of 28 held-out
  photos; arms assumed; strict ±0.5 mm cannot be judged with a card. So way 2 on real photos gets the
  front's size roughly, not the 3D shape, for this thin metal frame. A full-rim frame was not tested.

**D11. What version 1 does not have YET (Step 1 question 5, answered 2026-12-12 at about 23:07)**
- The owner's words: "yes i agree your point but remember this 11 point we are not removing and never
  think to remove any points. after completing this v1 then we need to work and complete all the point
  whatever idea i have given hand and 4d and etc. because after completing all this then our product
  is ready to launch until then in the development stage only."
- Version 1 is built and tested WITHOUT these 11, in this order of work: version 1 first, then every
  one of the 11. NONE is dropped; none may ever be proposed for removal:
  1. taking the glasses off and on by hand, natural hand interaction (the owner's idea, part B);
  2. removing the shopper's own real glasses from the picture;
  3. a personal 3D face shape kept over visits (4D);
  4. fit while smiling or talking (4D);
  5. hard frame types: rimless, thin metal, sports wrap, clear plastic (D10: way 5);
  6. switching the AI to the graphics chip after start (to be tested for a new freeze);
  7. phones, phone apps and other browsers;
  8. everything for shops (frame-making tools, dashboard, sales-effect reports, own-address hosting);
  9. anything on a server (accounts, saving or sharing photos) - only if a later decision needs it;
  10. more than one face in the picture;
  11. the team mate's stand-alone size application, joined in when ready (D8).
- Version 1 has NO hand tracker: when a hand covers the face the glasses must stay in place (added to
  target 3 with the limits of 14.12: back within 0.3 s after the hand leaves, never in a wrong place;
  on the test head and by the owner's eye on his real camera) and are drawn over the fingers. Drawing
  the fingers in front of the frame (part A) is the FIRST work after version 1 passes, and the base for
  the hand idea.
- The product is ready to launch only when version 1 AND all 11 points are complete. Until then the
  product is in the development stage.

## Recommended by Claude (waiting for the owner's word)

**R1. Start-up: prepare the AI at page open, on the CPU; camera only after "Try on"** (ANSWERED 2026-12-12: "when" decided as D7; "where" waits for the deep look on the 0.1 s stop)
- Why: measured glasses about 0.43 to 0.54 s after the click (files from the laptop's disk),
  against about 4.2 to 4.8 s with nothing prepared, and the shop page stopped at most about 0.1 s (it
  froze twice for about 2 s when prepared on the GPU) (r20; docs/10 sections H and I). Fittingbox takes 3.4 to 4.9 s (report 8.54).
- Cost: hand tracking on the CPU takes 23 to 32 ms per picture against 16 to 19 ms on the GPU;
  camera picture to drawn glasses 27 to 44 ms against 22 to 30 ms (so the 33 ms budget is often
  exceeded), still under the about 75 ms felt as "at the same time" (8.49; report 8.62).
- Open: switching to the GPU later (D3) was not tested; the GPU warm-up is the part that froze the
  page, so the switch must be tested for a new freeze. Not checked by a separate checker.

**R2. Frame size: the real size of the shopper's face, not an average** (ANSWERED 2026-12-12: D8; the iris way for now, a team mate's stand-alone size application joined in later)
- What the question means: how big the glasses look on the face. A camera picture alone cannot tell
  a big face far away from a small face close up, and Google's face tracker sets every face to one
  standard size (report 15.1). Fittingbox uses an average by default, and its frame size changed
  about 10% between sessions on the same head (8.27).
- Why real size: D1 (real). The usual ruler is the eye's iris, about 11.7 mm across in most people
  (10.6).
- Open: the iris method needs the camera's lens data (focal length), which a web page does not get
  directly; how to get it, and how accurate it is, is not tested. This is the hardest open problem of
  version 1 (docs/10 D1).

**Q3 status (owner, 2026-12-12 about 16:20): made its own deep R&D (r21) before any decision**
- The owner's words: "i think claude this question 3 is itself one standalone deep R&D thing i
  wanted you to create separate agent that do research on q3 this subtopic i have listed after the
  research result we will come back to this question and based on the finding i will decide the
  solution". The answer he is looking for: "to get the end we will get geometrically useful
  converting a real eyeglass frame into an accurate, realistic 3D model. and this all subtopic is
  reach to that solution".
- His six subtopics: 1 input acquisition (photographs, several camera angles, physical measurements,
  other sources); 2 shape reconstruction (front frame, lens openings, bridge, hinges, arms);
  3 physical dimensions (real size, not an arbitrary scale); 4 material reconstruction (plastic,
  metal, transparency, tint, surface reflections); 5 3D model generation (a complete, valid, usable
  3D file); 6 accuracy validation (an objective measure of the difference between the real glasses
  and the model).
- For every experiment he asked to measure: geometry accuracy; dimensional accuracy in millimetres;
  missing or distorted components; reconstruction time; visual similarity. And: "agent will not do
  mistake and cheating and misleading".
- Research file: `docs/research/r21-frame-to-3d.md` (agent r21). Q3 is decided by the owner after
  its results; meanwhile the Step 1 questions go on with question 4.
- The recommendation below (R3) is kept as it was given in the chat; it is NOT decided.
- RESULTS (r21 finished 21:24; checked by checker v9, corrections applied 21:56; report section 8f,
  statements 8.64 to 8.73, and Appendix Y): on synthetic pictures of 7 known frames (no real frame),
  0 of 35 runs met every limit. Closest: the parametric builder from 3 product photos and the printed
  size (M1): 0.20 to 0.33 mm average surface error on the agent's own frames, 1.09 mm on the Khronos
  frame; lens width within ±0.5 mm on 4 of 7 runs; nose pads never right; 1 to 2 s per frame; files
  5.9 to 13.6 MB. Backlit turntable outlines keep thin metal rims but the front comes out 2.4 to 2.6 mm
  too deep. The free AI model (TripoSR) was far off (3.3 to 23.9 mm). Real size and materials were the
  weakest parts. The agent's JUDGEMENT (not tested): backlit calibrated capture plus a part model
  fitted to the outlines. Waiting for the owner's Q3 decision.

**R3. Real-looking frames without buying: make our own 3D copies of real frames** (ANSWERED 2026-12-12: D10, after the r21 research; the text below is the first version, kept as it was)
- Why: D4 rules out buying; free models are fine for building and testing, but nothing shows they
  look real. The long-term way is our own photo-to-3D copies of real frames: Fittingbox makes a 3D
  frame from 2 photos in under a minute, but says it cannot ensure quality for thin, rimless or
  sports frames (report 10.12).
- For version 1: 2 to 3 frames of simple full-rim shapes first (the kind that works best from
  photos), plus real-looking materials: plastic or metal shine, clear lenses with reflections, and a
  shadow on the face.
- Open: our own photo-to-3D method does not exist yet.

**R4. Version 1 must do (targets measured against Fittingbox on the test rig)** (ANSWERED 2026-12-12: D9, grown to 10 targets; the list below is the first draft, kept as it was)
- glasses within about 1.5 s of "Try on" (R1 already measured about 0.5 s);
- 30 pictures a second (Fittingbox shows 15);
- never lose the glasses on a fast head move (Fittingbox loses them about 3 s);
- the same frame size every visit (Fittingbox swung about 10%);
- the arms hidden behind the ears (Google's tracker has no ear points: 13.16);
- the camera only after the shopper agrees.

**R5. Version 1 must NOT have yet (they come after the core works)** (ANSWERED 2026-12-12: D11; none of them is dropped, all are done after version 1, launch only after all)
- natural hand interaction (the owner's idea), 4D personal face shape, removal of the shopper's own
  glasses, phone apps, other browsers, the seller dashboard.
- Why: each adds time per picture (budget 33 ms) and new things that can break; the core first.

## Still open, to be answered before or during version 1
- How to get real size in a web page (R2): our iris way while we develop; later the team mate's
  stand-alone size application (D8).
- How to make real-looking 3D frames ourselves (R3).
- Whether switching from CPU to GPU after start causes a new freeze (R1, D3).
