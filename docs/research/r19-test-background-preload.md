# r19: test of the owner's idea, "load the try-on in the background while the shop page is open"

Started 2026-12-11 17:28:49 by the clock (agent r19, test engineer). The brief first said
"deadline 17:15"; the clock read 17:27:51 when I began; the lead then corrected the deadline to
18:45 by the clock.

The owner's words (2026-12-11): "when a person open the website at that time we will download
about 7.6MB file and set the models up at that time in the background the process will going so
that user will never knows about that ... check what got break if we go with that approach".

Labels used: MEASURED (a number from a script), SEEN (I looked at it), JUDGEMENT (my reading).

## 1. Steps, as they happen

**1.1 (17:28)** Read: `CLAUDE.md`, `memory/nexa-4-mistakes-not-to-repeat.md` (all),
`memory/rnd-stage-no-device-tests.md`, `memory/no-tables-in-documents.md`, the prototype part of
`scripts/rig/README.md`, `docs/research/r18-prototype-v3.md` sections 5, 7 to 11, the prototype's
`index.html`, `app.js`, `serve.js`, `run-rig-test.js`, `scripts/rig/cdp.js`, and statements 8.54,
4.20 and 10.9 of the main report
- **What the prototype does today (SEEN in `app.js`):** the page starts everything at once when it
  opens: face model, warm-up on a grey picture, hand model and its warm-up, THEN the camera. So
  today "open the page" and "start the try-on" are the same moment; there is no shop page and no
  button
- **Known from r18 (MEASURED there):** 27.75 MB as served (no compression by the prototype's
  server), first glasses 4.6 to 6.0 s after the page began to load; with the hand model loaded
  after the first glasses: 3.05 s, but a 2.9 s frozen picture when the hand tracker started

**1.2 (17:29 to 17:34) What I built** (behind address options; the normal page `index.html` is
unchanged in what it does)
- `scripts/proto/gesture-tryon/app.js`: the start is split in two. `prepare()` = face model, its
  warm-up on a grey picture, hand model and its warm-up (no camera). `startCamera()` = camera,
  drawing set-up, then the picture loop. The normal page still runs both at once, in the old
  order. Only when a page sets `window.__tryonEmbed` does nothing start by itself. New page
  timestamps: models ready, camera asked, camera stream, camera playing, drawing ready, first
  picture, first face found (first glasses was already there)
- `scripts/proto/gesture-tryon/shop.html` and `shop.js`: the "shop page": a header, a moving offer
  strip driven by script on every frame, four product photos (stand-ins made by
  `scripts/proto/make_shop_images.py`, about 200 KB each), text, price, a "Try on" button and an
  "Add to wishlist" button. `mode=A`: nothing of the try-on loads before the click. `mode=B`: after
  the page's load event and an idle moment, the try-on files are fetched one by one at low
  priority (`fetch(..., {priority: 'low'})`, into the browser's cache), then the code is loaded
  and `prepare()` runs, waiting for an idle moment between its steps; the camera is asked for
  only on the click. `mode=C`: as B, but without the hand model (it loads after the first
  glasses, r18's `lazyhand=1`). On the click, all modes run the same code: `prepare()` (already
  done, still running, or not started) and then `startCamera()`
- Hooks in `shop.html`, set before anything else runs: every camera request and device list with
  its time; every WebGL context made (by three.js or MediaPipe) and any "context lost"; page errors;
  long tasks, long animation frames and slow input events (the browser's own Performance API);
  the page's visibility changes
- `scripts/proto/run-preload-test.js` (one run): visible Chrome with the rig video as camera, port
  9339, fresh profile (deleted after the run); clicks "Add to wishlist" every 250 ms from 0.3 s
  after the load event until 5 s before the "Try on" click; reads the test Chrome's memory (all
  its processes, `chrome-mem.ps1`) 4 s before the click; clicks "Try on" at the set time; keeps
  the window-state check of `measure.js` / `run-rig-test.js` (minimized = INVALID) and the page's
  own visibility record (hidden = INVALID); machine processor load every second
- `scripts/proto/analyze_preload.py`: the numbers of each run and the medians per mode
- `scripts/proto/serve.js`: may also save under `results/proto/preload/` (`dir=preload`); `.jpg` type

**1.3 (17:34 to 17:38) Two smoke runs, mode B, click 15 s after load (NOT judged; design checks)**
- `smk1-B` showed two faults of my test tool: (1) each click waited for Chrome's answer between
  press and release, so a page busy with a long task received the press only after the task, and
  the delay was hidden; (2) the memory script had a PowerShell syntax error. Both fixed: press and
  release are now sent without waiting, the pointer is moved over the button beforehand; the
  memory script reads all processes below the test Chrome. My first "click to next frame" measure
  used the frame's start time, which can lie before the click handler ran (negative values in
  `smk2-B`); replaced by the clock reading inside the next frame
