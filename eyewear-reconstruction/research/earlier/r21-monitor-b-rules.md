# r21 monitor B: the owner's rules about the machine, the disk, downloads and the goal

Started: 2026-12-12 19:08 (clock read with Get-Date).
Status: FINISHED 21:28 (13 rounds, 19:08 to 21:28; r21 said FINISHED at 21:24 and its clean-up was checked against the disk)

Summary:
- No ALARM in any round. Committed memory stayed between 24.65 and 27.98 GB (limit 32.12, then 30.76
  GB once the page file shrank); C: never fell below 2.14 GB free; r21 never ran two heavy jobs at
  once, and from 19:10 its chains checked a memory gate before every job.
- SERIOUS 1 (19:13, resolved by 19:18): 13 finished r21 PowerShell windows were still open, holding
  about 0.95 GB of committed memory between them (15 windows in all); they were closed by 19:18.
- SERIOUS 2 (21:28, open): after FINISHED, 5 never-ending background wait loops on r21's logs are
  still running (bash pairs under claude.exe: pids 9816, 24916, 20560, 44748, 44488). Three wait for
  "done" in UTF-16 logs that Git Bash's grep cannot match, and two for an "end m4" that chain 2 never
  wrote. Small cost (83 MB), but against the order "stop its own programs at the end". Not stopped by me.
- r21's clean-up matches the disk: model.ckpt deleted (URL recorded), `work/frame3d-tmp` gone, E: from
  8.77 to 10.68 GB (about 1,958 MB; r21 says 1,957.0), `results/frame3d` 375.0 MB kept, list 39 items
  and 1,951.2 MB.
- Nothing of r21 found on C: (site-packages, Temp, .cache, pip, Hugging Face caches); nothing changed in
  `D:\personal project\NEXA-3\web\gl`; nothing written into the borrowed `baby_ai` venv; Chrome
  profiles inside the project; every download and install recorded with a licence; no login, paid
  page or token; on the six subtopics, synthetic renders only.
