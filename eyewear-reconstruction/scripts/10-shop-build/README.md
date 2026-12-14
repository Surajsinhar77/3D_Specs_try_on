# scripts/10-shop-build: item 10, 3D models from shop photos, error against the listed sizes

Research file: `research/10-shop-build.md` (protocol in section P). Results: `results/10-shop-build/`.
Log: `logs/10-shop-build.log`. Python: `C:\Python313\python.exe` WITHOUT `-I`; set TEMP and TMP to
`work\10-tmp` first. Shop photos are INTERNAL R&D ONLY: overlays stay in `results/`, never in a document.

Reused unchanged from r21 (`try-ON/scripts/frame3d/`): `measure.py` (A, B, DBL, front width, L15),
`meshkit.py` (tubes, boxes, orientation), `glb_io.py` (GLB writer and reader).

- `split.py OUT.json`: the fixed split (seed 20261214; 6 tuning, 13 test).
- `shopio.py`: the only door to the data; `scale_input(fid, variant)` gives the build ONE listed number
  (F: total front width; C: A + DBL). `listed()` is used only by `judge.py`.
- `build.py FRAME VARIANT OUT_DIR`: front + side photo -> GLB (metres, item 8 axes, named parts, labels
  and anchors in node extras) + `_build.json` + `_trace.npy`.
- `judge.py FRAME VARIANT OUT_DIR`: measure.py dims on the GLB, errors against the listed sizes (groove
  allowance 0.5 mm per side, JUDGEMENT), overlay picture.
- `run_set.py tuning|test F|C OUT_DIR`: build + judge every frame of a set; failures recorded.
- `summarize.py OUT_DIR SET VARIANT`: medians, worst, counts within 0.5 / 1 / 2 mm (out of the whole set).
- `blocks.py TEST_DIR OUT.txt`: per-frame text blocks for the research file.
- `prepare_three.ps1` then `node load_check.mjs DIR OUT.json`: load every GLB with three.js r160.
- `contact.py VIEW OUT.png`, `sheet.py OUT.png IN...`: pictures for looking only (scratch).
- Frozen code: SHA-256 in `results/10-shop-build/freeze_sha256.txt` (23:09:44). `blocks.py` and
  `sheet.py` were written after the freeze; they only print and arrange results.
