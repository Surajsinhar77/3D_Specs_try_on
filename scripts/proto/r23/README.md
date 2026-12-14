# scripts/proto/r23: agent r23's test tools (2026-12-13)

Two browser timing tests of the shop page with the try-on prototype: the 0.1 s shop-page stop
(test 1, D7's deep look) and the start-up over a simulated slow network (test 2). Write-up and
results: `docs/research/r23-page-stop-and-slow-network.md`. Numbers: `results/proto/r23/`.

Everything here is a COPY of r19's and r20's tools with additions; their own files
(`scripts/proto/gesture-tryon/`, `scripts/proto/*.js|py|ps1`) are not changed.

- `page/`: copy of `scripts/proto/gesture-tryon/` (shop page and try-on). New address options,
  all off by default: `nohand=1` (no hand tracker), `warmlate=1` (face warm-up after the click,
  while the camera starts), `pipe=1` (with `trackworker=1`: two pictures in flight to the worker),
  `frame=1` (r22's `results/realframe/build_v8/frame.glb` drawn instead of the code-made frame).
- `serve-r23.js`: copy of `scripts/proto/serve.js`. Port 8793. `/app/` = the original page,
  `/r23/` = the copy. `--compress`: files sent compressed as a web host would (brotli if the
  browser offers it, else gzip; only if it saves 5% or more; made once at start). `/__sent`: the
  server's count of bytes sent. Saves go to `results/proto/r23/`. Log `logs/r23-server.log`.
- `run-r23-test.js`: one run (copy of `run-preload-test.js`); adds `page=`, `net=slow4g|fast4g`
  (Chrome DevTools' preset numbers, set with `Network.emulateNetworkConditions`), `clickFrom=nav`,
  `shot=1`. Log `logs/r23-run-<RUN>.log`.
- `run-r23-batch.ps1`: a list of runs in a visible window (copy of `run-preload-batch.ps1`) with
  the memory gate of the brief before each run. Log `logs/r23-batch-<list>-<time>.log`.
- `analyze_r23.py`: one run's numbers -> `results/proto/r23/<RUN>/summary.json`.
- `judge_r23.py --test 1|2 LIST...`: every run against the limits of the write-up's section 1.5
  -> `results/proto/r23/judged-t<N>-<lists>.json`.
- `lists/`: `t1-smoke.txt`, `t1-judged.txt`, `t2-smoke.txt`, `t2-judged.txt`.

To repeat a test (from the project folder):
1. `node scripts\proto\r23\serve-r23.js` (test 1) or `node scripts\proto\r23\serve-r23.js --compress` (test 2)
2. `powershell -NoProfile -ExecutionPolicy Bypass -File scripts\proto\r23\run-r23-batch.ps1 -List scripts\proto\r23\lists\t1-judged.txt`
3. `C:\Python313\python.exe scripts\proto\r23\judge_r23.py --test 1 scripts\proto\r23\lists\t1-judged.txt`

Needs (already on this PC, read only): Chrome, Node 22, Python 3.13, the rig video
`results/rig/videos/head-still-front/`, MediaPipe tasks-vision 1.3.0 in `work/downloads/`, the face
model in `work/downloads/face-landmarker/`, three.js r160 and its glTF reader in
`D:\personal project\NEXA-3\web\gl\` (read only).
