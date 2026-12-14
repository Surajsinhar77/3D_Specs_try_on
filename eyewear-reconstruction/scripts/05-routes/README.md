# scripts/05-routes: item 5, two routes run once each, and the segmentation check (A6)

Research file: `research/05-routes.md`. Results: `results/05-routes/`. Logs: `logs/05-*.log`.
Run Python as `C:\Python313\python.exe` WITHOUT `-I`; set TEMP and TMP to `work\05-tmp` first.
Input: `data/omniobject3d-glasses/glasses_002/` (CC BY 4.0). All route results are on computer-made
renders of a real scan, with exact cameras; not real photos.

Reused from r21, unchanged (imported from `try-ON/scripts/frame3d/`): `glb_io.py` (GLB reader and
writer), `measure.py` (all measures), `m2_visual_hull.py` (route A), `meshkit.py`.

Order:
1. `common.py`: paths, the FIXED split (held-out views 3, 7, 11, 15), cameras from transforms.json,
   masks (alpha > 127), projection, peak memory, render frame <-> project axes in metres.
2. `python inspect_data.py`: cameras, alpha, GLB extent, and which axis map fits the renders.
3. `python align_truth.py`: fits the scan to the renders on the 12 build views only; writes
   `results/05-routes/truth_alignment.json` and the truth `truth_mm.glb` (metres, project axes).
4. `python measure_wrap.py RECON.glb OUT.json`: r21's measure.py against the truth, plus the region
   checklist. Floor test: `measure_wrap.py results/05-routes/truth_mm.glb floor_truth_vs_itself.json`.
5. `python route_a_hull.py NAME MISS_K`: route A (r21 M2 visual hull on the 12 build views).
6. `python route_b_parts.py NAME`: route B (part model fitted to the outlines); long: use
   `run_route_b.ps1 -Name NAME` in a visible window (it also runs the judging).
7. `python eval_route.py RECON.glb OUT_DIR`: gates 1, 3, 4, file limits -> `verdict.json`, held-out sheet.
8. `contact_sheet.py`: the 12 build renders on one sheet (to look at the pose).
9. Segmentation (A6): `find_existing_seg.ps1` (rule-23 search), `get_efficientsam.ps1` (download to
   `models/efficientsam/`), `seg_onnx_io.py` (ONNX inputs/outputs), `extract_lerobot_frames.ps1`
   (3 video frames into work), `python seg_check.py` (masks, times, crops in `results/05-routes/seg/`).
