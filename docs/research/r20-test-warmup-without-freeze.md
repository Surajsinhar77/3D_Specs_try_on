# r20: test of three ways to stop the AI warm-up from freezing the shop page

Started 2026-12-11 22:44:51 by the clock (agent r20, test engineer). Deadline given: 00:30.

The open problem, from r19 (`docs/research/r19-test-background-preload.md`, MEASURED there): with
everything downloaded and warmed up before the click (mode B), glasses came about 0.46 s after
"Try on" instead of about 4.3 s, but the shop page froze for 1.9 to 2.7 s, twice, during the two
warm-ups (one block of main-thread work each), and a quick click (2 s after the page loaded)
still waited about 2.6 s.

Ways to test, one change at a time, each against r19's mode B and mode A on the same shop page
with the same measurements:
1. The warm-up off the shop page's main thread (a Web Worker)
2. The preparation started only on a sign of interest, not at page load
3. Smaller official files (smaller models or runtime builds)

Labels used: MEASURED (a number from a script), SEEN (I looked at it), JUDGEMENT (my reading).

## 1. Steps, as they happen

**1.1 (22:44)** Read: `CLAUDE.md`, `memory/nexa-4-mistakes-not-to-repeat.md` (all),
`memory/rnd-stage-no-device-tests.md`, `memory/no-tables-in-documents.md`,
`docs/10-ENGINEERING-OPEN-PROBLEMS.md` (all), `docs/research/r19-test-background-preload.md` (whole),
`docs/research/r18-prototype-v3.md` sections 1.4, 3, 5.2 and 7, the code of
`scripts/proto/gesture-tryon/` (`app.js`, `shop.html`, `shop.js`, `hand-worker.js`) and r19's
`run-preload-test.js`, `run-preload-batch.ps1`, `analyze_preload.py`, `serve.js`, the judged list
- **What is already known (r18 1.4 and 3.1, MEASURED there):** MediaPipe's browser bundle runs in
  a classic Web Worker, also with the graphics-chip path (it draws on an OffscreenCanvas); r18 ran
  the hand tracker that way (`hand-worker.js`, `handworker=1`) and dropped it only for speed per
  picture (two trackers in parallel on one graphics chip: no gain). Its set-up and warm-up in the
  worker were never measured for the shop page
- **What blocks the page (r19 3.4, MEASURED there):** each warm-up on the grey picture (face 1.7 to
  1.8 s, hand 1.9 to 2.7 s) is one main-thread task
- 22:47 by the clock: no node and no test Chrome running; the owner's own Chrome is open (since
  13:58); free memory 3,371 MB

**1.2 (22:48) Test design, written before any code or run**
- **Way 1, mode W:** exactly mode B (same low-priority download after the load event, same idle
  waits, same `prepare()` call), with ONE change: `prepare()` creates one classic worker
  (`tracker-worker.js`) that loads the face and the hand model and warms both up on a grey picture;
  the shop page's main thread only sends the message and waits. Because a model set up in a
  worker cannot be moved to the page (its graphics context belongs to that thread), the live
  try-on then also runs both trackers in that worker: each camera picture is copied (a VideoFrame
  clone, moved, not copied byte by byte) to the worker, which runs face then hand one after the
  other, exactly as the page does today, and sends the points back; the page draws. Same graphics
  path (GPU) as B
- **Way 2, mode I:** exactly mode B, with ONE change: the background load starts on the first sign
  of interest instead of at the load event. The sign: the pointer comes into a zone around the
  "Try on" button (the button's box widened by 120 px to the left, right and top; not downward,
  where the wishlist button is), or a touch or focus on the button. "Button scrolled into view" is
  NOT used: on this test page the button is in view from the start, so it would equal mode B
- **The test shopper (a stand-in, not real shoppers; JUDGEMENT on what is typical):** for ALL
  modes in this test, the same movement: after the wishlist clicks (30-s runs) the pointer rests
  on the first product photo; 900 ms before the "Try on" click it moves in a straight line to the
  button's centre in 600 ms (one move event every 16 ms), rests on the button 300 ms, then clicks.
  So in mode I the sign comes some hundreds of ms before the click; how many is MEASURED per run
- **Way 3:** a desk check of which smaller official Google files exist (models and runtime
  builds), then their sizes and their set-up and warm-up times measured in the same page, and
  where the glasses sit compared with the current model on the rig's ground truth, if time allows
- **References in the same session and the same batch:** r19's mode A and mode B, run again, so
  that machine state hits all modes alike; modes take turns inside each round

## 2. Pass limits (written 22:47 by the clock, before any code was written and before any run)

Same conditions as r19: video `head-still-front` through the fake camera, visible Chrome, this
laptop, files from its own disk (no network time), the same shop page. At least 3 VALID runs per
judged case; modes take turns inside each round. Where r19 had a limit, it is kept.

- **L1 consent (must never break), every run:** 0 camera requests and 0 device lists before the
  "Try on" click; 1 camera request after it (r19 L1)
- **L2 the shop page does not freeze while the try-on gets ready.** Window: for W (and A, B) from
  the load event to 5 s before the click (30-s runs, as r19); for I from its sign of interest to
  the click. L2a longest main-thread task at most 200 ms; L2b longest stop of the moving offer
  strip at most 200 ms; L2c every wishlist click on screen within 200 ms of being sent (r19 L5,
  where wishlist clicks fall in the window); L2d the "Try on" click itself handled within 200 ms of
  being sent, in every run (30-s and 2-s). 200 ms is Google's "good" limit for Interaction to Next
  Paint (web.dev); using it here is JUDGEMENT, as in r19
- **L3 speed, click 30 s after load:** median click-to-first-glasses at most 1,500 ms (the project
  target, statement 8.54), every run at most 2,000 ms (r19 L2)
