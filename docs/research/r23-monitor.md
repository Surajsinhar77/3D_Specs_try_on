# Monitor M23: watching agent r23 (page stop and slow network tests)

Started: 2026-12-13 01:51:50 (Get-Date on this laptop)
Status: FINISHED 2026-12-13 03:32:48 (clock read in the step that deleted `work/m23/`)

Monitor M23 is read only. It watches r23's research file
`docs/research/r23-page-stop-and-slow-network.md`, its code `scripts/proto/r23/`, its results
`results/proto/r23/` and its logs `logs/r23-*.log`. It never messages r23 and never stops or changes
anything. Findings: SERIOUS (sent to the lead at once) or MINOR (batched, at most one message a round).

## Round 1

Time: 2026-12-13 01:51:50
Readings: r23's research file does not exist yet; no `scripts/proto/r23/`, no `results/proto/r23/`,
no `logs/r23-*.log`.
Machine readings (01:52:40, `work/m23/readings.ps1`): committed memory 23.85 GB of a 30.53 GB limit
(margin 6.68 GB); C: 1.33 GB free; E: 10.59 GB free. Top CPU: ARWSRVC (antivirus) 8.4%, System 3.2%,
nothing else over 2%. r23 was only searching files (an `rg` for "emulateNetworkConditions|Slow 4G").
Baseline, not r23's (noted so later rounds can tell them apart):
- One everyday Chrome (pid 34632, started 2026-12-12 23:58:34, command line only
  `chrome.exe http://127.0.0.1:8795/`, no test profile, no debugging port); nothing listens on 8795 now.
  Not a test instance. If r23's batches run while it stays open, it is one more Chrome on the machine.
- Epic Games Launcher and its EOS overlay are running (light CPU now).
- Two `-noexit` PowerShell windows from 2026-12-12 23:34 are VS Code's own terminals, not r23's.
- The progress window `scripts/watch-progress.ps1` (pid 40152, from 00:52:59) is the lead's.
Findings: none yet (nothing of r23 to check).
ALARM check: C: 1.33 GB (over 0.5 GB), commit margin 6.68 GB (over 1 GB), Chrome test instances 0. No alarm.

## Round 2

Time: 01:59:50 (woken at 01:59:10: r23's research file appeared, last written 01:58:55, 191 lines)
Readings (01:59:50): commit 23.63 GB of 30.53 GB (margin 6.90 GB); C: 1.35 GB free; E: 10.58 GB.
No CPU-heavy process (top 1.7%). No test Chrome; the everyday Chrome pid 34632 still open. No
`scripts/proto/r23/`, no `results/proto/r23/`, no `logs/r23-*.log` yet.
Findings:
- MINOR, r23 file line 36 to 37: "two bash shells started 01:53:03 (the lead's waiter on this file;
  not mine)". They were monitor M23's waiter, not the lead's. No effect on any number.
- MINOR (to check later), plan 1.1 line 69 names `gate.ps1` (memory gate) but gives no formula or
  numbers; the brief's gate is committed memory + the batch's cost + 1 GB at most the limit, and C:
  at least 0.5 GB free. To check when `gate.ps1` exists.
Checked OK:
- Order: plan and pass limits written 01:58 (Status line "plan written 01:58:08"), file last written
  01:58:55; no code, no result, no log exists yet, so nothing judged came before the limits.
- Network SOURCE: the saved DevTools source `work/pages/raw.githubusercontent.com/devtools-networkmanager-ts.txt`
  (saved 01:53:35) has, word for word, lines 682 to 699: "download: 1.6 * 1000 * 1000 / 8 * .9",
  "upload: 750 * 1000 / 8 * .9", "latency: slow4GTargetLatency * 3.75" with line 676
  "const slow4GTargetLatency = 150;", and "download: 9 * 1000 * 1000 / 8 * .9", "upload: 1.5 * 1000 *
  1000 / 8 * .9", "latency: fast4GTargetLatency * 2.75" with line 689 "const fast4GTargetLatency = 60;";
  lines 674 to 675 the "renamed in May 2024" note. r23's arithmetic checked: 180,000 B/s, 84,375 B/s,
  562.5 ms; 1,012,500 B/s, 168,750 B/s, 165 ms. All right.