- MINOR: 1 (DINO record) and 5 (curl fetches not logged) were fixed by r21, and 2 (stale line) was
  answered with a correction line. Still open: 3 (run_tune.ps1 overwrites its log; the 18:58 log was
  lost), 6 (C: lost 0.92 GB at 19:35 to 19:46, cause not found, not r21 as far as checked), 7 (an old
  `tail.exe` from 11 December, not r21), 8 (`scripts/frame3d/__pycache__`, 134 KB), 9 (section C's
  page-file reason for C:'s fall does not cover the 19:35 to 19:46 drop).
- My own scratch scripts in `work/monitor-b/` were deleted at 21:27. My round 5 C: scan ran 3
  minutes before I stopped it (not light work; noted in round 5).

What this file is: monitor B watches research agent r21 (frame to 3D model, started 16:26, due about
21:30) while it runs, and writes what it finds here. Read only: monitor B changes nothing except this
file, and its own small check scripts in `work/monitor-b/` (deleted at the end). ALARM and SERIOUS
findings go to the lead at once.

Thresholds (from the lead's brief): ALARM if committed memory is over 30 GB, C: under 1.0 GB free, or
two heavy jobs run together.

## Rounds

### Round 1, 19:08 to 19:13

Readings:
- 19:08:33: physical memory 15.69 GB, free 3.57 GB; committed 27.98 GB of a 32.12 GB limit.
  19:10:59 (r21's own gate line in `logs/r21-judging-m2.log`): committed 26.17 GB. 19:12:24: committed
  27.15 GB, free RAM 4.01 GB.
- Free disk 19:12: C: 2.14 GB, E: 8.80 GB (D: 10.70 GB at 19:08).
- Page file `C:\pagefile.sys`: allocated 16,823 MB, in use 2,967 MB, peak 8,045 MB.
- r21's programs: 19:08 one python job (pid 8400, `m4_triposr.py` T1 clean, "camera" tuning, 2.16 GB
  working set, ran 19:08:18 to about 19:10:26); 19:11 one python job (pid 38956, `m2_visual_hull.py`
  J1 clean, started 19:10:59 by `run_chain.ps1`). Node `server.js` port 8793 (33 MB) since 17:21. No
  Chrome running. Never two heavy jobs at once in this round. `run_chain.ps1` runs its methods one
  after another and checks a memory gate (committed over 29 GB or C: under 1.2 GB: do not start)
  before each job.

Findings:

SERIOUS 1 (memory): 15 PowerShell windows of r21 are open with -NoExit, 13 of them for runs that
already ended: find-existing-frame3d (17:13), get-triposr (17:34), run_judging m1 (18:00), run_tune
x7 (18:13 to 19:02), run_floors (18:22), run_m3 (18:30), remeasure (18:53); plus the node server
window (17:21) and the running run_chain window (19:10). Together they hold 954 MB of private
(committed) memory, about 60 to 72 MB each, at a time when committed memory is 27 to 28 GB of 32.1
GB and the lead told r21 at 19:07 to stop unused processes. Closing the finished ones would free
about 0.8 GB of commit. Rule 17 says windows are left for the owner to minimise, so this is the
lead's decision. Sent to the lead at 19:13.

MINOR 1 (record): `work/hf-cache/` holds DINO `config.json` (454 bytes, 18:49, fetched by TripoSR at
run time from facebook/dino-vitb16). It is in `memory/already-on-this-pc.md` but has no row in
`work/downloads/RECORD.md`, and no licence is written for it in either file.

MINOR 2 (record): `memory/already-on-this-pc.md` line 193 still says "Nothing has been installed for
this project.", while r21's block in the same file (line 209) records the pip install into
`work/pylib/`. Stale line, contradicts the new one.

MINOR 3 (log lost): `scripts/frame3d/run_tune.ps1` line 7 starts each log without -Append, so a
re-run with the same label overwrites the earlier log. The m4 "printed" run of 18:58 (window pid
24176) had its log `logs/r21-tune-m4-printed.log` overwritten by the 19:02 run; the 18:58 run's
log is gone.

MINOR 4 (short run without a log file): the m4 "camera" tuning run (19:08:18 to about 19:10:26, about
2 minutes) was started without a window or a log in `logs/`; its outputs are in
`results/frame3d/m4/tuning/camera/`. Under the 3-minute rule, so not a breach; noted only.

Clean-up watch list for the end (no breach now): `models/triposr/` 1,599.6 MB (model.ckpt to be
deleted after M4 is measured); `results/frame3d/` 673.8 MB in 3,699 files, of which 65 GLB files are
474.6 MB and `m1/tuning/` alone is 274.6 MB; `work/chrome-rig/frame3d/` 18.7 MB (r21's Chrome profile);
`work/frame3d-tmp/` 0.3 MB; `work/pylib/` 1.9 MB; `work/hf-cache/` 3 small files.

Checked and found fine:
- C:: no new folder in `C:\Python313\Lib\site-packages` since 16:20. No item over 20 MB written since
  16:20 in `C:\Users\Lenovo\AppData\Local\Temp` (newest: small logs and 0-byte .tmp files),
  `C:\Users\Lenovo\.cache` (last change 11-11) or `C:\Users\Lenovo\AppData\Local\pip` (last change
  11-11). No `C:\Users\Lenovo\.u2net`, no Hugging Face cache on C:. Torch's compile cache
  (`torchinductor_Lenovo`) is in `work/frame3d-tmp/`: r21 sets TEMP and TMP to that folder.
- D:: nothing under `D:\personal project\NEXA-3\web\gl` changed or created after 16:20 (three.js was
  copied out of it, read only).
- Other project read only: r21 imports transformers from `E:\personal_project_2.o\baby_ai\.venv`.
  1,441 `__pycache__` folders there: none changed since 16:20; no top-level item changed. So nothing
  was written into that venv.
- Chrome profiles: `scripts/fetch_page.py` gives each headless Chrome run its own profile under
  `work/chrome-runs/` (now empty); `scripts/frame3d/render.js` uses `work/chrome-rig/frame3d/`. Not
  the owner's Chrome profile.
- Downloads and installs: SunglassesKhronos (CC BY 4.0), TripoSR weights 1,677,246,742 bytes (MIT,
  with SHA-256), TripoSR code (MIT), omegaconf/einops/antlr4 into `work/pylib/` (BSD/MIT/BSD) are all
  in RECORD.md and already-on-this-pc.md, each with a licence, after a rule-23 search
  (`logs/find-frame3d-20261212-171352.txt`). pip cache `work/pip-cache` is gone (deleted 19:03).
- `logs/fetch-log.csv`: 154 rows from 16:29:16 to 17:11:21, all public pages (arXiv, GitHub raw,
  Hugging Face API, vendor and help pages, patents, Wikipedia). No login, sign-up, checkout or paid
  page. The only row with "token" in it is TripoSR's source file `tsr/models/tokenizers/image.py`.
- Tokens and passwords: none found in `scripts/frame3d/` or `docs/research/r21*` (searched for
  token=, api_key, apikey, password, passwd, secret, bearer, hf_ keys, authorization:).
- Long runs: every run over 3 minutes so far has a visible window and a log `logs/r21-*.log`.
- Goal: the research file's sections are D (desk research), P (test protocol), R (judging results),
  E (experiments), all on synthetic renders and on the six subtopics. No online demo, upload, phone,
  device or real-person test found. The only mention of a login says TRELLIS-type gated downloads
  need one "which this work may not use".

### Round 2, 19:18 to 19:21 (woken by a change of r21's research file at 19:18:28)

Readings (19:18:38): free RAM 4.64 GB; committed 25.75 GB of a 30.76 GB limit (the limit fell
because the page file shrank: allocated 15,428 MB, in use 2,678 MB, peak 8,045 MB). Free disk: C: 3.49
GB (was 2.14 at 19:12), E: 9.06 GB (was 8.80), D: 10.69 GB.
r21's programs: one python job (pid 26668, `measure.py compare` for m2 J3, 313 MB, from run_chain);
node server.js. No Chrome. One heavy job at a time.

Findings:
- SERIOUS 1 of round 1 is resolved: only 2 r21 PowerShell windows are open now (node server window
  17:21, run_chain window 19:10); the 13 finished windows were closed between 19:13 and 19:18.
- No new finding.

Checked and found fine:
- r21 is cleaning up as it goes: `results/frame3d/` went from 673.8 MB (3,699 files) to 419.1 MB
  (3,704 files); `m1/tuning/` from 274.6 MB to 1.0 MB. Its research file, line 300, says "M1's
  TUNING 3D files were deleted at 19:12 (disk clean-up order)". Only r21's own result folder was
  touched.
- C:: no new folder in `C:\Python313\Lib\site-packages`; nothing over 20 MB new in Temp, .cache or
  pip. D:: nothing under `NEXA-3\web\gl` changed after 16:20.
- No new row in `logs/fetch-log.csv` after 17:11:21. New log this round: `logs/r21-judging-m2.log`
  only.
- Still to delete at the end: `models/triposr/` 1,599.6 MB; `work/chrome-rig/frame3d/` 19.0 MB;
  `work/frame3d-tmp/` 0.3 MB; `work/pylib/` 1.9 MB.

### Round 3, 19:26 to 19:29

Readings (19:26:56): free RAM 4.28 GB; committed 25.78 GB of 30.76 GB. Page file allocated 15,428
MB, in use 2,583 MB. Free disk: C: 3.53 GB, E: 9.03 GB, D: 10.69 GB.
r21's programs: run_chain window (19:10) and the node server window; no python job at that second
(between two m2 judging steps; `logs/r21-judging-m2.log` last line 19:26:03 "[measure] after
faults 59.1 s"). No Chrome. Never two heavy jobs at once.

Findings:
- MINOR 1 of round 1 is fixed: `work/downloads/RECORD.md` got a row at 19:18 for the DINO
  `config.json` in `work/hf-cache/` with its licence (Apache-2.0, from the Hugging Face API
  `cardData.license`).
- MINOR 5 (fetch not logged): the copy the licence was read from,
  `work/pages/huggingface.co/hf-api-facebook-dino-vitb16.json` (3,728 bytes), was created at 19:18:03,
  but `logs/fetch-log.csv` has no row after 17:11:21. So this one public API read did not go through
  `scripts/fetch_page.py` (which logs and checks robots.txt). Public page, no login: low weight.
- MINOR 2 (stale line 193 in already-on-this-pc.md) and MINOR 3 (run_tune.ps1 overwrites its log)
  are still open.

Checked and found fine: C: site-packages, Temp, .cache, pip: nothing new; D: `NEXA-3\web\gl`
unchanged; no new file in `models/`, `work/downloads/` (other than RECORD.md) or `work/pylib/`;
`results/frame3d/` 444.6 MB (3,738 files); `work/chrome-rig/frame3d/` 15.5 MB.

### Round 4, 19:35 to 19:37

Readings (19:35:45): free RAM 4.28 GB; committed 25.84 GB of 30.76 GB; page file 15,428 MB
allocated, 2,572 MB in use. Free disk: C: 3.52 GB, E: 9.01 GB, D: 10.69 GB.
r21's programs: run_chain window, node server window, one python job (pid 40936, `measure.py compare`
on m2 J4, 309 MB, started 19:33:35). No Chrome at that second (`logs/frame3d-server.log` was written
at 19:29:15, so a headless render ran between rounds, with its profile in `work/chrome-rig/frame3d/`).

Findings: none new. MINOR 2, 3 and 5 still open.

Checked and found fine: one heavy job at a time; C: site-packages, Temp, .cache, pip: nothing new;
D: `NEXA-3\web\gl` unchanged; nothing new in `models/`, `work/downloads/`, `work/pylib/`; no new
fetch-log row; `results/frame3d/` 469.1 MB (3,785 files), `work/chrome-rig/frame3d/` 19.7 MB.

### Round 5, 19:46 to 19:52

Readings (19:46:25): free RAM 4.16 GB; committed 25.67 GB of 30.76 GB; page file 15,428 MB
allocated (unchanged), 2,318 MB in use. Free disk: C: 2.60 GB (was 3.52 at 19:35:45), E: 8.97 GB,
D: 10.69 GB. 19:50:35: C: 2.596 GB, steady.
r21's programs: run_chain window (now on m2b: `logs/r21-judging-m2b.log`; m2 ended 19:37:57 by
`logs/r21-chain.log`), node server window, one python job (pid 46592, `measure.py compare`, 295 MB).
No Chrome. One heavy job at a time.

Findings:
- MINOR 6 (machine, not r21 as far as checked): C: lost 0.92 GB between 19:35:45 and 19:46:19, then
  held at 2.60 GB. Not the page file (allocation unchanged at 15,428 MB). Not r21 as far as the light
  checks go: every r21 run script sets TEMP and TMP to `work/frame3d-tmp/` (grep of
  `scripts/frame3d/*.ps1`: evaluate, get-triposr, remeasure, remeasure_all, run_floors, run_judging,
  run_m3, run_tune); C: Temp has 2 files written since 19:35 (both 0 MB, the VS Code Python language
  server); no new site-packages folder, nothing in .cache or pip. Also nothing big since 19:30 in
  `C:\Windows\SoftwareDistribution\Download` (2,549 MB, 0 new files), `C:\Windows\Logs`, WER, Edge's
  cache, `AppData\Roaming\Code` (3.2 MB new), `C:\ProgramData\Lenovo` (0.9 MB new). A WinGet temp
  folder was written at 19:44:59: its log shows a COM call by explorer.exe (a manifest search, no
  install), so Windows itself, not r21. Windows servicing (TiWorker since 13:02, TrustedInstaller)
  and System Volume Information were NOT checked: cause not found by me.
- Own conduct: my scan of C: folders for this finding ran 3 minutes (it reached `C:\Windows\WinSxS\Temp`,
  which is not light work); I stopped my own command at about 19:50. Future rounds keep to the bounded
  checks above.

Checked and found fine: one heavy job at a time; C: site-packages, Temp, .cache, pip: nothing new from
r21; D: `NEXA-3\web\gl` unchanged; nothing new in `models/`, `work/downloads/`, `work/pylib/`; no new
fetch-log row. Goal: the research file now has section S, "Summary for the owner, per subtopic"
(S.1 to S.6, the six subtopics), and plans sections W, N and C (disk clean-up). On topic, synthetic
renders only.

### Round 6, 20:01 to 20:03

Readings (20:01:38): free RAM 4.01 GB; committed 24.94 GB of 30.76 GB; page file 15,428 MB
allocated, 2,245 MB in use. Free disk: C: 2.58 GB (steady since 19:46), E: 8.93 GB, D: 10.69 GB.
r21's programs: run_chain window (m2b judging), node server window, node `render.js` (pid 22956,
started 20:01:15, job `eval_m2b_judging_backlit_degraded_J2.json` in `work/frame3d-tmp/jobs/`). No
python job and no Chrome at that second. One heavy job at a time.

Findings:
- MINOR 5 is fixed: at 19:53 r21 added by hand to `logs/fetch-log.csv` the 19:18 curl.exe read of the
  DINO licence page, and also three earlier curl.exe reads it had not logged (GitHub API listings of
  SunglassesKhronos at 17:13 and 17:13:30, TripoSR's file tree at 18:02), each marked "curl.exe by r21
  (not fetch_page.py; row added by hand at 19:53; time approximate)". All public, no login, no token.
- MINOR 2 and 3 still open; MINOR 6 (C: drop of 19:35 to 19:46) has not come back: C: has held at about
  2.58 to 2.60 GB for 15 minutes.

Checked and found fine: C: site-packages, Temp, .cache, pip: nothing new; D: `NEXA-3\web\gl`
unchanged; nothing new in `models/`, `work/downloads/`, `work/pylib/`; `results/frame3d/` 544.2 MB
(3,892 files), `work/chrome-rig/frame3d/` 21.4 MB.

### Round 7, 20:14 to 20:17

Readings (20:14:18): free RAM 3.75 GB; committed 25.01 GB of 30.76 GB (26.23 at 20:14:13 in the
waiter); page file 15,428 MB allocated, 2,255 MB in use. Free disk: C: 2.57 GB, E: 8.85 GB, D: 10.69 GB.
r21's programs: node server window; a new chain window `run_chain2.ps1` (pid 37192, 20:12:29); node
`render.js` (pid 26312, job `eval_m5_judging_clean_J1.json`). No python job and no Chrome at that
second. One heavy job at a time.

What changed: r21 replaced its first chain with a second one. `logs/r21-switch.log`: "wait start
20:03:33 / stopped child 29736 python.exe / stopped chain 1048 at 20:12:27 / chain2 started 20:12:29".
The first chain had finished m2 (19:10 to 19:37) and m2b (19:37 to 20:12) and had just started m5.
`run_chain2.ps1` (its header: "20:03 decision, time; degraded added 20:06 at the lead's word") runs, one
after another: m5 on J1 and J2 (clean and degraded), then m4 (TripoSR) on all frames and conditions,
then a re-measure. The processes r21 stopped were its own (pids 29736 and 1048, both r21's). Serial;
uses the same memory gate in `run_judging.ps1`.

Clean-up preparation: `scripts/frame3d/cleanup_list.ps1` (20:13) LISTS, without deleting, into
`logs/r21-cleanup-list.txt`: `work/frame3d-tmp`, `work/chrome-rig/frame3d`,
`results/frame3d/renders_degraded`, `models/triposr/model.ckpt`, `work/downloads/triposr-code`,
`work/pylib`, `work/hf-cache`, the ring and ring_backlit input pictures of the 7 frames, and the
tuning GLBs. All of them are r21's own files: list first, delete in a second step, as the owner's
order says. Not in its list (to check at the end): `scripts/frame3d/__pycache__` (about 0.1 MB).

Findings: none new. MINOR 2 and 3 still open.

Checked and found fine: C: site-packages, Temp, .cache, pip: nothing new; D: `NEXA-3\web\gl`
unchanged; nothing new in `models/`, `work/downloads/`, `work/pylib/`; no new fetch-log row;
`results/frame3d/` 624.0 MB (3,942 files), `work/chrome-rig/frame3d/` 22.1 MB.

### Round 8, 20:27 to 20:29

Readings (20:27:15): free RAM 4.00 GB; committed 26.00 GB of 30.76 GB; page file 15,428 MB
allocated, 2,712 MB in use. Free disk: C: 2.56 GB, E: 8.79 GB, D: 10.69 GB.
r21's programs: chain2 window, node server window, one python job (pid 47132, `measure.py compare` for
m4 J1, 283 MB). No Chrome at that second. `logs/r21-chain2.log`: m5 ran 20:12:29 to 20:23:30; m4
(TripoSR, the heaviest job) started 20:23:30. `logs/r21-judging-m4.log`: "20:23:34 gate m4 J1 clean
committed 24.97 GB, C free 2.54 GB, free RAM 3.82 GB"; "20:26:07 m4 J1 clean exit 0 wall_seconds
153.8". The gate is checked before each M4 job, one at a time.

Findings: none new. MINOR 2 and 3 still open.

Checked and found fine: C: site-packages, Temp, .cache, pip: nothing new; D: `NEXA-3\web\gl`
unchanged; nothing new in `models/`, `work/downloads/`, `work/pylib/`; no new fetch-log row;
`results/frame3d/` 686.2 MB (4,004 files), `work/chrome-rig/frame3d/` 22.6 MB.

### Round 9, 20:40 to 20:41

Readings (20:40:02): free RAM 4.09 GB; committed 26.06 GB of 30.76 GB; page file 15,428 MB
allocated, 2,741 MB in use. Free disk: C: 2.56 GB, E: 8.78 GB, D: 10.69 GB.
r21's programs: chain2 window, node server window, one python job (pid 47968, `measure.py compare`
for m4 J3, 283 MB). No Chrome. M4 judging, one job at a time (`logs/r21-judging-m4.log`): J1 clean
20:23:34 to 20:26:07 (153.8 s), J2 clean 20:30:25 to 20:32:43 (138.3 s), J3 clean 20:35:59 to 20:38:30
(151 s); gate readings before each job: committed 24.77 to 24.97 GB, C: 2.54 GB free. At about 5 minutes
per frame and condition, the 14 M4 jobs end at about 21:35 (my estimate), then the re-measure.

Findings: none new. MINOR 2 and 3 still open.

Checked and found fine: C: site-packages, Temp, .cache, pip: nothing new; D: `NEXA-3\web\gl`
unchanged; nothing new in `models/`, `work/downloads/`, `work/pylib/`; no new fetch-log row;
`results/frame3d/` 688.9 MB (4,039 files), `work/chrome-rig/frame3d/` 22.9 MB.

### Round 10, 20:54 to 20:56

Readings (20:54:53): free RAM 4.06 GB; committed 26.11 GB of 30.76 GB; page file 15,428 MB
allocated, 2,743 MB in use. Free disk: C: 2.52 GB, E: 8.78 GB, D: 10.69 GB.
r21's programs: chain2 window, node server window, one python job (pid 18356, `measure.py compare`
for m4 J1 degraded, 317 MB). No Chrome. M4 judging so far: J1, J2, J3, J4 clean and J1 degraded, each
exit 0 in 135 to 154 s, gate readings committed 24.77 to 24.97 GB, C: 2.53 to 2.55 GB.
Correction to my round 9 estimate: the judging frames are J1 to J4 only (T1 to T3 are the tuning
frames), so M4 has 8 jobs, not 14; at about 6 to 7 minutes each including measuring, M4 should end
at about 21:10, then the re-measure.