- `smk2-B` (fixed tools), MEASURED: click to first glasses 481 ms (preload finished at 4.5 s);
  the background load made two long tasks on the shop page, 1,799 ms and about 1,700 ms (the two
  warm-ups on the grey picture); the offer strip stopped for up to 1,783 ms; wishlist clicks during
  the load waited up to 1,804 ms for the next frame; 27.68 MB of try-on files came before the
  click, none twice (the second request of each file came from the browser's cache: 0 bytes);
  0 camera requests before the click; test Chrome 14 processes, 1,123 MB working set, 730 MB
  private, 4 s before the click
- **So the limits below were written AFTER I had seen that B blocks the shop page for about
  1.8 s twice.** They are set from outside standards, not from these numbers

**1.4 (17:38 to 17:49) Design checks after the limits, before the judged runs (NOT judged)**
- `smk3-A2` FAILED: in mode A the click did nothing. Cause found: on the shop page
  `window.tryon` is the page element with the id "tryon", so my code thought the try-on was
  already loaded. Fixed (`window.tryonApi`). The runner also stayed 57 s after its last line
  (an unanswered DevTools request keeps a timer): it now exits when done
- `smk4-C2` (mode C, click 2 s after load), MEASURED: first glasses 885 ms after the click, then
  the hand model loaded on the page and the camera picture stopped for **5,956 ms** (no worked
  picture), worse than r18's 2.9 s
- **Mode A is much slower on the shop page than the normal page was in r18** (MEASURED):
  `smk5-A2` and `smk6-A2`, click 2 s after load: first glasses 12,349 and 12,727 ms after the
  click; each warm-up on the grey picture took 5.4 to 5.5 s (in B and C 1.8 to 1.9 s; in r18's
  normal page about 1.8 to 2.4 s each: its warm-ups plus hand model 3.7 to 4.9 s), and after the
  start each picture took 45 to 57 ms (B in `smk2-B`: 26 ms). I tried to find why, one change at a
  time, each in one run of mode A clicked at 2 s:
  - Chrome's own start: the shop page now opens 10 s after Chrome starts (`settleS=10`, in all
    later runs): still 12,727 ms (`smk6-A2`). Kept, because a shopper's browser is already running
  - try-on layer shown only after the models are ready (`overlay=late`, `smk7`): 12,955 ms
  - the files fetched first, as B does (`afetch=1`, `smk8`): 13,399 ms
  - the same idle waits between the set-up steps as B (`ayield=1`, `smk10`): 13,162 ms
  - no moving offer strip (`ticker=0`, `smk11`): 12,686 ms
  - started by the page itself without a mouse click (`autoclick=1500`, `smk12`): warm-ups 5.4 and
    5.6 s, same as with the click
  - mode B with its background load started 2.5 s after the load event instead of 0.1 s
    (`pdelay=2500`, `smk9`): warm-ups 1.86 and 1.83 s, first glasses 428 ms after the click
  - **Cause NOT found** (rule 25: stopped after six one-change checks). What is left as a
    difference: in A the try-on's code is loaded and set up from the click's chain of work, in B
    from an idle callback after a chain of low-priority fetches. JUDGEMENT: this means A here is
    slower than today's normal page, so A against B on this page OVERSTATES the gain of the
    owner's idea; the fair "today" reference for the time is also r18's normal page (4.6 to
    6.0 s from opening it to the first glasses, MEASURED in r18 section 7.2). **This judgement is
    WITHDRAWN in 5.1:** the slow A did not appear in the judged runs

