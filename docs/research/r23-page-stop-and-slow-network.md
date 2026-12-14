# r23: the 0.1 s shop-page stop (D7's deep look) and the start-up over a slow network

Status: FINISHED 2026-12-13 03:30:19 (started 2026-12-13 01:51:31 by the clock; plan written 01:58:08 by the clock)

Checked by checker v10 (docs/09 round 7). Its corrections for this file were applied by the lead at
03:54 with `scripts/report/apply_checker_v10.py`.

Agent r23 (test engineer). Two browser timing tests, one after the other, on this laptop, with the
existing prototype (`scripts/proto/gesture-tryon/`) and the shop-page drivers of r19 and r20.

Labels: MEASURED (a number from a script; the file is named), SEEN (I looked at it), SOURCE (a
page I opened; quoted), JUDGEMENT (my reading), NOT TRIED (reason only).

Conditions of EVERY result in this file: this laptop (Intel i7-1355U, built-in graphics), Chrome
159.0.8154.58, the rendered test head (computer-made, eyes closed) through Chrome's fake camera,
files from a local server on this laptop. Computer-made test head: not a real face and not a real
camera. In test 2 the network is SIMULATED by Chrome's throttling: not a real mobile network.

## 0. What I read first (01:51 to 01:58)

- `CLAUDE.md`, `memory/MEMORY.md`, `memory/synthetic-results-not-real-camera.md`,
  `memory/agents-clean-up-disk.md`, `memory/no-tables-in-documents.md`,
  `memory/mistakes-made-in-the-first-discussion.md` (all, rules 30 to 32 included),
  `memory/nexa-4-mistakes-not-to-repeat.md` (all)
- `docs/11-STEP1-VERSION1-DECISIONS.md` (all: D3, D7 with "what is already known" and ideas (a),
  (b), (c), D9 with its amendment, D11)
- `docs/research/r19-test-background-preload.md` and `docs/research/r20-test-warmup-without-freeze.md`
  (whole), `scripts/report/lead_stop_parts.py`
- Code: `scripts/proto/gesture-tryon/app.js`, `shop.js`, `shop.html`, `tracker-worker.js`,
  `scripts/proto/serve.js`, `run-preload-test.js`, `run-preload-batch.ps1`, `analyze_preload.py`,
  `judge_warmup.py`, `wait-for-file.ps1`, `chrome-mem.ps1`, `scripts/rig/cdp.js`, the network part
  of `scripts/rig/measure/measure.js`
- Known from r19 5.1 (MEASURED there): mode A ran 2.5 times slower when started from the agent's
  own shell than from a visible batch window. So every judged batch here runs from a visible
  window, as r19's and r20's did.

Machine at 01:56:44 (MEASURED, `Get-CimInstance`): committed memory 24,321 MB of a 31,264 MB
commit limit, free memory 4,142 MB, C: 1.34 GB free, E: 10.59 GB free. Processes with "try-ON" in
their command line at 01:56: the progress window `watch-progress.ps1` (not mine) and two bash
shells started 01:53:03 (a waiter on this file; not mine). CORRECTED 02:09 at the lead's word:
those waiter shells were monitor M23's, not the lead's (my first text, kept: "the lead's waiter on
this file; not mine"). No test Chrome, no node. The owner's own everyday Chrome (browser process
34632, open since 23:58) is open beside the tests and idle; it is the owner's program and is NOT
closed; its processor time is written in the machine line of every judged batch (lead, 02:09).

## 1. Plan (written 01:58, before any code and before any run)

### 1.1 How the test is built (copy before change)

- r19's and r20's files stay as they are. New files only under `scripts/proto/r23/`:
  - `page/`: a copy of `scripts/proto/gesture-tryon/` (served at `/r23/`), with new address
    options, each OFF by default, so with no option the copy does exactly what the original does:
    - `nohand=1`: the hand tracker is never loaded or run (version 1 has no hand tracker, D11)
    - `warmlate=1`: the face model is downloaded and set up at page open, but its first warm-up
      runs only after "Try on", right after the camera has been asked for (idea (a) of D7)
    - `pipe=1` (with the worker): up to two camera pictures in flight to the worker, so the
      worker works on the next picture while the page draws the last one (r20's "not tried"
      pipelined loop)
    - `frame=1`: r22's real 3D frame copy (`results/realframe/build_v8/frame.glb`, 240,900 bytes)
      is downloaded with the try-on, read with three.js's own glTF reader (r160, already on this
      PC, read only) and drawn instead of the code-made frame (scaled to mm and centred; where it
      sits on the face is NOT judged here). If that does not work in the driver check, the file
      is only downloaded and counted, and this file says so
  - `serve-r23.js`: a copy of `scripts/proto/serve.js` on port 8793; `/app/` still serves the
    ORIGINAL page (unchanged r20 code, for the reference case); `/r23/` serves the copy; every
    page save goes to `results/proto/r23/`; option `--compress` sends each file compressed the
    way a web host does (the browser's own Accept-Encoding decides: brotli if the browser offers
    it, else gzip; a file is sent compressed only if that saves at least 5%; compressed once at
    the server's start, as a build step would); it counts the bytes it sends per file
  - `run-r23-test.js`: a copy of `run-preload-test.js` with: the page path (`/app/` or `/r23/`),
    results in `results/proto/r23/`, Chrome's network throttling (test 2), and the click timed
    from the page's opening (test 2) instead of from its load event (test 1 keeps r20's timing)
  - `analyze_r23.py`, `judge_r23.py`: copies of r20's analysis with: every long task before the
    click, from the click to the first glasses, and after the first glasses (each listed, the
    largest named); bytes by the first glasses (page and worker); page open to first glasses
  - `run-r23-batch.ps1` (copy of `run-preload-batch.ps1`), `gate.ps1` (memory gate), lists
- One Chrome test instance at a time, port 9339, a fresh profile in `work/chrome-rig/` per run,
  deleted after the run (as r19 and r20). Every judged batch in a visible window without -NoExit,
  log in `logs/r23-*.log`. One waiter per batch, with a time limit

### 1.2 Test 1: the 0.1 s shop-page stop (D7's deep look)