Findings: none new. MINOR 2 and 3 still open.

Checked and found fine: one heavy job at a time; C: site-packages, Temp, .cache, pip: nothing new; D:
`NEXA-3\web\gl` unchanged; nothing new in `models/`, `work/downloads/`, `work/pylib/`; no new
fetch-log row; `results/frame3d/` 693.0 MB (4,073 files), `work/chrome-rig/frame3d/` 23.2 MB.

### Round 11, 21:09 to 21:12

Readings (21:09:29): free RAM 4.13 GB; committed 24.90 GB of 30.76 GB; page file 15,428 MB
allocated, 2,656 MB in use. Free disk: C: 2.53 GB, E: 8.77 GB, D: 10.69 GB.
r21's programs: node server window; a third chain window `run_chain3.ps1` (pid 25124, 20:59:41); one
python job (pid 43360, `measure.py compare`, 191 MB, part of the v2 re-measure). The chain2 window
(37192) is gone. No Chrome.

What changed: chain 2 was stopped during the evaluation of M4 J2 degraded; `run_chain3.ps1` (header:
"third chain, under the lead's 20:58 memory gate") sets TEMP and TMP to `work/frame3d-tmp`, waits until
committed memory is at least 2 GB under the limit, then evaluated M4 J2 degraded (20:59:47, committed
24.91 GB), ran M4 J3 and J4 degraded (gate lines "open: True", committed 24.81 and 24.88 of 30.76 GB),
and at 21:08:14 started `remeasure_all.ps1` (log `logs/r21-remeasure-all-v2.log`). All 8 M4 judging
runs (J1 to J4, clean and degraded) are done; the last ended 21:05:53 and its evaluation 21:08:14.

