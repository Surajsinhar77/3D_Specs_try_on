# scripts/frame3d: r21, turning an eyeglass frame into a 3D model (controlled test)

Research file: `docs/research/r21-frame-to-3d.md`. Results: `results/frame3d/`. All Python runs
with `C:\Python313\python.exe` WITHOUT `-I`; set TEMP and TMP to `work\frame3d-tmp` first.

## Test set and pictures
- `gt_frames.py [ID ...]`: makes the true frames T1, T2, T3 (tuning) and J1, J2, J3 (judging) in code
  -> `results/frame3d/gt/<ID>/<ID>.glb` + `truth.json`. Methods must never read these.
- `meshkit.py`: mesh helpers (rings, tubes, boxes, ellipsoids, orientation, mesh faults).
- `glb_io.py`: minimal glTF binary reader / writer (numpy only). `inspect_glb.py FILE.glb`: what a GLB holds.
- `cameras.py`: the studio cameras (product, ring, held-out views) -> `results/frame3d/cameras.json`.
- `server.js [8793]`: local web server (renders, saves PNGs under results/frame3d). Start it first:
  `node scripts\frame3d\server.js 8793` (in its own window).
- `web/render.html` + `render.js JOBS.json`: renders photos, masks and clean plates in headless Chrome
  with three.js r160 (copied from `D:\personal project\NEXA-3\web\gl\`, MIT; files in `web/vendor`, `web/utils`).
- `make_jobs.py capture|eval NAME GLB_URL`, `job_subset.py`, `merge_jobs.py`: job files.
- `degrade.py ID ...`: the "degraded" input pictures (noise, blur, exposure, colour cast, JPEG 80).
- `capture_io.py`: the only door a method uses to read inputs (photos, plates, cameras, product facts).

## Methods (each: `python <script> ID clean|degraded OUT_DIR` -> OUT_DIR/ID.glb + ID_<m>.json)
- `m1_parametric.py`: M1, 3 product photos + printed size -> parametric frame. Frozen 18:01.
- `m2_visual_hull.py`: M2, visual hull from 49 turntable photos.
- `m3_features.py` + `m3_eval.py`: M3 (partial), SIFT features + triangulation with known cameras (points only).
- `m4_triposr.py`: M4, TripoSR single-image AI model (MIT) on CPU; needs `models/triposr/`,
  `work/downloads/triposr-code/`, `work/pylib/` (omegaconf, einops) and transformers from
  `E:\personal_project_2.o\baby_ai\.venv` (read only).
- `m5_hull_lenses.py`: M5, M2's hull plus lenses fitted into the hull's own openings.
- `m2b_backlit.py`: M2b, visual hull from a backlit turntable capture (conditions `backlit` /
  `backlit_degraded`; pictures made by `make_jobs.py backlit ID GLB_URL` and `degrade.py` with
  `DEGRADE_SET=ring_backlit`), lens = "all" hull minus "dark frame" hull.

## Runners (each writes a log in `logs/`; start with Start-Process, without -NoExit)
- `run_chain.ps1`: judging of M2, M2b, M5, M4 one after another (calls `run_judging.ps1`, which has a
  memory gate: committed memory <= 29 GB and C: >= 1.2 GB free before every run).
- `run_m3.ps1`: M3 on all judging frames. `run_floors.ps1`: true model against itself (v1, superseded).
- `remeasure.ps1`: M1 judging re-measured after the far-point change (v1). `remeasure_all.ps1`: every
  file measured again with measure.py v2 into `_v2` files (floors with true labels on both sides).
- `compare_methods.py`: cross-method overview from the `summary_v2.json` files. `final_sheet.ps1`: one
  picture per judging frame with the true model and every method (held-out views V1, V2).

## Measuring
- `measure.py dims FILE.glb --labels gt|j4|recon` and `measure.py compare TRUE.glb LABELS RECON.glb OUT.json`:
  geometry (Chamfer, H95, Hausdorff, F-scores after a rigid fit, no scaling), dimensions (A, B, DBL,
  front width, temple L15, rim thickness, front depth, overall depth), components (coverage), mesh faults.
- `eval_visual.py TRUE_ID RECON_NAME OUT.json`: silhouette IoU and SSIM on the 4 held-out views + sheet PNG.
- `evaluate.ps1 -Id J1 -Glb <path under results\frame3d> -Name <name>`: measure + render + visual + `summarize.py`
  (pass/fail against the limits fixed in the research file, section P.7).
- `tune.py METHOD SCRIPT LABEL PARAMS [FRAMES] [CONDITIONS]` / `run_tune.ps1`: tuning runs (T frames only), logged.
- `run_judging.ps1 -Method m1 -Script m1_parametric.py`: one frozen run per judging frame and condition, timed, evaluated.
- `results_blocks.py METHOD`: plain-text result blocks + `results/frame3d/<METHOD>_judging_summary.csv`.
- `material_check.py`: M1's estimated materials against the true ones.

## Downloads used (recorded in `work/downloads/RECORD.md`)
- `get-triposr.ps1`: TripoSR weights to `models/triposr/`. `get-triposr-code.ps1`: TripoSR code.
- `find-existing-frame3d.ps1`: the rule-23 search before any download.