- **L4 speed, quick click 2 s after load:** L4a the median not more than mode A's median + 300 ms
  (r19 L3: the idea must never make a quick click slower than today); L4b the median at most
  1,500 ms (the project target applies to every click; r19 did not set this one)
- **L5 the try-on itself not slowed (needed because W moves the trackers to a worker):** in the 8 s
  after the first glasses, median pictures a second at least 85% of mode A's at the same click
  time, median whole-picture time at most 115% of A's (r19 L9), and no gap between two worked
  pictures longer than 500 ms in any run (r19 L4's freeze limit)
- **L6 breaks, every run:** 0 page errors, 0 WebGL contexts lost, 0 picture-loop errors, the try-on
  running at the end (r19 L8)
- **L7 bytes and memory:** no limit; reported (bytes before the click, test Chrome's memory 4 s
  before the click)
- **Way 3, smaller files:** no pass limit on size (reported against the project's 5 MB target,
  report 10.1); a smaller model counts as "usable" only if the glasses sit as well as with the
  current model on the rig's ground truth: median eye-centre error at most the current model's
  + 1 px and 90th percentile at most the current model's + 2 px (eye distance about 70 px), on the
  same frames; its warm-up judged on the shop page with L2 if it is run there
- **Validity:** a run whose page was ever hidden or whose window was ever minimized is INVALID and
  is repeated once; a run that fails for another reason stays on record as failed. The machine's
  processor load is recorded before and during every run (r19's runner)
- **What answers "removes the freeze":** a mode passes L2 (a, b, c, d) in all its 30-s runs and L2d
  in its 2-s runs, with L1, L5 and L6 also passing

## 3. Steps after the limits

**3.1 (22:48 to 22:50) Code written** (each new behaviour behind an address option; the normal
page and r19's modes A, B, C unchanged in what they do)
- New `scripts/proto/gesture-tryon/tracker-worker.js`: a classic worker that loads MediaPipe's
  bundle with `import()`, sets up the face model and the hand model (GPU), warms each up twice on
  a grey 640x480 OffscreenCanvas (as `prepare()` does on the page), then answers "detect"
  messages: face, then hand, on the same moved picture. It records every WebGL context it makes or
  loses and sends that to the page (the page's own hook cannot see a worker's contexts)
- `app.js`: option `trackworker=1` (prepare() starts the worker and waits; each picture is a
  `VideoFrame.clone()` moved to the worker; face and hand times are the worker's own, the round
  trip is logged as `tw_rt`); option `facemodel=` (another face model file, for way 3)
- `shop.js`: modes W (as B, the runner adds `trackworker=1`), I (as B, started on the sign of
  interest, section 1.2), J (I and W together); `rdir=warmup` saves under `results/proto/warmup/`
- `run-preload-test.js`: modes W, I, J; `rdir=warmup`; `approach=1` (the test shopper's movement of
  1.2: pointer on the first photo, then a straight move to "Try on" in 600 ms starting 900 ms before
  the click, 300 ms rest, click; the moves are sent without waiting for the page)
- `analyze_preload.py`: `--dir warmup`; new numbers for every run: the shop page from the load
  event to the click, from the click to the first glasses, from the sign of interest to the click,
  the click's own handling delay, the worker's set-up times
- `run-preload-batch.ps1`: `-Dir warmup`; `serve.js`: saves `dir=warmup`
- All six files passed a syntax check (node `--check`, Python `py_compile`) at 22:50

**3.2 (22:50:51)** Prototype server started in its own window. Smoke list
`scripts/proto/lists/warmup-smoke.txt` (NOT judged: W clicked at 15 s with wishlist clicks, I at
15 s, J at 2 s) started 22:50:57 in a visible window "r20 warm-up smoke runs"

**3.3 (22:51 to 22:52) Way 3, desk check: what smaller official files exist**
- **MediaPipe's browser runtime (tasks-vision 1.3.0, the version in use):** the package's full file
  list (jsDelivr's listing, saved `work/pages/data.jsdelivr.com/jsdelivr-tasks-vision-1.3.0-files.txt`)
  has only two runtime builds: `wasm/vision_wasm_internal.wasm` 14,936,533 bytes (the one in use)
  and `wasm/vision_wasm_module_internal.wasm` 14,936,553 bytes (the same build for module workers).
  There is NO smaller runtime build and no separate "no SIMD" build in 1.3.0. So the 14.9 MB
  runtime cannot be made smaller with Google's official files
- **Face models (Google's Face Landmarker page, saved
  `work/pages/ai.google.dev/google-face-landmarker-page.txt`, "Models"):** ONE bundle,
  "FaceLandmarker", float 16, version "Latest"; no lite or smaller variant is listed
- **Face Detector alone (Google's Face Detector page, saved
  `work/pages/ai.google.dev/google-face-detector-page.txt`, "Models"):** BlazeFace short-range
  (128x128, float 16), BlazeFace full-range (192x192), BlazeFace Sparse full-range ("roughly 60%
  smaller" than full-range). It gives a box and 6 points (both eyes, nose tip, mouth, both ear
  tragions), NOT the 478 3D points: no head turn up/down or sideways from it
- **What is inside the face bundle already on this PC** (`scripts/proto/task_parts.py`, MEASURED):
  `face_detector.tflite` 229,746 bytes, `face_landmarks_detector.tflite` 2,553,590,
  `face_blendshapes.tflite` 955,312 (expressions; the prototype does not use them),
  `geometry_pipeline_metadata_landmarks.binarypb` 19,376. The hand bundle: hand detector 2,339,878,
  hand points model 5,478,949
- **Rule 23:** Google's `blaze_face_short_range.tflite` answers 229,746 bytes (a header request to
  `storage.googleapis.com/mediapipe-models/face_detector/blaze_face_short_range/float16/latest/`,
  22:51), the same size as the `face_detector.tflite` inside the bundle already on this PC. So it is
  NOT downloaded; the copy inside the bundle is used (same size; whether the bytes are identical is
  NOT checked, since that needs the download)
- **So the only smaller official choices are:** (a) the face detector alone, 0.23 MB instead of
  3.76 MB, with 6 flat points; (b) the face bundle without the expressions model, 2.80 MB instead of
  3.76 MB (made by re-packing Google's own parts; that file is then not an official download);
  (c) nothing for the runtime, which is 75% of the face part's bytes
- **Label:** MEASURED (sizes), SEEN (the pages); the reading is JUDGEMENT

**3.4 Smoke runs (22:51 to 22:55; NOT judged; one run each; log
`logs/proto-preload-warmup-smoke-20261211-225058.log` and `...-smoke2-...`; numbers printed by
`scripts/proto/show_warmup.py` and `show_gaps.py`)**
- `WS1-W15` (W, worker on the graphics chip, click at 15 s): the shop page's main thread had **0
  long tasks** (r19's B: two of 1.9 to 2.7 s). BUT the offer strip still stopped **333 to 567 ms**,
  five times, exactly while the worker warmed up (face warm-up 448 to 2,218 ms after load, hand
  2,301 to 4,214 ms; the browser's "long animation frame" entries of 405 to 576 ms with **0 ms
  blocking**, so the page's thread was free and the picture still did not reach the screen);
  wishlist clicks waited up to 384 ms. Click to first glasses 496 ms. The worker's own times: face
  warm-up 1,770 ms, hand warm-up 1,913 ms (the same as on the page in r19). After the start: 20.3
  pictures a second, face 21.6 ms and hand 20.9 ms in the worker (r19's B on the page: 27.6 a
  second, face about 15.6 ms)
- JUDGEMENT: the warm-up on the graphics chip keeps the browser's graphics process busy (it is
  shared by all of the page's drawing), so moving it to another thread frees the page's script but
  not the screen. Not proven which part of the graphics process waits
- `WS2-I15` (I, the sign of interest, click at 15 s): the sign came **505 ms** before the click
  (pointer entering the zone); the face warm-up on the page then began during the movement, so the
  click itself was handled **2,691 ms** late, and the first glasses came **6,243 ms** after the click
  (slower than r19's A, about 4.3 s): the freeze moved onto the click
- `WS3-J2` (J = I with the worker, click at 2 s): click handled 3 ms after it was sent, 0 long
  tasks before the click, glasses 4,727 ms after the click (the set-up started only 513 ms before
  the click)
- `WS4-Wcpu15` (W with the processor path for both trackers, `fdel=CPU;hdel=CPU`, click at 15 s):
  warm-ups **85 ms (face) and 76 ms (hand)** instead of 1.8 to 1.9 s; the whole background set-up
  644 ms; 0 long tasks; the strip never stopped longer than **17.4 ms**; wishlist clicks on screen
  within **19.1 ms**; click to first glasses **458 ms**. BUT after the start only **18.9 pictures a
  second** (face 21.3 ms, hand 28.6 ms in the worker, on the processor)
- In all four: 0 camera requests before the click, 0 contexts lost, 0 errors, running at the end.
  The worker made 2 WebGL contexts before the click also on the processor path (seen by the
  worker's own hook)
- **Label:** MEASURED (one run each, design checks)

**3.5 (22:56) What is added to the judged runs because of 3.4, before any judged run**
- **Wc = W on the processor path** (one change against W: `fdel=CPU;hdel=CPU`). The brief's "if
  the graphics path in a worker does not work, try the CPU delegate": the graphics path in a worker
  DOES work (MediaPipe draws on an OffscreenCanvas in the worker; 3.4), but it does not stop the
  screen from stopping, so the processor path is judged too
- **Bc = B on the processor path, no worker** (one change against B): to tell how much of Wc's
  result comes from the worker and how much from the processor path
- **Jc = J on the processor path** (the combination: start on the sign of interest, set up in a
  worker on the processor path)
- The limits of section 2 are unchanged. L5 (pictures a second at least 85% of A's) applies to Wc,
  Bc and Jc as to every mode

**3.6 (22:56:52) Judged batch started** in a visible window "r20 warm-up judged runs": list
`scripts/proto/lists/warmup-judged.txt`, 42 runs: three rounds of A, B, W, Wc, Bc, I, Jc clicked
30 s after load (wishlist clicks, memory reading) and the same seven clicked 2 s after load; log
`logs/proto-preload-warmup-judged-20261211-225652.log`; one waiter on its "done" file. Free memory
before it 3,598 MB (22:56). The server was restarted at 22:56:48 before it (new routes for way 3,
no change for the runs). Judging script `scripts/proto/judge_warmup.py` (written during the batch,
tried on the smoke list only)

**3.6a (23:23) For the owner: why the same page opens again and again; what the letters mean**
- Every run opens a NEW test Chrome window with the SAME test shop page ("Demo optician shop",
  round metal frame R-01) and the SAME rendered still head as camera. This is on purpose: each run
  must start from nothing (fresh browser, nothing kept from the run before), and every way must get
  exactly the same page and the same picture, so that the numbers can be compared. Inside each run
  the test clicks "Add to wishlist" every quarter second, waits until 30 s (or 2 s) after the page
  opened, moves the pointer to "Try on" and clicks it; the try-on layer then shows the head with
  the glasses for 8 s, and the window closes. So from outside it looks the same every time; what
  changes is what happens behind the page, measured by the scripts. The test was never stuck
- The letters, in plain words:
  - **A** = today: nothing of the try-on loads until the shopper clicks "Try on" (reference)
  - **B** = r19's idea: everything downloads and warms up in the background right after the shop
    page opens, on the page's own thread (reference; this is the one that froze the page)
  - **W** = B, but the warm-up runs in a separate thread (a worker) on the graphics chip
  - **Wc** = W, but the AI runs on the processor instead of the graphics chip
  - **Bc** = B on the processor, without a separate thread (to see which of the two changes helps)
  - **I** = B, but started only when the shopper's pointer comes near "Try on" (sign of interest)
  - **Jc** = I and Wc together: start on the sign of interest, warm up in a worker on the processor
- Each letter runs twice per round: clicked 30 s after the page opened (with the wishlist clicks)
  and 2 s after (a quick shopper). Three rounds, so 3 runs of each

**3.6b Progress of the judged batch (lines from its log; click-to-glasses MEASURED)**
- **Round 1 done 22:56:56 to 23:07:55, 14 of 14 runs VALID.** Click 30 s after load, click to first
  glasses: A 4,380 ms, B 440, W 460, Wc 429, Bc 460, I 3,924, Jc 580. Click 2 s after load: A
  4,789, B 2,835, W 3,185, Wc 498, Bc 501, I 4,589, Jc 661
- **Round 2 done 23:07:55 to 23:18:58, 14 of 14 VALID.** At 30 s: A 4,425, B 447, W 515, Wc 483,
  Bc 434, I 3,882, Jc 621. At 2 s: A 4,785, B 2,994, W 3,167, Wc 486, Bc 498, I 4,640, Jc 754
- **Round 3 done 23:18:58 to 23:30:14, 14 of 14 VALID.** At 30 s: A 4,524, B 481, W 521, Wc 914,
  Bc 501, I 4,179, Jc 585. At 2 s: A 4,708, B 3,007, W 3,927, Wc 459, Bc 538, I 4,737, Jc 594
- **The judged batch finished 23:30:14: 42 of 42 runs VALID** (window never minimized, page never
  hidden), none failed, none repeated. Judged in section 4

**3.6c (23:25 to 23:31) Added after seeing rounds 1 and 2 (so NOT blind; limits unchanged)**
- In rounds 1 and 2, the modes with the worker (W, Wc, Jc) showed far fewer camera pictures worked
  per second after the start (10 to 20 against A's 29), while the trackers' own times inside the
  worker were close to the page's. My reading of `app.js` (JUDGEMENT): with the trackers on the
  page, one picture's work is one block, so a camera picture that arrives meanwhile is delivered
  after the block; with the worker, the page is free while it waits, the browser's "new camera
  picture" call comes in while the loop is busy, and my loop DROPS that picture. So part of the
  worker's slowness may be my integration, not the worker
- Change written 23:30 (one change, address option `catchup=1`, off by default; written after the
  batch had finished, so no judged run used it): a picture that arrives while busy is worked on
  right after the current one
- New list `scripts/proto/lists/warmup-combo.txt`: **Ic** (I + the processor path on the page, no
  worker: the two parts that did best in rounds 1 and 2), 3 runs at 30 s and 3 at 2 s; **Wck** (Wc +
  `catchup=1`) 3 runs at 30 s; **Jck** (Jc + `catchup=1`) 3 runs at 2 s. Judged against the A runs
  of the main batch (same evening, about 15 to 40 minutes earlier, not interleaved)
- 23:31:00: one visible window "r20 way 3 checks then combination runs" started: first the 15 way-3
  runs (`small-face.txt`), then the 12 combination runs; one waiter on the last "done" file. Free
  memory 3,262 MB at 23:30; no test Chrome left from the batch

**3.7 (22:56 to 22:58) Way 3 method, written before its runs**
- `scripts/proto/make_small_face.py` wrote into `work/r20/` (MEASURED): `face_detector.tflite`
  229,746 bytes (taken from Google's bundle, bytes unchanged) and `face_landmarker_noblend.task`
  2,803,152 bytes (Google's bundle without its expressions model, 26% smaller). The source bundle's
  SHA-256 equals the one in `work/downloads/RECORD.md` (64184e22...), so it is the file downloaded by
  r17
- New page `scripts/proto/gesture-tryon/check-small-face.html` and runner `run-small-face.js`
  (batch `run-small-face-batch.ps1`, list `scripts/proto/lists/small-face.txt`): a fresh visible
  Chrome per run; ONE face model set up on the page's main thread, its set-up and its warm-up on
  the grey picture timed (as `prepare()` does); then the model runs on all 14 sample frames of
  `head-v1-front` and 14 of `head-v1-side` (28 still pictures, frontal and turned heads) and its two
  eye centres are compared with the rig's ground truth. For the full model the eye centre is the
  middle of the two eye corners, exactly as `app.js` places the glasses; for the detector, its two
  eye points. Models: the full bundle (graphics chip and processor), the bundle without expressions
  (graphics chip), the detector alone (graphics chip and processor); 3 runs each, taking turns
- Runs after the judged batch (one heavy job at a time)

**3.8 Does MediaPipe's graphics-chip path work in a worker? Yes, in Chrome (evidence)**
- In the code of `vision_bundle.mjs` (1.3.0, SEEN 22:59): the loader uses `importScripts` when it
  exists (a classic worker), else a script tag; a function picks `OffscreenCanvas` whenever it
  exists, except in Safari before version 17 (user-agent check). The graphics context is asked
  for with `getContext("webgl2")`, falling back to `"webgl"`
- In the runs (MEASURED, 3.4): the worker made 2 WebGL contexts (seen by the worker's own hook),
  and its warm-ups took 1.77 and 1.91 s on the graphics path against 0.085 and 0.076 s on the
  processor path, so the graphics path really ran in the worker
- Not tested: Safari, Firefox, phones (outside this R&D stage)

## 4. The judged batch against the limits (42 runs, 22:56:56 to 23:30:14)

Numbers from `scripts/proto/judge_warmup.py` (written to `results/proto/warmup/judged-warmup-judged.json`;
each run's numbers in `results/proto/warmup/WJ-*/summary.json`). Three runs per case, in run order.
"Freeze window": from the load event to 5 s before the click (A, B, W, Wc, Bc), from the sign of
interest to the click (I, Jc). Machine processor load (all cores): 3.2 to 18.5% in the 3 s before
each run, median 12.5 to 29.3% and highest 37.3 to 75.8% during the runs. All labels MEASURED,
except where JUDGEMENT is written.

**4.1 A, today (reference)**
- Click 30 s: glasses 4,380, 4,425, 4,524 ms (median 4,425). Shop page: 0 long tasks, strip stopped
  at most 17.8 to 18.5 ms, wishlist clicks on screen within 20.7 to 21.1 ms. After the start 29.0 to
  29.8 pictures a second
- Click 2 s: glasses 4,789, 4,785, 4,708 ms (median 4,785)
- L1, L2, L5, L6 PASS; L3 and L4b FAIL (today's speed)

**4.2 B, r19's background load (reference): the freeze is reproduced**
- Click 30 s: glasses 440, 447, 481 ms (median 447). Freeze window: longest task 2,352, 2,165,
  2,133 ms; strip stopped up to 2,334, 2,150, 2,133 ms; wishlist clicks waited up to 2,195, 1,957,
  1,934 ms. Background set-up 4.5 to 4.7 s
- Click 2 s: glasses 2,835, 2,994, 3,007 ms (median 2,994); the click itself handled 214, 359,
  324 ms late (it landed in a warm-up)
- **L2 FAIL (30 s), L2d FAIL (2 s), L4b FAIL;** L1, L3, L4a, L5, L6 PASS

**4.3 W, set-up in a worker on the graphics chip (way 1 as asked)**
- Click 30 s: glasses 460, 515, 521 ms (median 515). Freeze window: **0 long tasks** on the page's
  thread in all 3 runs, BUT the strip stopped up to **467, 517, 567 ms** and wishlist clicks waited
  up to **286, 417, 357 ms** (the screen waits for the graphics process while the worker warms up;
  smoke run 3.4)
- Click 2 s: glasses 3,185, 3,167, 3,927 ms (median 3,185); the click handled 3 to 4 ms after it
  was sent (no long task); before the click the strip stopped up to 333 to 384 ms
- After the start only **10.4, 10.3, 16.3 pictures a second** at 30 s (A: 29.1), whole picture 40
  to 55 ms; the longest gap between two worked pictures 166 to 199 ms
- **L2 FAIL (L2a passes, L2b and L2c fail), L5 FAIL, L4b FAIL;** L1, L2d, L3, L4a, L6 PASS

**4.4 Wc, set-up and trackers in a worker on the processor**
- Click 30 s: glasses 429, 483, 914 ms (median 483). Freeze window: **0 long tasks; strip stopped at
  most 17.2, 18.1, 50.0 ms; wishlist clicks within 20.1, 20.1, 19.9 ms** (A: 18 ms and 21 ms). The
  background set-up took only 655 to 720 ms (warm-ups 82 to 104 ms each, against 1.8 to 2.3 s on
  the graphics chip)
- Click 2 s: glasses 498, 486, 459 ms (median 486); click handled within 4 ms
- After the start **19.9, 20.0, 9.0 pictures a second** at 30 s (A 29.1) and 14.5 to 19.9 at 2 s;
  whole picture 32 to 90 ms. The third 30-s run (914 ms to glasses, 9.0 a second) had the busiest
  machine of its case (75.8% highest)
- **L2 PASS, L2d PASS, L3 PASS, L4a and L4b PASS; L5 FAIL** (68% and 56% of A's pictures a second);
  L1, L6 PASS

**4.5 Bc, the processor path on the page itself, no worker**
- Click 30 s: glasses 460, 434, 501 ms (median 460). Freeze window: longest task **76, 83, 92 ms**;
  strip stopped up to **50, 67, 83 ms**; wishlist clicks within 21, 86, 21 ms. Background set-up
  620 to 700 ms
- Click 2 s: glasses 501, 498, 538 ms (median 501); click handled within 4.4 ms; before the click the
  longest task 84 to 97 ms, strip stops up to 83 to 85 ms
- After the start **29.5, 28.4, 28.4 pictures a second** at 30 s (98% of A's) and 24.5 to 27.8 at
  2 s (88%); but the whole picture takes longer: median 29.2 to 40.4 ms against A's 22.2 to 22.5
  (137% at 30 s, 148% at 2 s). Face tracker 15.4 to 20.2 ms (about as on the graphics chip), hand
  tracker 24.2 to 29.1 ms (graphics chip 16 to 17.5 ms)
- **L2 PASS, L2d PASS, L3 PASS, L4a and L4b PASS; L5 FAIL by the whole-picture time** (pictures a
  second pass: 98% and 88% of A's, limit 85%); L1, L6 PASS

**4.6 I, B started on the sign of interest (way 2 as asked)**
- The sign came **501, 511, 515 ms** before the click at 30 s and 497 to 504 ms at 2 s (the pointer
  entering the zone; the test shopper of 1.2)
- Click 30 s: glasses 3,924, 3,882, 4,179 ms (median 3,924); the click itself handled **1,662, 1,558,
  1,772 ms** late, because the face warm-up (one task of 1,718 to 1,837 ms) began during the
  pointer's movement and was running when the click came
- Click 2 s: glasses 4,589, 4,640, 4,737 ms (median 4,640, A 4,785); click handled 1,824 to
  1,980 ms late
- No freeze while the shopper only browses (load to 5 s before the click: 0 long tasks, strip at
  most 17.7 to 18.4 ms), and the memory before the sign equals A's (600 to 605 MB working set)
- **L2 FAIL (L2a and L2d), L3 FAIL, L4b FAIL;** L1, L4a, L5, L6 PASS. JUDGEMENT: the sign of
  interest alone moves the freeze from the browsing time onto the click itself, which is worse

**4.7 Jc, sign of interest + worker on the processor (the combination)**
- Sign 501 to 527 ms before the click
- Click 30 s: glasses 580, 621, 585 ms (median 585); click 2 s: 661, 754, 594 ms (median 661)
- From the sign to the click: 0 long tasks, strip at most 16.8 to 17.3 ms; clicks handled within
  2.5 to 6.1 ms; nothing loads while the shopper only browses
- After the start 20.1 to 20.6 pictures a second at 30 s, 14.0 to 20.0 at 2 s (63 to 71% of A's)
- **L2 PASS, L2d PASS, L3 PASS, L4a and L4b PASS; L5 FAIL;** L1, L6 PASS

**4.8 Every run, every mode**
- L1 consent: 0 camera requests and 0 device lists before the click, exactly 1 camera request, in
  42 of 42 runs
- L6 breaks: 0 page errors, 0 WebGL contexts lost, 0 picture-loop errors, try-on running at the end,
  42 of 42
- Bytes before the click (prototype server, not compressed): A 818,827; B and Bc 28,573,503; W, Wc
  28,578,817 (the worker file added); I and Jc 28,573,503 / 28,578,817 too, because the sign came
  0.5 s before the click and the files came from this laptop's disk in that time. A shopper who
  never shows interest would download only the shop page in I and Jc (no such run was made)
- Test Chrome memory 4 s before the click (working set / private, MB): A 592 to 605 / 294 to 302;
  B 897 to 913 / 606 to 615; W 912 to 937 / 619 to 644; Wc 802 to 807 / 498 to 503; Bc 761 to 782
  / 459 to 475; I 602 to 605 / 299 to 304; Jc 600 to 609 / 299 to 308 (I and Jc had loaded nothing
  yet at that moment)

**4.9 What the batch shows, in short (JUDGEMENT on the numbers above)**
- What causes the freeze is the warm-up on the GRAPHICS CHIP (1.8 to 2.3 s per tracker). Moving it
  to a worker frees the page's script but not the screen (W: strip stops up to 0.57 s). Running the
  trackers on the PROCESSOR makes the warm-up about 20 times shorter (82 to 104 ms) and removes the
  freeze, with or without a worker (Wc, Bc, Jc pass L2)
- The price of the processor path is the live try-on: the hand tracker takes 24 to 29 ms per
  picture instead of 16 to 17 ms. On the page (Bc) the try-on still worked 28 to 29.5 pictures a
  second at 30 s, but each picture took 29 to 40 ms instead of 22 ms. Through the worker (Wc, Jc)
  only 9 to 20.6 pictures a second, partly because of how my loop waits for the worker (3.6c;
  tested in section 6)
- Starting on a sign of interest (I) does not stop the freeze by itself: with a 0.5 s warning it
  moves the 1.7 to 2.0 s block onto the click. Together with the processor path (Jc) it works:
  no freeze, glasses 0.58 to 0.75 s after the click, nothing loaded until the pointer comes near

## 5. Way 3, smaller files: results (15 runs, 23:31:04 to 23:35:35, all VALID)

Numbers from `scripts/proto/analyze_small_face.py` (`results/proto/warmup/checks/summary-small-face.json`).
Each run: a fresh visible Chrome, one face model on the page's own thread. Eye error = distance
between an eye centre found and the true eye centre, both eyes of 28 still rig pictures (14 of
`head-v1-front`, 14 of `head-v1-side`), 640x480, eye distance about 70 px; the eye positions were the
same to 0.0 px in all 3 runs of each model, so the error is given once. The limit (section 2): median
at most the current model's + 1 px (3.94), 90th percentile at most + 2 px (10.37). All MEASURED.

**5.1 The current face bundle on the graphics chip (reference)**
- 3,758,596 bytes; set-up 199 to 219 ms; warm-up **1,671 to 1,753 ms** (one task of 1,716 to
  1,807 ms); then 23.9 to 25.7 ms a still picture
- Eye error median **2.94 px**, 90th percentile **8.37 px**, largest 12.47 px; found 28 of 28

**5.2 The same bundle without the expressions model (smaller file)**
- **2,803,152 bytes (0.96 MB, 25% less)**; set-up 162 to 183 ms; warm-up **1,670 to 1,683 ms** (one
  task of 1,716 to 1,728 ms)
- Eye positions identical to the full bundle (2.94 / 8.37 px): **usable** by the limit
- JUDGEMENT: saves download, does NOT remove the freeze (the warm-up stays about 1.7 s). It is
  Google's parts re-packed, not a file Google publishes

**5.3 The face detector alone on the graphics chip (smallest file)**
- **229,746 bytes (94% less)**; set-up 152 to 163 ms; warm-up **814 to 828 ms** (one task of 856
  to 867 ms); 7.4 to 8.0 ms a picture
- Eye error median **4.25 px**, 90th percentile **11.99 px**, largest 37.66 px: **NOT usable** by
  the limit (both over). It also gives only 6 flat points, so the glasses could not turn with the
  head (JUDGEMENT from what the model outputs, 3.3)
- Still a 0.86 s block: smaller, but still a freeze over 200 ms

**5.4 The processor path, for comparison (the same files)**
- Full bundle on the processor: warm-up **70 to 79 ms**, longest task **116 to 125 ms**, 15.5 ms a
  still picture; eye error median **2.92 px**, 90th percentile **9.96 px** (largest 12.40):
  **usable** by the limit (p90 1.6 px worse than on the graphics chip)
- Detector alone on the processor: warm-up 44 to 51 ms, longest task 82 to 93 ms; eye error median
  3.84, p90 8.70 px (inside the limit by these numbers, but the largest error 28.63 px and no head
  turn, as 5.3)

**5.5 Way 3 in short (JUDGEMENT)**
- No smaller official runtime exists (3.3): the 14.9 MB WebAssembly runtime stays
- The only smaller face model that keeps the 3D face points is the bundle without its expressions
  part: 0.96 MB less, same eye positions, same 1.7 s warm-up. The detector alone is 94% smaller but
  places the eyes worse and has no head turn
- **Smaller files do not remove the freeze.** The warm-up time depends on where the model runs
  (graphics chip about 1.7 s, processor about 0.07 s), not on the file size

## 6. The combination and the catch-up fix: results (12 runs, 23:35:36 to 23:44:45, all VALID)

List `scripts/proto/lists/warmup-combo.txt` (section 3.6c; added after seeing rounds 1 and 2, so
these cases are NOT blind; limits unchanged). Judged by `judge_warmup.py` with both lists, against
the A runs of the main batch (`results/proto/warmup/judged-warmup-judged+warmup-combo.json`). Log
`logs/proto-preload-warmup-combo-*.log`. All MEASURED.

**6.1 Ic: start on the sign of interest + the processor path on the page (no worker)**
- Sign 500 to 523 ms before the click
- Click 30 s: glasses **556, 567, 658 ms** (median 567). From the sign to the click: longest task
  **81, 77, 102 ms**, strip stopped at most **67, 50, 33 ms**; the click handled 3.2, 10.0, 23.9 ms
  after it was sent
- Click 2 s: glasses **635, 630, 688 ms** (median 635); longest task before the click 79 to 95 ms;
  click handled 8.7 to 21.5 ms after it was sent
- After the start **29.3 to 30.0 pictures a second** at 30 s (103% of A) and 27.4 to 28.4 at 2 s
  (94%); whole picture 29.2 to 32.4 ms at 30 s (A 22.2 to 22.5: 143%) and 36.7 to 37.2 at 2 s
- Memory 4 s before the click: 603 to 616 MB working set (as A: nothing loaded yet)
- **L1, L2, L2d, L3, L4a, L4b, L6 PASS; L5 FAIL by the whole-picture time only** (pictures a second
  pass)

**6.2 Wck: Wc + `catchup=1` (no camera picture dropped while the worker works)**
- Click 30 s: glasses **439, 473, 497 ms** (median 473). Freeze window: 0 long tasks; strip stopped
  at most 33.2, 18.0, 17.9 ms; wishlist clicks within 21.3, 36.0, 33.8 ms
- After the start **28.4, 29.6, 24.1 pictures a second** (Wc without the fix: 19.9, 20.0, 9.0), 98%
  of A's median; whole picture (camera picture to drawn glasses, including the trip to the worker
  and back) 37.3 to 39.6 ms against A's 22.2 to 22.5 (172%)
- **L1, L2, L3, L6 PASS; L5 FAIL by the whole-picture time only** (pictures a second pass). So the
  drop to 20 pictures a second in Wc and Jc WAS my loop dropping pictures (3.6c), now shown by one
  change

**6.3 Jck: Jc + `catchup=1` (click 2 s)**
- Sign 503 to 506 ms before the click; glasses **670, 693, 646 ms** (median 670); 0 long tasks and
  strip at most 17.3 ms before the click; click handled within 3.2 ms
- After the start **25.0, 27.0, 26.9 pictures a second** (92% of A's 29.3 at 2 s; Jc without the
  fix 14.0 to 20.0); whole picture 27 to 43.5 ms
- **L1, L2d, L4a, L4b, L6 PASS; L5 FAIL by the whole-picture time only**

**6.4 Which cases pass everything except the whole-picture time (JUDGEMENT on 4 and 6)**
- No case passes ALL limits: every case that removes the freeze runs the hand tracker on the
  processor, and each camera picture then takes 29 to 40 ms from camera to drawn glasses instead of
  about 22 ms (L5's 115% limit). The pictures a second stay at today's level only in Bc, Ic, Wck and
  (92%) Jck
- Freeze removed (L2 and L2d pass in every run) and glasses within 1.5 s also for the quick click:
  Wc, Bc, Jc, Ic, Wck, Jck. Of these, the ones that also keep the live try-on at today's pictures a
  second: **Bc / Ic (no worker)** and **Wck / Jck (worker with the catch-up fix)**
- Between them: the worker keeps the shop page's own thread completely free (0 long tasks; strip
  at most 18 to 33 ms), the page-only way leaves blocks of 76 to 102 ms (under the 200 ms limit);
  the worker adds about 8 ms more from camera picture to drawn glasses (37 to 40 ms against 29 to
  32 ms for Ic at 30 s)

## 7. The answer for the owner, in plain words (written 23:45)

**Which way removes the freeze? Running the AI on the processor instead of the graphics chip. Not
the worker alone, not the late start alone, not smaller files.**

What freezes the shop page is the first "warm-up" of each tracker on the graphics chip: 1.7 to
2.3 seconds of work in one block (B: the page stopped 2.1 to 2.35 s, clicks waited up to 2.2 s,
measured again tonight). On the processor the same warm-up takes 0.07 to 0.10 s, about 20 times
less.

1. **Worker (way 1), as asked, on the graphics chip:** the page's own thread is free (0 blocks),
   but the screen still stops 0.47 to 0.57 s while the worker warms up, and clicks wait up to
   0.42 s. Over the 0.2 s limit: it does NOT remove the freeze. On the processor in a worker it
   does: the page never stopped more than 50 ms, clicks showed within 20 ms, glasses 0.48 s after
   the click, also 0.49 s when the shopper clicks 2 s after the page opened
2. **Start on a sign of interest (way 2) alone makes it worse:** the pointer gives only about 0.5 s
   of warning, so the 1.7 s block lands on the click itself (the click answered 1.6 to 2.0 s late,
   glasses 3.9 to 4.7 s). Together with the processor path it works: no freeze, glasses 0.56 to
   0.69 s after the click (Ic and Jck), and nothing is downloaded or held in memory until the pointer comes near
   "Try on" (memory before that equal to today's page)
3. **Smaller files (way 3) do not remove the freeze:** Google publishes no smaller runtime (the
   14.9 MB part stays); dropping the unused expressions model saves 0.96 MB with the same eye
   positions but the same 1.7 s warm-up; the face detector alone is 94% smaller but still warms up
   0.8 s, places the eyes worse and cannot turn the glasses with the head

**Best measured so far (combination):** start on the sign of interest and run on the processor (Ic
on the page, or Jck in a worker): no freeze, the quick click and the late click both get glasses in
about 0.6 to 0.7 s (target 1.5 s; today about 4.4 to 4.8 s), the live try-on still about 25 to 30
pictures a second. If the background load at page open is kept (no sign of interest), Bc or Wck:
no freeze, glasses about 0.46 to 0.50 s.

**What it costs:** on the processor the hand tracker is slower (24 to 29 ms against 16 to 17 ms a
picture), so each picture takes about 29 to 40 ms from camera to drawn glasses instead of about
22 ms. The pictures a second stay at today's level on this laptop, but this breaks my own limit
(at most 15% slower), so no way passed every limit. On a slower computer this extra time matters
more (not tested: no device tests in this stage).

Measured only on this laptop in Chrome, files from its own disk, a rendered head, a scripted
pointer; 3 runs per case; all 69 judged runs (54 shop-page runs, 15 model checks) and the 4 smoke
runs were valid, none failed.

## 8. What this test did not answer

- Only this laptop (Intel i7-1355U, built-in graphics), Chrome, files from its own disk (no network
  time), a rendered still head through a fake camera, visible windows. No phone, no cheap PC, no
  Safari or Firefox (outside this R&D stage; the bundle's code skips OffscreenCanvas in Safari
  before 17, 3.8)
- The sign of interest was tested with ONE scripted pointer movement (600 ms move, 300 ms rest),
  not with real shoppers; how early real shoppers show interest is not measured. Touch screens (no
  pointer before the tap) were not tested: there the sign would come only with the tap itself
- On a real network the download after the sign of interest takes time (28.6 MB as served here,
  about 13.7 MB compressed, r18); here the files came from the disk in a fraction of a second, so
  I and Jc are measured at their best case
- A shopper who never comes near "Try on" (I, Jc, Ic): no run was made; that such a visitor
  downloads nothing of the try-on follows from the code (the load starts only on the sign), not
  from a measurement
- Placement accuracy of the processor path was checked on 28 still rig pictures (section 5), not
  in the moving live loop; the gesture tests (pinch, take-off) were not repeated on the processor
  path or in the worker
- Why the screen stops while a worker warms up on the graphics chip (W) is not proven; the reading
  "the graphics process is shared" is JUDGEMENT from long animation frames with 0 ms blocking
- Not tried: the face tracker on the processor with the hand tracker on the graphics chip; the hand
  tracker on the processor in its own worker beside the face on the page; a pipelined worker loop
  (next picture sent while the previous one is drawn); the full-range or sparse face detectors
  (they are for far faces, not for a webcam at arm's length); a smaller runtime made by Google
  (none exists in 1.3.0) or by us (not official)

## 9. Files

- Page code: new `scripts/proto/gesture-tryon/tracker-worker.js` and `check-small-face.html`;
  changed `app.js` (options `trackworker=1`, `facemodel=`, `catchup=1`; all off by default, so the
  normal page and r19's modes behave as before), `shop.js` (modes W, I, J; `rdir=warmup`)
- Server: `scripts/proto/serve.js` (saves `dir=warmup`; serves `/models/face_detector.tflite` and
  `/models/face_landmarker_noblend.task` from `work/r20/`)
- Test tools: changed `run-preload-test.js` (modes W, I, J; `approach=1`; `rdir=warmup`; `extra`
  recorded), `analyze_preload.py` (`--dir`; new windows and numbers), `run-preload-batch.ps1`
  (`-Dir`); new `judge_warmup.py`, `show_warmup.py`, `show_gaps.py`, `task_parts.py`,
  `make_small_face.py`, `run-small-face.js`, `run-small-face-batch.ps1`, `analyze_small_face.py`;
  lists `scripts/proto/lists/warmup-smoke.txt`, `warmup-smoke2.txt`, `warmup-judged.txt`,
  `warmup-combo.txt`, `small-face.txt`
- Results: `results/proto/warmup/WS*` (smoke), `WJ-*` (judged), `WK-*` (combination and catch-up),
  each with `run.json`, `shop-log.json`, `summary.json`; `results/proto/warmup/judged-*.json`;
  `results/proto/warmup/checks/SF-*.json` and `summary-small-face.json` (way 3)
- Logs: `logs/proto-preload-warmup-*.log` (batches), `logs/proto-pre-run-W*.log` (each run),
  `logs/proto-small-face-*.log`, `logs/proto-server.log`, `logs/fetch-log.csv` (the three pages read)
- Saved pages: `work/pages/data.jsdelivr.com/jsdelivr-tasks-vision-1.3.0-files.*`,
  `work/pages/ai.google.dev/google-face-detector-page.*`, `google-face-landmarker-page.*`
- `work/downloads/RECORD.md`: one note added (nothing downloaded, why)
- Deleted after use (23:45, rule 18): `work/r20/` (the two model copies; `make_small_face.py` makes
  them again; then `serve.js` serves them again); each run's Chrome profile (by the runners)
- Stopped (23:45:40): the prototype server I started at 22:56:48 (its window closes with it); no
  test Chrome left. The three batch windows ("r20 warm-up smoke runs", "r20 warm-up judged runs",
  "r20 way 3 checks then combination runs") are finished and left open for the owner to read or close

FINISHED 2026-12-11 23:45:50