Watch item (not a breach yet): the owner's order is to delete the 1.6 GB `models/triposr/model.ckpt`
after M4 is measured. M4 is measured (21:08:14); the file is still there at 21:09 (1,599.6 MB in
`models/`). r21's status line says clean-up (C) comes after the re-measure, which does not need the
model. To check at the end.

Findings: none new. MINOR 2 and 3 still open.

Checked and found fine: one heavy job at a time; C: site-packages, Temp, .cache, pip: nothing new from
r21 (a new `Temp\Outlook Logging` folder at 20:56 is the owner's Outlook); D: `NEXA-3\web\gl` unchanged;
nothing new in `models/`, `work/downloads/`, `work/pylib/`; no new fetch-log row; `results/frame3d/`
700.1 MB (4,150 files), `work/chrome-rig/frame3d/` 23.8 MB. Goal: status lists M1, M2, M2b, M3, M4,
M5 and the six-subtopic summary; on topic.

### Round 12, 21:20 to 21:22

Readings (21:20:07): free RAM 3.85 GB; committed 25.89 GB of 30.76 GB; page file 15,428 MB
allocated, 2,642 MB in use. Free disk: C: 2.53 GB, E: 8.77 GB, D: 10.69 GB.
r21's programs: chain3 window (v2 re-measure, `logs/r21-remeasure-all-v2.log`, last "21:19:36 tuning
...m4\tuning\base\clean\T1.glb v2 done"), node server window, one python job (pid 4244, `measure.py
compare` T1, 285 MB). No Chrome.

Clean-up list made (step 1 of 2, nothing deleted yet): `logs/r21-cleanup-list.txt`, 21:17:03, 37 items,
TOTAL 2,025,449,932 bytes (1,931.6 MB): `models/triposr/model.ckpt` 1,677,246,742 bytes;
`results/frame3d/renders_degraded` 86,826,072; the 14 ring and ring_backlit picture folders of T1 to T3
and J1 to J4; 16 tuning GLBs; `work/chrome-rig/frame3d` 25,004,249; `work/pylib` 2,037,758;
`work/downloads/triposr-code` 201,408; `work/frame3d-tmp` 359,137; `work/hf-cache` 689. Every item
is r21's own. (The file prints numbers in Indian digit grouping, e.g. "1,67,72,46,742".)

Findings: none new. MINOR 2 and 3 still open. model.ckpt still on disk (watch item from round 11).

Checked and found fine: one heavy job at a time; C: site-packages, Temp, .cache, pip: nothing new from
r21; D: `NEXA-3\web\gl` unchanged; nothing new in `models/`, `work/downloads/`, `work/pylib/`; no new
fetch-log row; `results/frame3d/` 700.3 MB (4,180 files).

### Round 13 (final), 21:24 to 21:28: r21's "Status: FINISHED 21:24" and its clean-up checked against the disk

r21's Status line (read 21:24:27): "FINISHED 21:24 (clock read 21:24:02) ... clean-up done (section C)".
Readings (21:26:40): committed 24.65 GB of 30.76 GB; free disk C: 2.529 GB, E: 10.682 GB, D: 10.69 GB.

Section C of `docs/research/r21-frame-to-3d.md` against the disk:
- E: free before and after: r21 says 8.769 GB at 21:22:49 and 10.681 GB at 21:23:11, "1,957.0 MB freed
  by the disk's own count". Mine: 8.77 GB at 21:20:07, 10.68 GB at 21:24:32, 10.682 GB at 21:26:40;
  (10.681 - 8.769) x 1024 = 1,958 MB. MATCHES.
- List `logs/r21-cleanup-list.txt` (remade 21:22:48): 39 items, "TOTAL 2,04,60,04,192 bytes (1,951.2 MB)".
  MATCHES r21's "39 items, 1,951.2 MB listed".
- model.ckpt: GONE. `models/triposr/` holds only `config.yaml` (987 B) and `README.md` (2,488 B), 3,475
  B in all; r21 says 3.5 KB. MATCHES. The deletion and the re-download URL
  (https://huggingface.co/stabilityai/TripoSR/resolve/main/model.ckpt) are written in
  `memory/already-on-this-pc.md` line 215 and `work/downloads/RECORD.md` line 49.
- `work/frame3d-tmp`: GONE. Also gone: `work/pylib`, `work/hf-cache`, `work/chrome-rig/frame3d`,
  `work/downloads/triposr-code`, `work/pip-cache`.
- Kept: `results/frame3d/` 375.0 MB in 1,032 files (r21 says 375.0 MB: MATCHES);
  `work/downloads/sunglasses-khronos/` 378.6 KB (r21: 0.4 MB); r21 logs: 26 files, 0.19 MB (r21: "26
  r21 logs, 0.19 MB": MATCHES).
- r21's programs: no python, node, Chrome or PowerShell window of r21 is left; nothing listens on port
  8793 (the node server was stopped 21:23:03, as r21 says).
- MINOR 2 is fixed: r21 added a correction line (line 214 of `memory/already-on-this-pc.md`, 19:18)
  explaining that the old line 193 was true when written.

Findings:

SERIOUS 2 (programs left running after FINISHED): 5 background wait loops on r21's logs are still
running at 21:26, each a pair of bash.exe processes started by the Claude Code process (claude.exe pid
20936). None of them can ever end:
- pid 9816 (18:16:34) `until grep -q "^done" logs/r21-tune-m2-smooth12.log; do sleep 5; done`
- pid 24916 (18:30:05) the same on `logs/r21-tune-m2-k3.log`
- pid 20560 (18:54:52) the same on `logs/r21-remeasure-m1.log` (sleep 3)
- pids 44748 (20:52:42) and 44488 (20:55:45) `until grep -a -q "end m4" logs/r21-chain2.log; do sleep 15; done`
Why they never end: the three tune and remeasure logs are UTF-16LE (written by PowerShell 5.1's
Tee-Object; checked by their first bytes FF FE), so Git Bash's grep never sees "done" although the
line is there (PowerShell finds "done 2026-12-12 18:27:42", "done ... 18:39:04", "done ... 18:56:17");
and `r21-chain2.log` never got "end m4" because chain 2 was stopped (M4 ended in chain 3). Cost is
small (all 19 bash, sleep, grep and tail processes together hold 83 MB private memory, and each loop
runs grep every 3 to 15 s), but it breaks the owner's order "stop its own programs at the end", and
r21's section C says all its programs were stopped. Who started them is not proven: they wait on
r21's own logs at the times r21 ran those jobs, so most likely r21; the two "end m4" loops (20:52,
20:55) could also be the lead's. Sent to the lead at 21:28. Not stopped by me.

MINOR 7 (not r21): `tail.exe` pid 8824, started 2026-12-11 14:51:49, still runs `tail -n 0 -f
logs/proto-tests-v3-speed-20261211-144933.log`: a leftover of the prototype v3 tests of 11 December.

MINOR 8 (left over, small): `scripts/frame3d/__pycache__` (7 files, 133.6 KB) is not in r21's list;
Python makes it again. r21 counts it inside "the scripts (1.1 MB)".

MINOR 9 (wording): section C says C: fell because "C: holds Windows' page file, which grew under
memory pressure". The page file did grow (the lead's note: 17 GB at 18:59), but C:'s drop of 0.92 GB
between 19:35:45 and 19:46:19 (my round 5) came with the page file's allocation unchanged at 15,428
MB, so the page file is not the whole story. "nothing of r21 was written to C:" agrees with every
bounded check I made.

MINOR 3 stays as written (the 18:58 m4 "printed" log was overwritten by the 19:02 run; `run_tune.ps1`
line 7 has no -Append).