## 2. Pass limits (written 17:38, before any judged run)

Video `head-still-front` (the rendered head, still, facing the camera), fake camera, visible
Chrome, this laptop, files from its own disk (no network time). Judged list:
`scripts/proto/lists/preload-judged.txt`, 18 runs: three rounds of A, B, C clicked 30 s after load
(with wishlist clicks and the memory reading) and A, B, C clicked 2 s after load. The modes take
turns inside each round so that a change in the machine's state hits all three alike.

- **L1 consent (must never break):** in every run, 0 camera requests and 0 device lists before the
  "Try on" click; 1 camera request after it
- **L2 speed, preload finished (click at 30 s):** B's median click-to-first-glasses at most 1,500 ms
  (the project's target, statement 8.54), every B run at most 2,000 ms, and B's median at least
  1,000 ms below A's
- **L3 speed, early click (2 s, preload not finished):** B's median not more than A's median +
  300 ms (the idea must not make an early click slower than today)
- **L4 mode C:** C's median at 30 s at most B's + 300 ms; and in the 8 s after the first glasses,
  no gap between two worked camera pictures longer than 500 ms in any C run (r18 saw 2.9 s)
- **L5 the shop page while the try-on loads in the background (30-s runs, window from the load
  event to 5 s before the click, B and C against A):** L5a longest main-thread task at most
  200 ms; L5b longest stop of the offer strip at most 200 ms; L5c every wishlist click shows on
  screen (from the moment the test sent it to the next frame) within 200 ms. 200 ms is the
  "good" limit of Google's Interaction to Next Paint (web.dev); using it here is JUDGEMENT
- **L6 downloads:** B and C start no try-on download before the shop page's load event; A
  downloads 0 bytes of try-on files before the click; no file comes twice over the network.
  Bytes before the click are reported (no limit)
- **L7 memory:** no pass limit (I have no source for a fair one); reported: the test Chrome's
  working set and private memory 4 s before the click, and the page's script memory
- **L8 breaks:** in every run 0 page errors, 0 WebGL contexts lost, 0 picture-loop errors, and the
  try-on running at the end
- **L9 the try-on itself not slowed:** in the 8 s after the first glasses, B's and C's median
  pictures a second at least 85% of A's (same click time), and median whole-picture time at most
  115% of A's
- **Validity:** a run whose page was ever hidden or whose window was ever minimized is INVALID and
  is repeated once; a run that fails for any other reason stays on record as failed

## 3. The judged runs (batch 17:49:58 to 18:04:31, visible window, log `logs/proto-preload-preload-judged-20261211-174958.log`)

**3.0** 18 of 18 runs VALID (window never minimized, page never hidden), none failed, none
repeated. Free memory before the batch 2,871 MB. Machine processor load (all cores): 3.0 to 18%
in the 3 s before each run, median 14.8 to 33.5% and highest 47.9 to 72.4% during the runs. The
busiest other programs before the runs: Task Manager (about 0.3 to 0.4 s of processor time in
3 s), Epic Games Launcher and its overlay, VS Code, PowerShell; Chrome processes 0.6 to 3.2 s
before three of the runs (the owner's Chrome or the previous test Chrome closing; not told apart). Numbers: `results/proto/preload/PJ-*/summary.json`, medians in
`results/proto/preload/summary-preload-judged.json`, side numbers printed by
`scripts/proto/show_preload.py`
- **Label:** MEASURED

**3.1 Click to first glasses, click 30 s after the page loaded (background load finished)**
- Mode A (today): 4,420, 4,203, 4,286 ms; median **4,286 ms**
- Mode B (the owner's idea): 423, 474, 458 ms; median **458 ms**
- Mode C (B without the hand model): 456, 441, 468 ms; median **456 ms**
- **Label:** MEASURED

**3.2 Click to first glasses, click 2 s after the page loaded (background load not finished)**
- Mode A: 4,449, 4,490, 4,589 ms; median **4,490 ms**
- Mode B: 2,994, 2,576, 2,502 ms; median **2,576 ms**. In all three the click landed inside the
  background warm-up: the page answered the click 93 to 179 ms late, then waited for the rest of
  the background load (hand model and its warm-up) before it asked for the camera
- Mode C: 548, 519, 539 ms; median **539 ms**. C's background load is shorter (2.04 to 2.10 s, face
  only) and had just finished when the click was handled (56 to 93 ms late)
- **Label:** MEASURED

**3.3 Where the time goes after the click (medians, ms after the click, the page's own clock)**
- A at 30 s: models ready 3,821 (this is today's whole set-up: code, face model, face warm-up, hand
  model, hand warm-up; each warm-up 1.70 to 1.87 s in the six A runs); camera playing 3,941; drawing ready 4,046; first
  picture worked 4,096; first face found 4,142; first glasses drawn 4,286
- B at 30 s: models ready 4.3 (already done); camera asked 5.0; camera playing 140.7; drawing
  ready 239 (the 3D drawing set-up after the camera); first picture 268; first face 310; first
  glasses 458
- C at 30 s: camera playing 143; drawing ready 245; first face 327; first glasses 456; hand
  tracker ready 2,501
- B at 2 s: click handled 109; models ready 2,108; camera playing 2,233; first face 2,413; first
  glasses 2,576
- C at 2 s: click handled 71; camera playing 188; first face 406; first glasses 539; hand tracker
  ready 2,935
- A at 2 s: models ready 4,056; camera playing 4,177; first face 4,336; first glasses 4,490
- **So with a finished background load, about 140 ms is the camera's start, about 100 ms the 3D
  drawing set-up, about 70 ms until the first face, about 150 ms until the glasses are drawn**
- **Label:** MEASURED

**3.4 What the background load costs the shop page (30-s runs; window from the load event to 5 s
before the click; 99 wishlist clicks sent and 99 answered in every run)**
- Mode A: 0 long tasks; the offer strip never stopped longer than 17.3 to 17.5 ms (60 frames in
  every second); every wishlist click on screen within 20.0 to 20.5 ms
- Mode B: background load took 4,313 to 5,094 ms, starting 15 to 17 ms after the load event. Two
  long tasks per run (the two warm-ups), longest 1,933 to 2,677 ms, blocking time 3,654 to 4,379
  ms; the offer strip stopped for up to 1,933 to 2,667 ms (0 frames in its worst second);
  wishlist clicks sent during the background load waited a median 769 to 1,034 ms and up to
  1,771 to 2,549 ms before they showed
- Mode C: background load 2,042 to 2,105 ms; one long task of 1,715 to 1,750 ms; strip stopped up
  to 1,700 to 1,733 ms; clicks during the load waited a median 644 to 671 ms, up to 1,529 to
  1,546 ms
- The long tasks have the length of the warm-ups measured inside the set-up (face 1.75 to 1.84 s,
  hand 1.93 to 2.68 s in the B runs at 30 s; C's one task, its face warm-up 1.72 to 1.75 s), so it is the warm-up on the grey picture that blocks the page: it runs
  as one block on the page's main thread. Waiting for an idle moment before each step does not
  help, because one step is itself 1.7 to 2.7 s long
- **Label:** MEASURED (numbers); the last point JUDGEMENT from the matching lengths

**3.5 Bytes before the click** (prototype server: no compression)
- A: 816,796 bytes (the shop page and its photos), 0 bytes of try-on files
- B: 28,566,924 bytes, of them 27,679,480 try-on files (all of it: three.js, MediaPipe, WASM, face
  and hand models)
- C: 20,747,519 bytes, of them 19,860,075 try-on files
- By the end of every run, in every mode, 28,566,924 bytes had come: A downloads the same files,
  only after the click. No file came twice over the network: the second request for each file
  came from the browser's cache (0 bytes)
- **The owner's "about 7.6 MB"** matches r18's figure for the WASM runtime plus face model after
  gzip (7.57 MB, r18 section 7.1); as served here it is 27.7 MB with the hand model, about 13.7 MB
  if the server compressed (r18 7.1; compression not measured in this test)
- **Label:** MEASURED (bytes); the gzip sizes are r18's

**3.6 Memory held after the background load, 4 s before the click (the test Chrome, all its 9
processes, read by `chrome-mem.ps1`)**
- A: working set 588.5, 603.9, 604.7 MB; private 293.5 to 303.7 MB; page script memory 1.4 MB
- B: working set 915.1, 915.8, 915.1 MB; private 611.8 to 619.1 MB; page script memory 17.9 to
  25.5 MB
- C: working set 749.8, 754.3, 758.2 MB; private 446.3 to 454.3 MB; page script memory 9.2 to 9.4 MB
- So B holds about 311 MB more than A (working set and private alike), C about 150 MB more, for as
  long as the shop page is open, whether the shopper clicks "Try on" or not. The graphics memory
  inside the GPU process is part of these totals, not measured apart
- **Label:** MEASURED

**3.7 Breaks**
- Camera before the click: 0 camera requests and 0 device lists before the click in 18 of 18 runs;
  exactly 1 camera request after it. The test Chrome runs with the fake-camera flags, which also
  answer the permission prompt by themselves, so a prompt cannot be seen in this test; what is
  shown is that the page never asked for the camera before the click
- WebGL: 0 contexts lost in 18 runs. Before the click, B holds 2 graphics (WebGL) contexts
  (MediaPipe's face and hand trackers), C 1, A 0; all modes have 3 after the start
- 0 page errors, 0 picture-loop errors, the try-on running and the camera track live at the end of
  every run
- Mode C: in the 8 s after the first glasses, the live picture stopped for **1,880 to 2,455 ms** in
  all 6 C runs (the hand model's set-up on the page), so C's pictures a second fell to 18.8 to
  21.6 (A: 26.5 to 28.8)
- **Label:** MEASURED

**3.8 The try-on itself, 8 s after the first glasses (medians of 3 runs)**
- At 30 s: A 28.1 pictures a second, 24.9 ms a picture; B 27.6 and 24.5 ms; C 20.1 and 26.4 ms
- At 2 s: A 26.9 and 31.8 ms; B 24.1 and 34.5 ms; C 18.9 and 29.0 ms
- Longest gap between two worked pictures: A 77.9 to 92.1 ms, B 76.1 to 133.5 ms, C 1,880 to
  2,455 ms
- **Label:** MEASURED

## 4. Pass limits against the judged runs

- **L1 consent: PASS** (0 of 18 runs asked for the camera before the click)
- **L2 speed with the load finished: PASS** (B median 458 ms, at most 1,500; every B run 423 to
  474 ms, at most 2,000; 3,828 ms below A's median of 4,286)
- **L3 early click: PASS** (B median 2,576 ms against A's 4,490 + 300). B is faster than A even
  when clicked early, but 5.6 times slower than when the load had finished
- **L4 mode C: FAIL.** The first part passes (C 456 ms against B 458 + 300), the second fails: the
  picture stopped 1,880 to 2,455 ms after the first glasses in every C run (limit 500 ms)
- **L5 the shop page during the background load: FAIL for B and for C on all three parts.** L5a
  longest task B 1,933 to 2,677 ms, C 1,715 to 1,750 ms (limit 200); L5b strip stopped up to B
  1,933 to 2,667 ms, C 1,700 to 1,733 ms (limit 200); L5c wishlist clicks waited up to B 1,771 to
  2,549 ms, C 1,529 to 1,546 ms (limit 200). A: 0 ms, 17.5 ms, 20.5 ms at most
- **L6 downloads: PASS** (B and C started their first try-on request 1.1 to 19.9 ms after the load
  event; A 0 try-on bytes before the click; no file twice)
- **L7 memory: no limit;** B +311 MB, C +150 MB against A (3.6)
- **L8 breaks: PASS** (0 errors, 0 contexts lost, 0 loop errors, running at the end, 18 of 18)
- **L9 try-on not slowed: B PASS, C FAIL.** B's pictures a second 98% of A's at 30 s and 90% at
  2 s, its picture time 98% and 108% of A's. C 72% and 70% of A's pictures a second (the freeze of
  3.7), picture time 106% and 91%
- **Label:** MEASURED against limits written at 17:38

## 5. Checks after the judged runs (18:05 to 18:07)

**5.1 The slow mode A of the design checks (1.4) is explained only in part.** In the judged batch
(started from a visible window) mode A took 4.2 to 4.6 s and its warm-ups 1.70 to 1.87 s each,
the same as r18's normal page. One more run of A clicked at 2 s, started again from my own
command shell (`chk1-A2-tool`, 18:05:22): 10,870 ms, face warm-up 5,536 ms, 55.9 ms a picture.
So the slow A appears when the test is started from my tool's shell and not when it is started
from the visible batch window (7 of 7 slow against 6 of 6 normal), while B runs started from my
shell (`smk2-B`, `smk9`) were not slow. The cause is NOT found. My JUDGEMENT of 1.4 ("A on this
page is slower than today's normal page, so A against B overstates the gain") is WRONG for the
judged runs and is withdrawn: in the judged runs A equals r18's normal page. All 18 judged runs
were started the same way, so they are comparable with each other
- **Label:** MEASURED (times); cause NOT PROVEN

**5.2 The normal page still works after my change to `app.js`** (`r19-default-check`, 18:06,
`run-rig-test.js`, video `head-still-front`, 10 s, started from my shell): status running, first
glasses drawn, 130 pictures worked, 0 loop errors, the start in the old order (face model 290 ms,
warm-ups and hand model 6,772 ms, camera 134 ms). The set-up time is slow like the other runs
started from my shell (5.1); the behaviour is unchanged
- **Label:** MEASURED

**5.3 What the page looks like (18:10, `scripts/proto/shop-shots.js`, mode B, NOT a measurement)**
- SEEN in `results/proto/preload/shots/shop-before-click.png` (6 s after the load): the shop page
  with header, offer strip, four product photos, name, price, text, "Try on" and "Add to wishlist";
  the test line "try-on ready in the background, mode B"; no camera picture anywhere
- SEEN in `results/proto/preload/shots/shop-after-click.png` (3 s after the click): the try-on
  layer with the rendered head and the block glasses on the eyes; the numbers line reads 29
  pictures a second, whole picture 20.1 ms

**5.4 Stopped (18:09:47 and 18:10:35):** the prototype server I had started at 17:34:41 and again
at 18:10 for the screenshots, each with its window; no test Chrome left. The finished batch window
("r19 shop page test batch") is left open for the owner to read or close

## 6. What breaks if we go with the owner's idea (JUDGEMENT on the MEASURED numbers above)

1. **The shop page freezes, and the shopper will notice.** In the first 4 to 5 seconds after the
   product page opens, the page stops twice for about 2 seconds each (B), or once for about 1.7 s
   (C): the moving strip stops, a click waits up to 2.5 s, scrolling of a page drawn by script
   stops. That is the time when a shopper looks at the photos. "User will never know" is not true
   on this laptop. The cause is the warm-up of each tracker, which runs as one block on the page's
   main thread; low priority cannot split it
2. **Every visitor pays for the try-on, also the ones who never click it:** 27.7 MB downloaded as
   served here (about 13.7 MB compressed, r18) and about 310 MB more memory in the browser for as
   long as the page is open. On a phone with mobile data or little memory this is the cost most
   likely to hurt (not tested: no device tests in this R&D stage)
3. **A click in the first seconds gains less:** 2.5 to 3.0 s instead of 0.45 s, and the click
   itself is answered up to 0.18 s late, because it lands inside the background warm-up
4. **Loading the hand model later (C) freezes the live try-on for about 2 s right after the
   glasses appear,** which is worse than a slower first look
5. **What does NOT break:** the camera is never asked for before the click; no graphics context is
   lost; no errors; the try-on runs as fast afterwards as today (B); the files are downloaded once
   and the click reuses them from the browser's cache

## 7. The answer to the owner, in plain words

Your idea works for the thing it is meant for. When the shopper clicks "Try on" after the
background loading has finished (here about 4 to 5 seconds after the page opened), the glasses
are on the face in about 0.45 seconds instead of about 4.3 seconds today, on this laptop. That is
faster than Fittingbox's 3.4 to 4.9 seconds after its "I agree" (statement 8.54; Fittingbox was
measured over the internet, ours from this laptop's disk, but after a finished background load
ours needs no download after the click). The camera is not touched before the click, so consent
stays right.

What breaks: the shopper DOES notice. While the models get ready in the background, the shop page
freezes twice for about 2 seconds each; a click on the page in that time waits up to 2.5 seconds.
Every visitor downloads the whole try-on (27.7 MB as our test server sends it, about 13.7 MB
compressed; your 7.6 MB is only the face part) and the browser holds about 310 MB more memory, even
if the shopper never clicks "Try on". A shopper who clicks in the first 2 seconds waits about 2.5
seconds, not 0.45.

So: the idea is right, but "in the background" is not free yet. Before it can be used, the
warm-up must stop blocking the page. Ways that are NOT tried here: run the trackers' set-up in a
separate thread (a web worker) so the page never waits; start the background load only when the
shopper shows interest (moves toward or scrolls to the "Try on" button); load only the face part
early (one freeze of 1.7 s instead of two, 20 MB instead of 28 MB, but then the hand freezes the
live picture for about 2 s later, as measured); make the files smaller.

## 8. What this test did not answer

- Only this laptop, files from its own disk (no network time), a rendered still head through a
  fake camera, in a visible Chrome window. No real network, no real phone or cheap PC (outside
  this R&D stage), no real person
- The permission prompt itself is not seen (the fake-camera flags answer it); only the page's
  camera requests were counted
- Compression (gzip or brotli) was not measured; the 13.7 MB figure is r18's
- Graphics memory was not measured apart from the browser's total
- The ways to stop the freeze (section 7) were not tried
- Why the runs started from my own shell were 2.5 times slower in mode A (5.1) is not found
- Fittingbox's own effect on a shop page while it pre-downloads was not measured here
- A real shop page has more script of its own; this test page has little, so a real page could
  freeze longer or shorter (not measured)

## 9. Files

- Page: `scripts/proto/gesture-tryon/app.js` (changed: `prepare()` and `startCamera()`, timestamps,
  `window.__tryonEmbed`), new `shop.html`, `shop.js`, `shop-img/product-1.jpg` to `product-4.jpg`
- Server: `scripts/proto/serve.js` (changed: `dir=preload` saves, `.jpg`)
- Test tools (new): `scripts/proto/run-preload-test.js`, `run-preload-batch.ps1`, `chrome-mem.ps1`,
  `analyze_preload.py`, `show_preload.py`, `make_shop_images.py`, `shop-shots.js`, list
  `scripts/proto/lists/preload-judged.txt`
- Results: `results/proto/preload/PJ-*` (judged), `smk1-B` to `smk12-A-autoclick` and
  `chk1-A2-tool` (design checks, kept as record; `smk3-A2` is the failed one),
  `results/proto/preload/summary-preload-judged.json`; `results/proto/preload/shots/` (two
  screenshots, 5.3); `results/proto/gesture-tryon/r19-default-check/`
- Logs: `logs/proto-preload-preload-judged-20261211-174958.log`, `logs/proto-pre-run-<run>.log`,
  `logs/proto-run-r19-default-check.log`
- Deleted after use: each run's Chrome profile (`work/chrome-rig/proto-pre-<run>/`, by the runner)
  and `work/chrome-rig/proto-r19-default-check/`

FINISHED 2026-12-11 18:10:50