Same conditions as r20: video `head-still-front`, the same test shopper (pointer rests on the first
photo, moves to "Try on" in 600 ms starting 900 ms before the click, rests 300 ms, clicks), files
from this laptop's disk, no compression, no throttling. Click 30 s after the page's load event
(with wishlist clicks every 250 ms from 0.3 s after load until 5 s before the click, and the test
Chrome's memory read 4 s before the click) and 2 s after the load event (a quick shopper). 3 runs
per case and click time; the cases take turns inside each round. All on the processor (CPU), D3.

Cases (version 1 = face tracker only, D11; the hand tracker NOT loaded unless marked):
- **REF, today's Bc with the hand tracker (reference only, to compare with r20):** the ORIGINAL
  page at `/app/`, mode B, `fdel=CPU;hdel=CPU`; exactly r20's Bc
- **(b) face-only Bc:** the copy, mode B, `fdel=CPU;nohand=1`: download, set-up and warm-up at
  page open, on the page's own thread
- **(a) face-only, warm-up after the click:** the copy, mode B, `fdel=CPU;nohand=1;warmlate=1`:
  download and set-up at page open; the warm-up after the click, while the camera starts
- **(c1) face-only in a worker, as Wck:** the copy, mode W, `fdel=CPU;nohand=1;catchup=1`
- **(c2) (c1) plus the pipelined loop:** the copy, mode W, `fdel=CPU;nohand=1;catchup=1;pipe=1`

Measures per run: every main-thread long task (over 50 ms) from page open to the click, from the
click to the first glasses, and in the 8 s after the first glasses, each listed, and the largest;
the offer strip's longest stall (same three windows); the wishlist clicks' delay (30-s runs: from
the moment the test sent the click to the next frame on screen); the "Try on" click's own handling
delay; click to first glasses; pictures a second and the whole-picture time (camera picture to
drawn glasses) in the 8 s after the first glasses, with the face tracker's own time; camera
requests and device lists before the click; page errors, lost graphics contexts, loop errors.

### 1.3 Test 2: the start-up over a slow network

- **Network (SOURCE, opened 01:53:14, saved `work/pages/raw.githubusercontent.com/devtools-networkmanager-ts.txt`,
  Chrome DevTools' own source `front_end/core/sdk/NetworkManager.ts`, main branch):**
  - "Slow 4G" (`fastG: 'Slow 4G'`, `Slow4GConditions`): "download: 1.6 * 1000 * 1000 / 8 * .9" =
    180,000 bytes a second; "upload: 750 * 1000 / 8 * .9" = 84,375 bytes a second; "latency:
    slow4GTargetLatency * 3.75" with "slow4GTargetLatency = 150" = 562.5 ms. The source notes
    "this used to be called "Fast 3G" but it was renamed in May 2024"
  - "Fast 4G" (`Fast4GConditions`): "download: 9 * 1000 * 1000 / 8 * .9" = 1,012,500 bytes a
    second; "upload: 1.5 * 1000 * 1000 / 8 * .9" = 168,750 bytes a second; "latency:
    fast4GTargetLatency * 2.75" with "fast4GTargetLatency = 60" = 165 ms
  - These equal the rig's numbers in `scripts/rig/measure/measure.js` (r6), which its own comment
    calls "as I know them"; now they come from the source above
  - Applied with the DevTools protocol's `Network.emulateNetworkConditions` on the page, before
    the page is opened. Each run checks it: the largest file's download time must be within
    ±20% of (its bytes on the wire / the throughput) (the same check as r6's control V12)
  - r6 saw "Network.emulateNetworkConditions: Not supported" on a worker target. If the best way
    of test 1 uses a worker, I check from the worker's own timing whether its downloads were
    slowed; if they were not, that case's network numbers are marked as not valid
- **Compression:** `serve-r23.js --compress` (1.1). Bytes reported on the wire (compressed) AND
  unpacked, per file and in total
- **The frame file:** `frame=1` (1.1), counted in the bytes
- **Cases:** (1) the best way from test 1, chosen by the rule in 1.4, with `frame=1`; (2) **A1:
  today's way of starting (mode A, nothing before the click) with the same version-1 files and
  options** (face only, processor, the real frame), so that the two get the same inputs. Today's
  r20 A (graphics chip, hand tracker) would download the hand model too (5.5 MB more), so it is
  not the same input and is not run
- **Click** 5 s, 15 s and 30 s after the page was opened (navigation start), on Slow 4G and Fast
  4G: 12 configurations; 3 runs each in 3 rounds (the configurations take turns). If time is
  short, fewer rounds, said plainly
- **Measures per run:** bytes before the click and by the first glasses (try-on files and frame;
  the shop page's own HTML and photos given apart), on the wire and unpacked, from the page's and
  the worker's Resource Timing and from the server's count; whether the preparation finished
  before the click; click to first glasses; page open to first glasses; the page's load event
  time; every long task; camera requests before the click; the throttling check

### 1.4 Which way of test 1 goes to test 2 (rule written before any result)

1. It must pass L1, L2, L3 and L6 (1.5) in every run of both click times
2. Among those, one that also passes the stricter goal G1 (1.5) in every run is preferred
3. Then one that passes L4 (pictures a second and per-picture time)
4. Then the lowest median click-to-first-glasses at the 2-s click
If no way passes step 1, the way with the fewest failed runs goes on, and this file says so.

## 1.5 PASS LIMITS (written 01:58, before any code and before any run; never changed after a result without keeping this text)

Every run must pass, not the median (D9, "How the tests are run"). A run whose page was ever hidden
or whose window was ever minimized is INVALID and is repeated once; a run that fails for another
reason stays on record as FAILED.

Test 1:
- **L1 consent (D9 target 7):** 0 camera requests and 0 device lists before the "Try on" click;
  exactly 1 camera request after it
- **L2 no stop over 200 ms (D9 target 7, D7):** in the whole run (page open to 8 s after the first
  glasses): every main-thread long task at most 200 ms; the offer strip never stalls more than
  200 ms; every wishlist click on screen within 200 ms of being sent (30-s runs); the "Try on"
  click handled within 200 ms of being sent; and, after the start, no gap between two worked
  camera pictures longer than 200 ms (JUDGEMENT: a stopped live picture is a stop the shopper sees
  too; r20 used 500 ms for that gap)
- **L3 speed (D9 target 1):** first glasses within 1,500 ms of the click, in every run, at both
  click times
- **L4 the live try-on (D9 target 2, reported and judged):** in the 8 s after the first glasses at
  least 238 pictures worked (30 a second, the fake camera's rate, less one picture at each end of
  the counting window) and the median whole-picture time at most 33.3 ms (one camera picture at
  30 a second)
- **L6 breaks:** 0 page errors, 0 graphics contexts lost, 0 picture-loop errors, the try-on
  running at the end
- **G1 stricter goal for test 1:** from page open to the click, NO main-thread long task at all
  (the browser reports tasks of 50 ms or more) and the offer strip never stalls more than 50 ms.
  Why: SOURCE, the W3C Long Animation Frames specification (opened 01:57:04, saved
  `work/pages/w3c.github.io/w3c-long-animation-frames-spec.txt`): "This API surfaces tasks that
  take 50ms or more. A website without these tasks should respond to user input in under 100ms".
  And today's page without any preparation (r20's A) had 0 long tasks and strip stops of 17.8 to
  18.5 ms, so G1 means "the shopper's page is as smooth as today's", not only "under the limit".
  The 0.076 to 0.097 s stops of r20's Bc are under 200 ms but fail G1

Test 2 (D9 target 1 with its amendment; D9 target 7):
- **N1 size:** under 5,000,000 bytes on the wire (5 MB, counted as 1,000,000 bytes to the MB) of
  try-on files including the frame file by the first glasses, in every run. The shop page's own
  HTML and photos are reported apart and not counted (they are the shop's, not the try-on's)
- **N2 speed after the click:** first glasses within 1,500 ms of the click, every run, both networks
- **N3 usable on Slow 4G within about 15 s:** on Slow 4G the first glasses come no later than
  15.0 s after the page was opened, or 1.5 s after the click when the click comes later than
  13.5 s (so: at most 15.0 s for the 5-s click, 16.5 s for the 15-s click, 31.5 s for the 30-s
  click). "About" gets no extra margin
- **N4 page and consent:** as L1 and L2's long-task part (no long task over 200 ms; 0 camera
  requests before the click)
- Reported without a limit: whether the preparation finished before the click; page open to the
  load event; page open to first glasses; Fast 4G against Slow 4G

## 2. Steps, as they happen

**2.1 (01:58 to 02:04) Code written** (all new files under `scripts/proto/r23/`; nothing of r19 or
r20 changed)
- `page/` = copies of `app.js`, `shop.js`, `shop.html`, `tracker-worker.js`, `gesture.js`,
  `glasses.js`, `pinch.js`, `hand-worker.js`, `shop-img/`. Changed lines against the originals
  (MEASURED, `diff`): `app.js` 96 lines, `shop.js` 12, `tracker-worker.js` 9, the others 0. Every
  line removed from `app.js` is replaced by the same line with an option check (`nohand`,
  `warmlate`, `pipe`, `frame`) or by an equal form (`getUserMedia` first kept as a promise, then
  awaited)
- `serve-r23.js`, `run-r23-test.js`, `analyze_r23.py`, `run-r23-batch.ps1`, lists
  `lists/t1-smoke.txt` (5 driver-check runs, NOT judged) and `lists/t1-judged.txt` (30 runs)
- Syntax checks passed at 02:03 (node `--check` on the five JavaScript files, Python
  `py_compile`, the PowerShell parser on the batch file)
- **The network check, made exact before any run (02:04):** the plan's "within ±20%" is applied as
  a lower bound only: a test-2 run is INVALID if its largest try-on file arrived in less than 80%
  of (latency + its bytes on the wire / the preset's throughput), which would mean the throttling
  did not hold. A longer time is only noted (other files downloading at the same time share the
  bandwidth, so the largest file then takes longer than the formula)

**2.2 (02:04:26)** The r23 server started in its own window (node, process 12216), without
compression (test 1 = r20's conditions). Ports 8793 and 9339 were free (02:04:15).

**2.3 (02:04:33 to 02:07:49) Test 1 driver check: 5 SMOKE runs, NOT judged** (list
`scripts/proto/r23/lists/t1-smoke.txt`, visible window, log `logs/r23-batch-t1-smoke-20261213-020433.log`;
numbers printed by `scripts/proto/r23/show_r23.py`; one run each, so no number here is a result)
- Every option did what it should (MEASURED, `results/proto/r23/S1-*/summary.json` and
  `shop-log.json`): with `nohand=1` the try-on files before the click were 19,940,569 bytes (the
  face part only; no hand model); `warmlate=1` moved the warm-up after the click (warm-up from
  1 ms to 111 ms after the camera was asked for); the worker with `pipe=1` ran 8 s with 0 loop
  errors; 0 camera requests before the click in all 5
- SEEN `results/proto/r23/S1-c2-8/shot.png`: the rendered head with the code-made black frame on
  the eyes, through the pipelined worker. The page's own status line there says "hand tracker
  loading..." and "hand GPU": that is only the label (no hand model is ever loaded with
  `nohand=1`; the bytes above show it)
- What the smoke runs showed that the plan had not foreseen (MEASURED, one run each; to be checked
  in the judged runs):
  - AFTER the click there are long tasks on the page in every way, also in the reference: one of
    107 to 131 ms between "camera stream" and "camera playing", and one of 145 to 262 ms at the
    first live picture (in the worker ways it ends exactly when the first glasses are drawn, so it
    is the first drawing; JUDGEMENT: the 3D drawing's first frame, when the graphics programs are
    built). The reference with the hand tracker had 262 ms there, and (a) 221 ms
  - (a) still had one long task BEFORE the click, 111 ms at 5.4 s page time, long after its
    preparation had ended (0.56 s); no preparation step was running then. Cause not known from one
    run
  - The reference (r20's Bc, hand tracker on the processor), click at 2 s: after the glasses, a
    long task of 50 to 92 ms on almost every picture (179 pictures in 8 s)
- **The limits stay as written at 01:58.** L2 counts the whole run, after the click too, so the
  after-click stops above count against L2. To show which part fails, the judged numbers give L2
  split into before the click and after the click (reported only; the limit is unchanged)

- What the long task at the first live picture is made of (MEASURED on the 5 smoke runs,
  `scripts/proto/r23/show_first.py`, the first worked picture's own times): the face tracker took
  40.6 to 57.7 ms of it, the rest of the picture's work (copying the picture, the drawing) 130.2
  to 174.1 ms; from the second picture on the rest is 0.8 to 1.3 ms. So it is the FIRST 3D
  drawing, not the tracker (JUDGEMENT: three.js builds its graphics programs on the first draw). In
  the pipelined worker (c2) the second picture also waited behind it (186.8 ms whole)

**2.4 (02:09:04) Machine line before the test 1 judged batch** (MEASURED,
`results/proto/r23/gate-t1-judged.json`, `scripts/proto/r23/gate.ps1`): committed memory 24,366 MB
of 31,264 MB; free memory 4,162 MB; C: 1,363 MB free; E: 10,837 MB free; gate OPEN (24,366 +
1,229 + 1,024 = 26,619 MB, at most 31,264; C: over 512 MB). The owner's Chrome (34632, 9
processes) used 0 s of processor time in 3 s. Project processes: the progress window, my server
(12216), monitor M23's two bash waiters, the gate script itself. No other test Chrome.

**2.5 (02:09:11) Test 1 judged batch started** in a visible window ("r23 batch t1-judged", closes
by itself when done): list `scripts/proto/r23/lists/t1-judged.txt`, 30 runs (5 cases x 2 click
times x 3 rounds), log `logs/r23-batch-t1-judged-20261213-020911.log`; one waiter on its "done"
file (time limit 45 minutes). Expected length about 25 minutes.

**2.6 (02:09:11 to 02:32:12) Test 1 judged batch finished: 30 of 30 runs VALID** (window never
minimized, page never hidden), none failed, none skipped by the memory gate, none repeated.
Judged at 02:32 by `scripts/proto/r23/judge_r23.py --test 1` (`results/proto/r23/judged-t1-t1-judged.json`;
each run's numbers in `results/proto/r23/T1-*/summary.json`). Section 3.

**2.7 (02:32:41)** The test 1 server (12216) stopped; the server started again WITH compression
(`serve-r23.js --compress`, node process 47208) for test 2.

## 3. Test 1 results: the 0.1 s shop-page stop (30 runs, 02:09 to 02:32)

All MEASURED (`results/proto/r23/judged-t1-t1-judged.json`), three runs per case and click time,
in run order. This laptop, Chrome, the computer-made test head through the fake camera, files from
this laptop's disk, no network time; processor path (CPU) for the face tracker. "Before the click"
= from page open to the click. Machine load (all cores) in the 3 s before the runs 3.8 to 17.2%,
during the runs median 12.5 to 18.9%, highest 32.8 to 77.0%.

**3.1 REF: r20's Bc, the original page with the hand tracker (reference only)**
- Click 30 s: glasses 462, 439, 467 ms. Before the click two long tasks per run: 81+81, 78+72,
  78+69 ms (r20's Bc: face 76 to 97, hand 75 to 97 ms: reproduced). Strip stalls up to 66.5 to
  66.8 ms; wishlist clicks on screen within 19.4 to 21.7 ms
- Click 2 s: glasses 494, 453, 488 ms. Before the click 83+75, 81+74, 85+71 ms
- After the click: 93 to 113 ms (camera start) and 186 to 225 ms (first drawing); after the
  glasses, 4 to 20 long tasks of 50 to 65 ms in every run (face + hand on the page: whole picture
  p90 40 to 48.5 ms)
- 223 to 240 pictures in 8 s
- L1 PASS, L3 PASS, L6 PASS; **L2 FAIL** (the first drawing after the click took 219, 219, 225 ms
  in the 2-s runs; before the click it passes); **L4 FAIL** (235, 237, 223, 230 pictures in four
  runs); **G1 FAIL**

**3.2 (b) face-only Bc (prepared at page open, on the page)**
- Click 30 s: glasses 411, 471, 398 ms; click 2 s: 440, 468, 448 ms
- Before the click exactly ONE long task per run: 79, 81, 86, 80, 78, 74 ms (the face warm-up;
  the hand stop is gone). Strip stalls up to 50.0 to 83.5 ms; wishlist clicks within 20.2 to
  33.1 ms
- After the click: 97 to 118 ms and 160 to 189 ms; after the glasses 0 long tasks
- 240 to 241 pictures in 8 s; whole picture median 15.2 to 15.6 ms (p90 17.1 to 19.7)
- L1, L2, L3, L4, L6 PASS; **G1 FAIL** (the one warm-up stop of 74 to 86 ms)

**3.3 (a) face-only, set up at page open, warm-up after the click**
- Click 30 s: glasses 571, 447, 458 ms; click 2 s: 474, 513, 533 ms
- Before the click: 0 long tasks in 5 of 6 runs; one of 50 ms in the run clicked 2 s after load
  (T1-a-2-1). Strip stalls up to 16.9 to 33.4 ms
- After the click: three long tasks: 89 to 130 ms (the warm-up, now in the click's work), 95 to
  127 ms (camera start), 164 to 232 ms (first drawing). CORRECTED 02:44 (lead, 02:42; checked in
  `judged-t1-t1-judged.json`: the second task of each run was 127, 95, 98, 104, 114, 101 ms); my
  first text said "90 to 116 ms (camera start)", WRONG
- 240 to 242 pictures in 8 s; whole picture median 15.1 to 20.0 ms
- L1, L3, L4, L6 PASS; **L2 FAIL** (232 ms in T1-a-30-1 and 203 ms in T1-a-2-2, both after the
  click, at the first drawing); **G1 FAIL** (the 50 ms task in T1-a-2-1). The smoke run's 111 ms
  stop at 5.4 s (2.3) did not come back in the 3 judged 30-s runs
- JUDGEMENT: moving the warm-up after the click does not remove work, it moves about 0.1 s into
  the click's wait, and it makes the first glasses slower: median 458 ms (click 30 s) and 513 ms
  (click 2 s) against b's 411 and 448 ms. CORRECTED 02:44 by my own re-check; my first text said
  "median 474 to 513 ms against b's 440 to 448 ms", WRONG (those were not the medians)

**3.4 (c1) face-only in a worker, as Wck**
- Click 30 s: glasses 423, 407, 444 ms; click 2 s: 413, 448, 450 ms
- Before the click: **0 long tasks in all 6 runs**; strip stalls up to 17.0 to 17.6 ms (r20's A,
  today's page with no try-on: 17.8 to 18.5 ms); wishlist clicks within 20.8 to 21.4 ms
- The worker's own set-up (MEASURED inside the worker): face model 112 to 136 ms, warm-up 81 to
  103 ms; the page did not stop for them
- After the click: 97 to 115 ms (camera start) and 127 to 147 ms (first drawing); after the
  glasses 0 long tasks
- WRONG (my text of about 02:33, kept): "240 to 242 pictures in 8 s; whole picture median 16.8 to
  17.7 ms in 4 runs and 30.6 to 30.8 ms in 2 runs (there the face tracker itself took 29.5 ms in
  the worker instead of 15.4 to 16.1; ...)". The split was 3 and 3, not 4 and 2 (found by monitor
  M23, sent by the lead at 02:42; I re-read all six c1 and all six c2 `summary.json` files at
  02:44:17)
- CORRECTED (02:44, MEASURED, `results/proto/r23/T1-c1-*/summary.json`): 240 to 242 pictures in 8 s
  in every run. **The worker path was slow in 3 of 6 c1 runs** (T1-c1-30-2, T1-c1-30-3,
  T1-c1-2-2): whole picture median 30.6, 30.8, 30.6 ms, the face tracker itself 29.5 to 29.6 ms in
  the worker, and the 90th-percentile picture 31.7, 32.1 and **33.3 ms, right at the 33.3 ms
  limit** of one camera picture. In the other 3 runs: median 16.8 to 17.7 ms, face 15.4 to 16.1
  ms, 90th percentile 19.4 to 20.9 ms. (c2: slow in 1 of 6 runs, T1-c2-2-2: median 31.2 ms, face
  29.8 ms, 90th percentile 35.8 ms, OVER 33.3 ms; L4 judges the median, so it still passes.) So
  on the worker path the median picture time about doubled (16.8 to 17.7 ms to 30.6 to 31.2 ms) in 4
  of 12 runs; on the page (b) the
  face tracker stayed 14.6 to 15.0 ms in all 6 runs. JUDGEMENT, not proven: this laptop's
  processor has 2 fast and 8 slow cores, and a worker thread can be put on a slow one
- Why c1 still passes L4: L4 (written 01:58) asks for at least 238 pictures in 8 s and a MEDIAN
  whole picture of at most 33.3 ms; every c1 run met both (median at most 30.8 ms). But the margin
  in those 3 runs was 2.5 to 2.7 ms, and one c2 run went over the limit at its 90th percentile; on
  a slower computer this path is the first to miss 30 pictures a second (not tested)
- **L1, L2, L3, L4, L6 PASS and G1 PASS in all 6 runs**

**3.5 (c2) c1 plus the pipelined loop**
- Click 30 s: glasses 429, 411, 418 ms; click 2 s: 465, 453, 462 ms
- Before the click: 0 long tasks in all 6 runs; strip stalls up to 17.0 to 19.2 ms; wishlist
  clicks within 20.5 to 21.3 ms
- After the click: 99 to 112 ms and 128 to 147 ms; after the glasses 0 long tasks
- 240 to 242 pictures in 8 s; whole picture median 15.7 to 17.5 ms in 5 runs, 31.2 ms in 1
  (face 29.8 ms in the worker, as in c1)
- **L1, L2, L3, L4, L6 PASS and G1 PASS in all 6 runs**
- JUDGEMENT: with the face tracker alone (about 15 ms a picture) the loop is never the limit (the
  fake camera gives 30 pictures a second), so pipelining gains nothing measurable here; it may
  matter on a slower computer (not tested)

**3.6 Which way goes to test 2 (the rule of 1.4, applied at 02:33)**
- Step 1 (L1, L2, L3, L6 in every run): b, c1, c2 pass; a and REF fail L2
- Step 2 (G1 in every run): c1 and c2 pass; b fails
- Step 3 (L4): c1 and c2 pass
- Step 4 (lowest median click-to-glasses at the 2-s click): c1 447.5 ms, c2 461.6 ms. **c1 goes
  to test 2**: face tracker only, set up and warmed up at page open in a worker thread, on the
  processor (`mode=W`, `fdel=CPU;nohand=1;catchup=1`)

**3.7 Test 1 in plain words (JUDGEMENT on the numbers above)**
- The 0.1 s stop before the click is the face tracker's warm-up when it runs on the page's own
  thread (b: one stop of 74 to 86 ms per run; with the hand tracker two, as r20 found)
- Running the face tracker's set-up and warm-up in a worker thread on the processor (c1, c2)
  removes every stop before the click: 0 long tasks in 12 of 12 runs, the moving strip as smooth
  as r20's page with no try-on (stalls of 17.0 to 19.2 ms here, about one screen frame; r20's A: 17.8
  to 18.5 ms, not re-run in r23), and the glasses
  still 0.41 to 0.46 s after the click (c1 0.41 to 0.45 s, c2 0.41 to 0.46 s). CORRECTED 02:44
  (lead, 02:42): my first text said "(17 ms, one screen frame), and the glasses still 0.41 to
  0.45 s", WRONG for c2 (465 ms in T1-c2-2-1, strip 19.2 ms in T1-c2-30-3)
- The price of the worker path (from 3.4, corrected): in 4 of 12 worker runs the face tracker
  took about 29.5 ms per picture instead of about 15 ms, and the median picture time came within 2.1 to 2.7 ms of the 33.3 ms budget (90th percentile 33.3
  ms in T1-c1-2-2 and 35.8 ms, over it, in T1-c2-2-2)
- Doing the warm-up after the click (a) does NOT work well: it moves the stop into the click's
  wait and twice made the after-click stop longer than 200 ms
- NEW, not asked in the brief but measured: in EVERY way there are at least two stops AFTER the click (three in (a): its warm-up of 89 to 130
  ms comes first),
  while the try-on layer opens: about 0.1 s when the camera starts playing and 0.13 to 0.23 s at
  the first 3D drawing (section 2.3: the drawing, not the tracker). In c1 they stay at most 147 ms.
  The shopper is then looking at the try-on layer waiting for the glasses, not at the shop page.
  Building the 3D drawing (and its graphics programs) before the click was NOT TRIED (it would
  need its own test for a new stop before the click)

## 4. Test 2 steps

**4.1 (02:32:41 to 02:33:30) Compression, MEASURED (`logs/r23-server.log`):** the server made its
compressed copies once at start in 49.2 s: 32 files (every .js, .mjs, .wasm, .task, .glb, .html,
.json it serves), 28,327,956 bytes unpacked, 11,885,822 as brotli (quality 11), 13,911,204 as gzip
(level 9). These totals include files a run does not load (the hand model, the reference page's
copies); the bytes per run are in 5.

**4.2 (02:33:37 to 02:34:54) Test 2 driver check, 2 SMOKE runs, NOT judged** (`S2-c1-fast4g-5`,
`S2-A1-fast4g-5`: c1 and A1 on Fast 4G, click 5 s after page open; `results/proto/r23/S2-*/`)
- MEASURED: Chrome on `http://127.0.0.1` offered "gzip, deflate, br, zstd", so every try-on file
  except the photos went as **brotli** (the server's count)
- **The throttling did NOT hold for the worker's own downloads** (MEASURED, the worker's Resource
  Timing): the face model (3,147,397 bytes as brotli) came in 50 to 52 ms; Fast 4G allows about
  3.27 s. The page's own downloads were slowed correctly (the WASM file, 2,973,827 bytes, 3.42 s
  against 3.10 s by the formula). This is what r6 saw ("Network.emulateNetworkConditions: Not
  supported" on a worker). My check (2.1) caught it and marked both runs INVALID. Both stay on
  record
- SEEN `results/proto/r23/S2-c1-fast4g-5/shot.png`: r22's real frame copy is loaded with
  three.js's glTF reader and drawn on the eyes (thin dark round metal rims, the lenses look milky
  white); so `frame=1` LOADS the frame (it is not only downloaded). Its placement is not judged
- MEASURED, new: with the real frame the first drawing after the click was one long task of 531
  ms (c1) and 366 ms (A1), against 127 to 147 ms with the code-made frame in test 1 (JUDGEMENT:
  the frame's see-through lens material makes three.js build more graphics programs and an extra
  drawing pass)

**4.3 (written between 02:34:54 and 02:36:17 by the clock) The fix for the worker's downloads, before any judged run of test 2**
- New option `pagefetch=1` in the copy of `shop.js`: if the shopper clicks while the background
  download is still going, the PAGE still downloads the remaining files itself (normal priority,
  no idle waits) and the click waits for them; the worker then reads them from the browser's
  cache. For A1 the existing option `afetch=1` (r19's) does the same: the page downloads every
  try-on file first (its list now also leaves out the hand model and adds the frame files)
- Both cases get the SAME options (`afetch=1;pagefetch=1` and the rest); each option acts only in
  its own mode. So in test 2 every try-on byte comes through the page and is slowed by Chrome
- What this changes against a real visit (JUDGEMENT): in a real browser the worker would download
  its files itself, in the same order (loader, WASM, model); the bytes are the same; the time may
  differ a little. Throttling the worker directly was NOT TRIED (Chrome refuses network emulation
  on worker targets, r6 and 4.2)
- Second driver check (S2b-*, NOT judged): c1 and A1 on Fast 4G and c1 on Slow 4G, click at 5 s

**4.4 (02:36:17 to 02:39:36) The second driver check FAILED, because of my server** (kept on
record, `results/proto/r23/S2b-*`): the compressing server kept every file in memory from its
start (02:33:30), so the `shop.js` changes of 4.3 were never sent: in c1 the worker still
downloaded the face model itself (71.7 ms, INVALID by the check), and A1 downloaded the hand model
(5,371,250 bytes) that version 1 does not use. Fixed at 02:40: the server makes a file's copy again
when the file changed on disk (`serve-r23.js`, `pack()`); server restarted at 02:40:02 (node
process 16204; process 47208 stopped). Test 1 is not touched by this: its server sent every file
fresh from the disk (no compression). Third driver check: S2c-*, the same three runs

**4.5 (02:40:57 to 02:43:49) Third driver check, 3 SMOKE runs, NOT judged: the tools work**
(`results/proto/r23/S2c-*/summary.json`, one run each)
- All 3 VALID. Every try-on file came through the page (none from the worker), and the throttling
  check held: the largest file (the face model, 3,147,397 bytes as brotli) took 1.07 to 1.09 times
  the formula on Fast 4G and 1.02 times on Slow 4G
- The same bytes in all 3 (page Resource Timing and the server's own count agree): try-on files
  6,462,037 bytes of body on the wire (6,465,937 with headers), 20,324,624 bytes unpacked; the
  shop page's own HTML and photos 805,240 bytes
- Seen in the numbers, not foreseen: on Slow 4G the shop page's load event came at 5.67 s (its
  four photos), so a click at 5 s comes BEFORE the preparation has even started (it starts at the
  load event); then c1 behaves like A1 for that click
- One run each (NOT results): c1 Fast 4G click 5 s: glasses 6.39 s after the click (11.39 s after
  page open); A1 Fast 4G click 5 s: 9.93 s (14.93 s); c1 Slow 4G click 5 s: 44.18 s (49.18 s).
  First drawing after the click with the real frame: 365 to 442 ms

**4.6 (02:45:06) Machine line before the test 2 judged batch** (MEASURED,
`results/proto/r23/gate-t2-judged.json`): committed memory 24,329 MB of 31,264 MB; free memory
4,041 MB; C: 1,384 MB free; E: 10,830 MB free; gate OPEN. The owner's Chrome (34632, 9 processes)
used 0 s of processor time in 3 s. Project processes: the progress window, my server (16204),
monitor M23's waiters, the gate script.

**4.7 (02:45:11) Test 2 judged batch started** in a visible window: list
`scripts/proto/r23/lists/t2-judged.txt` (36 runs: c1 and A1 x Slow 4G and Fast 4G x click 5, 15,
30 s after page open x 3 rounds), log `logs/r23-batch-t2-judged-20261213-024511.log`; one waiter
(30-minute limit, re-armed once at 03:15). Expected length about 41 minutes.

**4.8 (02:45:11 to 03:27:22) Test 2 judged batch finished: 36 of 36 runs VALID** (window never
minimized, page never hidden, the throttling check held in every run: the largest file took 1.016
to 1.171 times the formula), none failed, none skipped, none repeated. Judged at 03:27 by
`judge_r23.py --test 2` (`results/proto/r23/judged-t2-t2-judged.json`). Per-file sizes:
`scripts/proto/r23/sizes.js` -> `results/proto/r23/sizes-t2.json` (03:28).

## 5. Test 2 results: the start-up over a simulated slow network (36 runs, 02:45 to 03:27)

All MEASURED. This laptop, Chrome, the computer-made test head through the fake camera, files from a
local server sent compressed (brotli), Chrome's SIMULATED Slow 4G and Fast 4G (not a real mobile
network), every try-on file downloaded by the page (4.3), version 1 settings (face tracker only, on
the processor) and r22's real frame copy loaded and drawn. Three runs per configuration. "Page open"
= the page's navigation start.

**5.1 The measured download size (the same in all 36 runs; page Resource Timing and the server's own
count agree)**
- Try-on files by the first glasses: **6,462,037 bytes of body on the wire** (6,465,937 with the
  response headers), sent as brotli; **20,324,624 bytes unpacked**. If a host sent gzip only (level
  9): 8,054,071 bytes (computed by `sizes.js` on the same files, not sent in a run)
- Per file (on the wire as brotli / unpacked): MediaPipe's WASM runtime 2,973,827 / 14,936,533; the
  face model 3,147,397 / 3,758,596; three.js 135,314 / 670,681; MediaPipe's loader 67,353 /
  336,957; MediaPipe's bundle 38,156 / 155,808; **the frame file 50,055 / 240,900**; three.js's glTF
  reader and its helper 19,520 + 6,001 / 108,522 + 31,906; our own code (5 files) 24,414 / 84,721
- The runtime and the face model are 94.7% of the bytes on the wire. The face model hardly packs
  (3.76 MB to 3.15 MB)
- The shop page's own HTML, its script shop.js (4,150 bytes; it holds the background-download code)
  and four photos: 805,240 bytes on the wire (not counted in the try-on's bytes)

**5.2 Slow 4G (180,000 bytes a second, 562.5 ms per request)**
- The shop page's load event came 5.64 to 5.71 s after page open (its photos); c1's preparation
  starts there
- **c1 (prepared at page open): the preparation finished 48.4 to 49.5 s after page open, so it was
  NOT finished before ANY click** (5, 15 or 30 s). Bytes before the click: 0 (click at 5 s: before
  the load event, nothing had started), 241,723 (15 s), 3,215,850 (30 s)
- c1, click to first glasses: **44.06 to 44.49 s** (click 5 s), **34.69 to 35.14 s** (15 s),
  **19.62 to 20.15 s** (30 s). Page open to first glasses: **49.06 to 50.15 s** in all 9 runs
- A1 (nothing before the click): click to first glasses **43.94 to 44.43 s** at every click time;
  page open to first glasses 48.95 to 49.39 s (click 5 s), 59.15 to 59.32 s (15 s), 74.34 to
  74.44 s (30 s)
- JUDGEMENT (arithmetic on the preset): 6,462,037 bytes at 180,000 bytes a second is 35.9 s of
  pure transfer, plus 562.5 ms for each of 13 files (7.3 s): about 43 s, as measured. Under 5 MB
  would still take about 28 s of transfer alone; "about 15 s on Slow 4G" from page open, with the
  load event at 5.7 s, leaves room for at most about 1.7 MB (transfer alone; the 562.5 ms per request
  and the set-up after the download leave less)

**5.3 Fast 4G (1,012,500 bytes a second, 165 ms per request)**
- Load event 1.18 to 1.22 s after page open
- **c1: the preparation finished 10.24 to 10.57 s after page open.** Click at 5 s (not finished):
  first glasses **5.90 to 6.23 s** after the click (10.90 to 11.23 s after page open). Click at
  15 s and 30 s (finished): first glasses **0.63 to 0.68 s** and **0.67 to 0.72 s** after the click
- A1: first glasses **9.52 to 9.94 s** (click 5 s), **9.82 to 10.22 s** (15 s), **10.28 to
  10.44 s** (30 s) after the click
- With everything ready, c1 needed 0.63 to 0.72 s here against 0.41 to 0.45 s in test 1, mostly from the longer first drawing (351 to 381 ms in these runs
  against 127 to 147 ms; that the real frame causes it is JUDGEMENT, 4.2: no run drew the code-made
  frame under test 2's settings) (5.4)

**5.4 The page's stops and consent in test 2**
- Before the click: **0 long tasks in all 36 runs**; the strip never stalled more than 16.9 to
  20.8 ms; the click handled within 2.1 to 7.5 ms; 0 camera requests before the click
- After the click, 2 long tasks in every run: 92 to 145 ms (the camera starting) and **351 to
  401 ms at the first drawing of the real frame** (test 1 with the code-made frame: 127 to 147 ms
  in c1; 4.2). After the first glasses: 0 long tasks
- 239 to 242 pictures in 8 s in every run; whole picture median 31.7 to 33.0 ms in 22 of 36 runs
  and 19.2 to 20.1 ms in 14 (both c1 and A1 use the worker; the same two groups as in test 1, 3.4, but the slow group came more
  often, 22 of 36 runs against 4 of 12 worker runs in test 1, and its 90th percentile was over 33.3 ms
  in all 22: 34.6 to 36.1 ms)
- 0 page errors, 0 graphics contexts lost, 0 loop errors in all 36

## 6. Every limit, passed or failed

Test 1 (30 runs, `judged-t1-t1-judged.json`; a case passes only if every run passes):
- **L1 consent:** PASS for all 5 cases (0 camera requests before the click in 30 of 30)
- **L2 no stop over 200 ms:** PASS b, c1, c2; FAIL a (2 of 6 runs: 232 and 203 ms after the
  click), FAIL REF (3 of 6: 219 to 225 ms after the click). Before the click every case passes L2
- **L3 glasses within 1.5 s:** PASS for all 5 cases (398 to 571 ms)
- **L4 30 pictures a second, median picture at most 33.3 ms:** PASS b, a, c1, c2; FAIL REF (4 of
  6 runs under 238 pictures). c1 passed with medians up to 30.8 ms (3 of 6 runs near the limit, 3.4)
- **L6 breaks:** PASS for all 5 cases
- **G1 (stricter: no long task at all and strip stall at most 50 ms before the click):** PASS c1
  and c2 (12 of 12 runs); FAIL b (6 of 6: one stop of 74 to 86 ms), FAIL a (1 of 6: 50 ms), FAIL
  REF (6 of 6)

Test 2 (36 runs, `judged-t2-t2-judged.json`):
- **N1 under 5 MB by the first glasses:** FAIL in all 36 (6,465,937 bytes with headers)
- **N2 glasses within 1.5 s of the click:** PASS only for c1 on Fast 4G with the click at 15 s or
  30 s (6 runs, 0.63 to 0.72 s); FAIL in the other 30 runs (5.90 to 44.49 s)
- **N3 usable on Slow 4G within about 15 s:** FAIL in all 18 Slow 4G runs (first glasses 48.95 to
  74.44 s after page open; limits 15.0 / 16.5 / 31.5 s)
- **N4 no stop over 200 ms and no camera before the click:** FAIL in all 36, only because of the
  first drawing of the real frame after the click (351 to 401 ms). Its other parts pass in all 36:
  0 long tasks before the click, 0 camera requests before the click

## 7. Summary for the owner (simple words)

All of it: this laptop, Chrome, a computer-made test head through a fake camera (not a real face,
not a real camera), files from a local server; in test 2 a SIMULATED mobile network, not a real one.

**Test 1: which way removes the 0.1 s stop?** Running the face tracker's preparation in a worker
thread (way c). With the face tracker alone on the page (way b) one stop of 74 to 86 ms stays (its
warm-up); with the hand tracker too (today's Bc) two stops of 69 to 85 ms. In a worker (c1, c2):
**0 stops before the click in 12 of 12 runs**, the shop page as smooth as a page with no try-on
(strip stalls 17 to 19 ms; r20's page with no try-on 17.8 to 18.5 ms, not re-run here), and the glasses 0.41 to 0.46 s after the click. Doing the warm-up after
the click (a) is worse: the stop only moves into the click's wait and the first glasses come later.
The price of the worker: in 4 of 12 runs its face tracker took about 29.5 ms a picture instead of
about 15 ms, and the whole picture 30.6 to 31.2 ms (median), 2.1 to 2.7 ms under the 33.3 ms budget.
In test 2, with the real frame drawn, this slow path came in 22 of 36 runs: whole picture median 31.7
to 33.0 ms (0.3 to 1.6 ms under the budget) and 90th percentile over it in all 22 (34.6 to 36.1 ms).
Cause not proven. New: after the click every way has at least two stops while the try-on layer opens ((a) has three) (about 0.1 s for the camera, 0.13 to 0.23 s for the first 3D
drawing).

**Test 2: does the download finish before the click?** On Chrome's simulated Fast 4G yes, after about 10.2 to 10.6 s
from page open: a click after that gets glasses in 0.63 to 0.72 s, an earlier click (5 s) waits
5.9 to 6.2 s. On the simulated Slow 4G NO: the download takes until about 48 to 50 s after page open, so every
click (5, 15, 30 s) waits; the glasses come about 49 to 50 s after page open. Doing nothing before
the click (A1) costs about 44 s after the click on Slow 4G and about 10 s on Fast 4G.

**The measured size of version 1's try-on files: 6.46 MB on the wire (brotli), 20.3 MB unpacked**
(about 8.0 MB if the host only used gzip), with the face part only and r22's one small frame (its file
0.05 MB on the wire, 0.24 MB unpacked; D10 allows a frame file of up to 3 MB, which was not tested). The
WebAssembly runtime (2.97 MB) and the face model (3.15 MB) are 95% of it. Target 1's "under 5 MB"
FAILS, and "about 15 s on Slow 4G" FAILS by far; by the preset's own numbers even 5 MB would need
about 28 s on Slow 4G, so the two parts of target 1 cannot both hold with files this size
(arithmetic, JUDGEMENT).

**Also new:** with the real frame, the first drawing stops the page for 0.35 to 0.40 s after the
click (with the code-made frame in test 1, way c1: 0.13 to 0.15 s), over the 200 ms limit in every
test 2 run; that the frame's see-through lenses cause the difference is JUDGEMENT (4.2), not isolated
by a test.

## 8. What this work did not answer

- A real network (packet loss, changing speed, HTTP/2 or HTTP/3 from a real host or CDN); Chrome's
  throttling adds a fixed delay per request and a fixed speed
- The worker's own downloads: Chrome's throttling did not slow them (4.2), so in test 2 the page
  downloaded every file (4.3). How long the worker's own downloads take on a real slow network was
  NOT measured
- D7's other branch ("on a slow connection, data saver or low memory, wait for the first sign of
  interest") was not run over the slow network
- A real webcam and a real face (camera start 92 to 145 ms here with the fake camera); phones,
  cheap PCs, other browsers (outside this R&D stage)
- Why the worker's face tracker sometimes took 29.5 ms instead of 15 ms (slow core: JUDGEMENT,
  not proven)
- NOT TRIED: building the 3D drawing and its graphics programs before the click; a lighter lens
  material for the real frame; smaller files (the face model without its unused expressions part,
  0.96 MB unpacked less, r20 5.2); a smaller runtime (Google publishes none, r20 3.3)
- The real frame's placement and look were not judged (its lenses looked milky white, 4.2)
- Only one real frame file was tested, and it is small (50,055 bytes on the wire, 240,900 unpacked).
  D10 allows a frame file of up to 3 MB; a catalogue frame near that size would add up to about 3 MB
  to the 6.46 MB (less after packing): not measured
- The time from a head movement to the screen was not measured
- Nothing here was checked by a separate checker (the lead and monitor M23 read parts of it; their
  corrections are in 3.3, 3.4, 3.7 and section 0)

## 9. Files

- Code (new, all under `scripts/proto/r23/`, README there): `page/` (copy of the prototype with
  `nohand`, `warmlate`, `pipe`, `frame`, `pagefetch`), `serve-r23.js`, `run-r23-test.js`,
  `run-r23-batch.ps1`, `analyze_r23.py`, `judge_r23.py`, `show_r23.py`, `show_first.py`,
  `gate.ps1`, `make-t2-lists.ps1`, `sizes.js`, `lists/t1-smoke.txt`, `t1-judged.txt`,
  `t2-smoke.txt` (now holds the S2c lines), `t2-judged.txt`
- Results `results/proto/r23/`: `T1-*` (30 judged runs) and `T2-*` (36 judged runs), each with
  `run.json`, `shop-log.json`, `summary.json`; smoke runs `S1-*`, `S2-*`, `S2b-*` (failed by my
  server, 4.4), `S2c-*` with screenshots `shot.png` where taken; `judged-t1-t1-judged.json`,
  `judged-t2-t2-judged.json`, `gate-t1-judged.json`, `gate-t2-judged.json`, `sizes-t2.json`
- Logs: `logs/r23-batch-t1-smoke-20261213-020433.log`, `r23-batch-t1-judged-20261213-020911.log`,
  `r23-batch-t2-smoke-*.log` (3), `r23-batch-t2-judged-20261213-024511.log`, `r23-server.log`,
  `r23-run-<RUN>.log` (one per run)
- Saved sources: `work/pages/raw.githubusercontent.com/devtools-networkmanager-ts.*`,
  `work/pages/w3c.github.io/w3c-long-animation-frames-spec.*`; three lines in `logs/fetch-log.csv` (one for the moved-page stub, deleted)
- Nothing downloaded or installed; nothing on C:; D: only read (three.js files and the hand model
  copy served read only)

## 10. Processes at the end (03:28:56, listed by command line containing "try-ON")

- Stopped by me: the r23 server (node 16204, stopped 03:28:56; the earlier servers 12216 and 47208
  were stopped at 02:32:41 and 02:40:02); every test Chrome closed itself after its run (0 Chrome
  with a `chrome-rig` profile left); every batch window closed itself; my waiters all ended
- Still running, NOT mine: 40152 powershell `scripts\watch-progress.ps1` (the progress window,
  since 00:52:59); 15064 and 40552 bash (started 03:22:27, monitor M23's waiter on this file)
- The owner's Chrome (34632) was left open, as asked

## 11. Disk clean-up

- E: free: 10.59 GB (Get-PSDrive, 01:56:44) before the work; 10,826 MB before the clean-up and
  10,827 MB after it (03:29:17)
- Deleted (my own, not cited): `scripts/proto/r23/__pycache__/`, the moved-page stub
  `work/pages/w3c.github.io/w3c-longtasks-spec.html/.txt`, the judge's code-check output on the smoke
  runs, four batch "done" marker files: 48,671 bytes in all
- Kept (cited or needed to repeat a run): `results/proto/r23/` 251 files, 10,609,979 bytes;
  `logs/r23-*` 86 files, 147,679 bytes; `scripts/proto/r23/` 27 files, 982,899 bytes. Each run's
  Chrome profile was deleted by the runner after the run

Status: FINISHED 2026-12-13 03:30:19
