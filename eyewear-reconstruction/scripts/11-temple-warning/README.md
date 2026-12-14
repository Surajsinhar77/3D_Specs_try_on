# scripts/11-temple-warning: item 11, temple perspective and the self-check warning

Research file: `research/11-temple-warning.md` (protocol in P, development in D). Results:
`results/11-temple-warning/`. Logs: `logs/11-*.log`. Python: `C:\Python313\python.exe` WITHOUT `-I` for
the build scripts (with `-I` for the item 6b collection scripts); set TEMP and TMP to `work\11-tmp` first.
Shop photos are INTERNAL R&D ONLY: overlays stay in `results/`, never in a document.

Reused unchanged: item 10's `build.py`, `judge.py`, `shopio.py` (imported from `scripts/10-shop-build/`),
r21's `measure.py`, `meshkit.py`, `glb_io.py`; item 6b's `ebd_products.py`, `ebd_collect.py`,
`dl_images.py`, `contact_sheet.py`, `imginfo.py`.

Fresh test set (step 1):
- `fresh_pages.txt`, `render_pages.ps1 LIST LOG`: render product pages (project fetcher, headless Chrome).
- `fresh_list.txt`, `fresh_collect.ps1 LIST JOB`: draft records + download job (item 6b's ebd_collect.py).
- `download_fresh.ps1 JOB LOG`: photos with item 6b's dl_images.py (robots, 4 s apart, logged).
- `fresh_views.py OUT`, `finalize_fresh.py META DIR VIEWS HH:MM:SS` (item 6b's finalize.py, date changed).
- `record_fresh.py OUT.json`: names + SHA-256 of every fresh file with the clock time.

Method (step 2):
- `sidecam.py`: far-temple tracer, run heights (item 10's near tracer reused).
- `posefit.py`: pinhole side camera; fits tried in D1 to D6; frozen: `fit2` (front ring point cloud IoU +
  mirror-twin temple tips) with `RingCloud`, `wrapped`; `iso_length`.
- `build11.py FRAME VARIANT OUT`: item 10's build with the perspective temple (wraps item 10's side analysis).
- `judge11.py FRAME VARIANT OUT`: item 10's judge + U95 + warning rules (i) to (vi); class written into the GLB.
- `side_overlay.py FRAME VARIANT OUT`: side photo with the fitted camera (looking only).
- `run11.py fresh|dev OUT LOG [frames, dev only]`: the whole set, both variants, one log line per frame.
- `summarize11.py OUT SET`: errors, counts, honesty numbers.
- `prepare_three11.ps1`, then `node load_check11.mjs DIR OUT.json`: three.js r160 load check (copies of
  item 10's, scratch path changed).
- Development only (old frames): `diag_dev.py`, `diag_holes.py`, `dev_batch.py`, `show_build.py`.
- Frozen code: SHA-256 in `results/11-temple-warning/freeze_sha256.txt`.