- W3C quote: `work/pages/w3c.github.io/w3c-long-animation-frames-spec.txt` line 70 has "This API
  surfaces tasks that take 50ms or more. A website without these tasks should respond to user input
  in under 100ms". Right.
- r23's machine numbers (line 34): commit limit 31,264 MB equals the 30.53 GB I read (1,024 MB to
  the GB). Consistent.
- Limits look strict, not loose: "every run must pass"; 5 MB = 5,000,000 bytes on the wire with the
  frame file in; "about 15 s" given no margin; test 2's A1 gets the same version-1 files (face only,
  processor, real frame) as the chosen way, and r20's A is left out because it would download 5.5 MB
  more (a fair-comparison point in r23's favour). Invalid-run rule (hidden or minimized page, repeat
  once) written before any run; other failures stay on record.
- Point to watch: N1 counts bytes ON THE WIRE (compressed by `--compress`); the result must also
  give the unpacked number (plan 1.3 says it will).
ALARM check: C: 1.35 GB, margin 6.90 GB, 0 test Chrome. No alarm.

## Round 3

Time: 02:05:36 to 02:07:30 (woken: r23's file changed, last 02:04:25; section 2.1 added)
Readings: 02:05:48 commit 24.99 GB of 30.53 GB (margin 5.54 GB), C: 1.34 GB; 02:07:14 commit 24.14 GB
(margin 6.39 GB), C: 1.34 GB, E: 10.58 GB. Top CPU at 02:05:48: VS Code 6.1%, a Chrome 5.3%; at
02:07:14 svchost 7.8%, nothing of r23's own. r23 was in its SMOKE batch (`logs/r23-batch-t1-smoke-20261213-020433.log`,
5 runs, written as not judged). One test Chrome at a time seen (pid 16160, port 9339, profile
`work/chrome-rig/r23-S1-c2-8/profile`, 02:06:40). Its waiter `scripts/proto/wait-for-file.ps1` has
`-TimeoutS 480`. No -NoExit in r23's processes.
Findings:
- MINOR, timing hygiene: the everyday Chrome (pid 34632, open since 23:58:34, a tab on
  `http://127.0.0.1:8795/` where nothing listens) stays open beside the test Chrome. It is idle (not in
  the batch's "processor time in 3 s before the run" top 5), and r23's machine line (34 to 37) does not
  name it. Not a second TEST instance, so no alarm.
- MINOR, `scripts/proto/r23/analyze_r23.py` line 161: every non-shop file counts as try-on, so
  `/favicon.ico` (309 bytes on the wire in S1-b8) is counted in "tryon_wire". Effect 309 bytes in
  about 20 MB; no effect on N1's verdict.
- MINOR, `judge_r23.py` line 88: N4 checks long tasks and camera requests before the click, not the
  device lists. This matches the plan's own bracket "(no long task over 200 ms; 0 camera requests before
  the click)", so it is not a change; noted only.
Checked OK:
- Order: plan and limits 01:58; code 01:58 to 02:04; the network-check wording made exact at 02:04
  "before any run" (2.1): the ±20% became a lower bound only (a run is INVALID if the largest file came
  in under 80% of the expected time). The old text (1.3, line 115 to 116) is still in the file and the
  change is written beside it, at 02:04, before the first run (smoke started 02:04:33). Not silent.
  `judge_r23.py` was written 02:05:28 (during the smoke batch, before any judged run).
- Limits in code match the plan text 1.5: L1 (0 camera requests, 0 device lists before, exactly 1
  total), L2 (200 ms on long tasks, three strip windows, wishlist, click handling, picture gap), L3
  1500 ms, L4 238 pictures and median 33.3 ms, L6, G1 (no long task before the click, strip at most
  50 ms), N1 `< 5_000_000` on the wire, N2 1500 ms, N3 `max(15000, click + 1500)` = 15.0 / 16.5 /
  31.5 s, N4 200 ms (judge lines 58 to 88).
- Memory gate in `run-r23-batch.ps1` lines 29 to 61: committed + 1,229 MB (one test Chrome) + 1,024 MB
  at most the limit, and C: at least 512 MB; waits up to 10 minutes, then skips and writes it down;
  the gate's numbers go into the log before each run (seen in the smoke log). Matches the brief.
  (`gate.ps1` named in plan 1.1 was not made; the gate is inside the batch script.)
- Fair comparison, test 1 judged list `scripts/proto/r23/lists/t1-judged.txt` (written 02:04:07, before
  any judged run): 30 runs, 10 configurations x 3; inside each click time every case has the same
  `approach=1`, the same `probe=1 mem=1` (30-s clicks) and the same default video `head-still-front`
  (`run-r23-test.js` line 33); cases differ only in page (`app` only for REF), mode and the named
  options.
- `nohand=1` really leaves the hand model out: smoke S1-b8's file list (`results/proto/r23/S1-b8/summary.json`)
  has three.js 670,981, vision bundle 156,108, wasm loader 337,257, wasm 14,936,833, face model
  3,758,896 bytes and small app files, no hand model; total 19,940,569 bytes (test 1 sends files
  unpacked, no compression, as the plan says).
- Smoke numbers seen (NOT judged, for reference only): S1-b8 click to glasses 448.1 ms, long task
  before the click 85 ms; S1-a8 (warm-up after the click) 577.0 ms, longest task 221 ms.
ALARM check: C: 1.34 GB, margin 5.54 GB at the lowest, test Chrome instances 1 at a time. No alarm.

## Round 4

Time: 02:13:02 (woken: r23's file changed, last 02:09:44; sections 2.2 to 2.5 added)
Readings (02:13, light only, no process scan during the judged batch to keep my CPU use down): C:
1.4 GB free, E: 11 GB free (`df`); one r23 Chrome profile at a time (`work/chrome-rig/r23-T1-c1-30-1`).
From r23's own batch log `logs/r23-batch-t1-judged-20261213-020911.log`: gate open before each run,
committed 24,321 to 24,455 MB of 31,264 MB, C: 1,358 to 1,369 MB; other processes' processor time in
the 3 s before each run at most 0.61 s (VS Code before run 4; about 2% of the 10-core machine).
State: test 1 JUDGED batch started 02:09:11 (30 runs, about 55 s each, so it should end near 02:37);
4 runs done or running at 02:12:19; all 3 finished so far VALID.
Findings: none new.
Checked OK:
- Order: judged batch 02:09:11, after the plan (01:58), the code (to 02:05:28) and the smoke batch
  (02:04:33 to 02:07:49, written as "NOT judged; no number here is a result").
- No silent change: after the smoke runs showed long tasks AFTER the click (107 to 131 ms at camera
  start, 145 to 262 ms at the first drawing), r23 wrote "The limits stay as written at 01:58" (2.3) and
  only adds a before/after split to the report. L2 still counts the whole run.
- 2.4 machine line names the owner's Chrome (34632, 0 s processor time in 3 s) and my waiters; gate
  sum 24,366 + 1,229 + 1,024 = 26,619 MB at most 31,264 MB: arithmetic right.
- Judged list unchanged since 02:04:07.
- To watch: `results/proto/r23/judged-t1-t1-smoke.json` (02:10:04) is the judge run over the SMOKE runs.
  Allowed as a driver check; it must never be cited as a result.
ALARM check: C: 1.4 GB, commit margin at least 6.8 GB by the batch log, 1 test Chrome. No alarm.

## Round 5

Time: 02:28:52 (mid-batch look) and 02:38:51 to 02:41 (woken: r23 wrote test 1's results, last 02:36:22)
Readings: 02:40:36 commit 23.98 GB of 30.53 GB (margin 6.55 GB); C: 1.36 GB; E: 10.58 GB. Top CPU:
r23's compressing server (node 16204, 8.3%, restarted 02:40:01), nothing else over 1.6%. The everyday
Chrome 34632 still open (idle). Test 1 batch log: other processes' processor time in the 3 s before
each of the 30 runs at most 0.61 s (VS Code, run 4); the rest 0.09 to 0.53 s. Test 1 judged batch:
30 of 30 VALID, none skipped, none repeated (`judged-t1-t1-judged.json`: missing [], invalid_or_failed []).
Findings:
- SERIOUS (wrong number), r23 file line 325 to 326 (3.4): "whole picture median 16.8 to 17.7 ms in 4
  runs and 30.6 to 30.8 ms in 2 runs". The summaries give 3 and 3: T1-c1-2-1 17.7, T1-c1-2-3 17.0,
  T1-c1-30-1 16.8; T1-c1-2-2 30.6, T1-c1-30-2 30.6, T1-c1-30-3 30.8 ms (face tracker 29.5, 29.5, 29.6
  ms in those three). So the slow worker path came in HALF of c1's runs (c2: 1 of 6), and c1's p90 was
  33.3, 31.7 and 32.1 ms there, at the 33.3 ms limit. No verdict changes (L4 uses the median), and the
  1.4 rule picks c1 by click-to-glasses, but the text understates how often the worker ran slow.
- MINOR, line 307 to 308 (3.3): case (a)'s second after-click task (camera start) is given as "90 to
  116 ms"; by `split` order the second tasks are 104, 114, 101, 127, 95, 98 ms = 95 to 127 ms. The first
  (warm-up, 89 to 130 ms) is right. No verdict changes.
- MINOR, line 356 to 357 (3.7): "the glasses still 0.41 to 0.45 s after the click" for c1 and c2; c2's
  2-s runs were 464.7, 452.6, 461.6 ms, so 0.41 to 0.46 s (c1 alone 0.41 to 0.45 s is right).
Checked OK (numbers against `results/proto/r23/T1-*/summary.json`, script `work/m23/t1check.py`):
1. Click to first glasses, all 30 runs, as written in 3.1 to 3.5 (for example REF-30 462.3/439.0/467.3,
   b-30 410.8/471.0/398.3, a-30 571.4/447.4/458.3, c1-2 412.7/447.5/449.9, c2-2 464.7/452.6/461.6 ms).
2. 3.6 medians at the 2-s click: c1 447.5 ms, c2 461.6 ms. Right; c1 chosen by the 1.4 rule.
3. REF long tasks before the click 81+81, 78+72, 78+69 (30 s) and 83+75, 81+74, 85+71 (2 s). Right.
4. b: one long task before the click, 79, 81, 86, 80, 78, 74 ms. Right.
5. a: 0 long tasks before the click in 5 of 6, 50 ms in T1-a-2-1. Right.
6. c1 and c2: 0 long tasks before the click in 12 of 12; strip 17.0 to 17.6 (c1) and 17.0 to 19.2 ms
   (c2). Right.
7. Wishlist clicks: REF 19.4 to 21.7, b 20.2 to 33.1, c1 20.8 to 21.4, c2 20.5 to 21.3 ms. Right.
8. L2 failures: REF 2-s first drawing 219, 219, 225 ms; a 232 ms (T1-a-30-1) and 203 ms (T1-a-2-2).
   Right.
9. L4 failures of REF: 235, 237, 223, 230 pictures. Right.
10. c1 after the click 97 to 115 and 127 to 147 ms; c2 99 to 112 and 128 to 147 ms. Right.
11. Judge verdicts per case in `judged-t1-t1-judged.json` match 3.1 to 3.6 (b fails only G1; a fails
   L2 and G1 at 2 s, L2 at 30 s; REF fails L4, G1 and, at 2 s, L2; c1 and c2 pass all).
- Wording checked: the result block (line 275 to 279) names this laptop, Chrome, the computer-made test
  head through the fake camera, files from the disk, no network. "No stop" claims carry the numbers.
- Test 2 so far: two smoke rounds (S2-*, S2b-*) INVALID or wrong and KEPT on record with the reason
  (4.2: worker downloads not throttled, caught by r23's own check, ratio 0.022; 4.4: the compressing
  server kept old files in memory, so A1 also downloaded the hand model, 5,371,250 bytes). The fix
  (`pagefetch=1`: every try-on byte through the page) was written before any judged test-2 run, with
  its JUDGEMENT on what it changes against a real visit.
- Test 2 judged list `scripts/proto/r23/lists/t2-judged.txt` (written 02:35:59, no judged run yet): 36
  runs, 12 configurations x 3; c1 and A1 have the same net, click time, `approach=1`, `clickFrom=nav`
  and options; A1 differs only by mode A and `trackworker=1` (the same worker tracker, started after the
  click). Fair.
- To watch in round 6: the compressing server made its copies in 49.2 s of work at its start (4.1); the
  judged batch must start after that work ends, or the first runs share the processor with it.
ALARM check: C: 1.36 GB, margin 6.55 GB, 1 test Chrome at a time. No alarm.

## Round 6

Time: 02:51:06 (woken: 4 runs of the test 2 judged batch ended)
Readings (from r23's logs, no process scan during the batch): test 2 judged batch
`logs/r23-batch-t2-judged-20261213-024511.log` started 02:45:11, 36 runs; gate open before each run
(committed 24,261 to 24,345 MB of 31,264 MB; C: 1,381 to 1,385 MB); other processes' processor time in
the 3 s before each run at most 0.38 s. One r23 Chrome profile at a time (my waiter's folder count).
Findings:
- MINOR, to watch in the final text: the frame file goes compressed. In T2-c1-slow4g-5-1 `frame.glb` is
  50,355 bytes on the wire and 240,900 unpacked. Counting it on the wire follows the plan (N1), but the
  MB claim must say so. A real frame of up to 3 MB (D10) is not what was tested.
Checked OK:
- The compressing server was ready at 02:40:52 (`logs/r23-server.log`), before the judged batch started
  at 02:45:11. The server's start-up work did not overlap any judged run.
- Throttling held in the judged runs so far: ratio 1.023 to 1.032 (largest file `face_landmarker.task`,
  3,147,397 bytes: 18,626.5 ms measured against 18,048.0 ms expected in T2-c1-slow4g-5-1). Every try-on
  file came through the page ("where": page for all 13, the worker's own download gone).
- T2-c1-slow4g-5-1 and T2-A1-slow4g-5-1 (`summary.json`): the same 13 try-on files, the same bytes:
  6,465,937 on the wire (headers in), 6,462,037 as sent by the server, 20,324,624 unpacked; no hand
  model; the frame files in. Fair inputs. Shop page apart: 807,040 on the wire.
- Run results so far, in the log and the summaries alike: c1 Slow 4G click 5 s: click to glasses
  44,487.3 ms, page open to glasses 49,488.2 ms; A1 same: 44,336.0 and 49,347.4 ms.
ALARM check: C: 1.38 GB, commit margin about 6.9 GB, 1 test Chrome. No alarm.

## Round 7 (last): r23 FINISHED, end checks

Time: 03:22:17 (a light look on a timeout wake: test 2 judged batch 30 of 36 runs VALID) and 03:30:41
to 03:33 (woken: r23's Status "FINISHED 2026-12-13 03:30:19").
Findings:
- MINOR, section 7 (owner's summary, line 563 to 564) gives the worker's slow path only for test 1 ("in
  4 of 12 runs ... about 29.5 ms"). In test 2 it was more often: 22 of 36 runs (c1 and A1, both on the
  worker) had a whole-picture median of 31.7 to 33.0 ms, 0.3 to 1.6 ms under the 33.3 ms budget (section
  5.4 has it; my check `work/m23/t2check.py` gives the same 22 and 14). The summary is milder than
  the evidence on target 2. Section 5.4's "the same split as in test 1" is also loose: 22 of 36 is not
  4 of 12.
- MINOR, section 8 (not answered): the tested frame file is r22's copy, 50,055 bytes on the wire and
  240,900 unpacked. D10 allows a frame file of up to 3 MB, so with a large real frame the 6.46 MB
  goes higher. Not stated.
- Outside r23 (one line, for the lead): `docs/research/r22-real-frame-test.md` line 460 says "[Lead's
  correction, 2026-12-13 about 01:55 ...]", but the file was last written at 01:51:59 (mtime). The
  time is in the future of the write (mistakes rule 31).
Corrections made after my round-5 message (checked against the summaries):
- 3.4: the wrong "4 runs / 2 runs" text is KEPT and marked "WRONG (my text of about 02:33, kept)". The
  CORRECTED block (02:44) is right: slow in 3 of 6 c1 runs (30.6, 30.8, 30.6 ms; p90 31.7, 32.1, 33.3
  ms); c2 1 of 6 (T1-c2-2-2: 31.2 ms, face 29.8, p90 35.8 ms); b face 14.6 to 15.0 ms.
- 3.3: the camera-start task is now 95 to 127 ms, with the wrong text kept. r23 also corrected its own
  medians by itself: a 458 and 513 ms against b 411 and 448 ms (checked: 458.3, 513.1; 410.8, 448.2).
- 3.7 and 7: "0.41 to 0.46 s". Right.
Test 2 numbers checked against `results/proto/r23/T2-*/summary.json` (36 files), `judged-t2-t2-judged.json`
and `sizes-t2.json` (all right):
1. 36 of 36 VALID; judge: missing [], invalid_or_failed []; throttle ratio 1.016 to 1.171.
2. Bytes by the first glasses, the same in all 36: 6,465,937 on the wire with headers, 6,462,037 body
   (brotli sum in `sizes-t2.json`), 20,324,624 unpacked; gzip-only 8,054,071 (sum, computed, not sent).
3. Per file: WASM 2,973,827 / 14,936,533; face model 3,147,397 / 3,758,596; frame 50,055 / 240,900;
   these two big files are 94.7% of the bytes on the wire (6,121,224 / 6,462,037).
4. Slow 4G load event 5.64 to 5.71 s (5,638.5 to 5,707.0 ms); c1 preparation done 48.4 to 49.5 s; not
   finished before any click.
5. c1 Slow 4G click to glasses 44.06 to 44.49 (5 s), 34.69 to 35.14 (15 s), 19.62 to 20.15 s (30 s);
   page open to glasses 49.06 to 50.15 s.
6. A1 Slow 4G click to glasses 43.94 to 44.43 s; page open 48.95 to 49.39, 59.15 to 59.32, 74.34 to
   74.44 s.
7. Bytes before the click (c1): 0, 241,723, 3,215,850 (Slow 4G 5/15/30 s).
8. Fast 4G: load 1.18 to 1.22 s; c1 ready 10.24 to 10.57 s; c1 click to glasses 5.90 to 6.23 (5 s),
   0.63 to 0.68 (15 s), 0.67 to 0.72 s (30 s); A1 9.52 to 9.94, 9.82 to 10.22, 10.28 to 10.44 s.
9. Page: 0 long tasks before the click in 36 of 36; strip 16.9 to 20.8 ms; click handled 2.1 to 7.5 ms;
   after the click 92 to 145 ms and 351 to 401 ms (first drawing of the real frame); 0 camera
   requests before the click; 0 errors.
10. Verdicts: N1 FAIL 36 of 36; N2 PASS only c1 Fast 4G 15 s and 30 s (6 runs); N3 FAIL all 18 Slow 4G
    runs; N4 FAIL all 36, only for the after-click drawing. Same as the judge file.
11. Arithmetic in 5.2: 6,462,037 / 180,000 = 35.9 s; 13 x 0.5625 = 7.3 s; 5,000,000 / 180,000 = 27.8 s.
    Right.
Wording checked: sections 5 and 7 say "SIMULATED", "computer-made test head", "fake camera", "not a
real face, not a real camera". The MB claim says "on the wire (brotli)" AND "unpacked" and that the
frame is included (section 7 line 574 to 575). No "passes" or "no stop" without its number and limit.
Order and limits, whole run: plan and limits 01:58:08; the code's limits equal them; the only wording
change (network check, lower bound) was written at 02:04 before any run, with the old text kept; no
limit changed after a result. Failed or wrong driver checks (S2, S2b) are kept on record and named.
Cases in each test differ only in the named options.
End checks:
- Processes (03:31:40, every command line containing "try-ON"): only pid 40152, `scripts/watch-progress.ps1`
  (the lead's progress window, since 00:52:59). No node, no server on 8793, no test Chrome on 9339, no
  `chrome-rig` profile, no `wait-for-file` waiter, no batch window. The owner's everyday Chrome 34632
  is not in this list (no "try-ON" in its command line) and was left open, as r23 says.
- Clean-up block (section 11) against the disk, all equal: `results/proto/r23/` 251 files, 10,609,979
  bytes; `logs/r23-*` 86 files, 147,679 bytes; `scripts/proto/r23/` 27 files, 982,899 bytes; E: free
  10,827 MB. The deleted items are gone (`__pycache__`, the batch "done" markers,
  `judged-t1-t1-smoke.json`, the moved-page stub). The cited sources are kept. `work/chrome-rig/` has
  no r23 profile (its other folders are older and not r23's).
- r19 to r22 files: nothing under `docs/research`, `scripts/proto` or `results/realframe` outside r23's
  own was written after 01:51:31 except `r22-monitor.md` (01:51:23) and `r22-real-frame-test.md`
  (01:51:59, the lead's correction above), both from r22's finish. `frame.glb` still 240,900 bytes,
  last written 01:24.
- Timing hygiene over all 66 judged runs: gate open every time; other processes' processor time in the
  3 s before each run at most 0.61 s; never two test Chromes at once (my waiters' folder count). No
  ALARM in any round: C: 1.33 to 1.4 GB free, commit margin at least 5.5 GB.

## Monitor's own clean-up and summary

- Deleted at 03:32:48: my scratch folder `work/m23/` (4 files, 19,837 bytes: the readings script, the
  copy of r23's plan for the diff, two number-check scripts). Nothing on C:; nothing changed on D:; I
  sent no message to r23 and stopped nothing. My background waiters all ended (the last one at
  03:30:36).
- Rounds: 7 (01:51, 01:59, 02:05, 02:13, 02:38 to 02:41, 02:51, 03:30 to 03:33), plus light looks on
  wakes at 02:28 and 03:22.
- Messages to the lead: 02:07 (3 MINOR), 02:41 (1 SERIOUS: c1's 4/2 runs should be 3/3; 2 MINOR).
  r23 corrected all three at 02:44 and kept the wrong text.
- Overall: no silent limit change, no unfair comparison, no hidden failure, no overwritten cited file,
  no disturbed timing run, no ALARM. One wrong number (fixed) and five small wording or attribution
  points.

Status: FINISHED 2026-12-13 03:32:48
