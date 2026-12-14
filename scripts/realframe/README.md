# scripts/realframe: r22, a 3D copy of the owner's real glasses from his laptop-camera photos

Research file: `docs/research/r22-real-frame-test.md`. Results: `results/realframe/`. Logs:
`logs/realframe-*.log`. Python: `C:\Python313\python.exe` WITHOUT `-I`; TEMP and TMP in
`work\realframe-tmp`. r21's `scripts/frame3d/meshkit.py` and `glb_io.py` are imported read only.
The owner's photos (`results/frame-capture/...`) are only read.

## Inputs set by eye (recorded, so the runs can be repeated)
- `card_seeds.json`: one point inside the card per card photo (only for the failed automatic finder).
- `card_sides.json`: short segments on clear parts of each card edge.
- `lens_centres_by_eye.json`: rough lens centres on cards #9 and #12 (they only start the rays).
- `build_config_v4.json` "flip": card #9 shows the glasses from the back and upside down.

## Steps, in order
1. `card_detect.py` (FAILED automatic card finder, kept on record) and `card_edges.py SIDES.json OUT`:
   card edges to sub-pixel, corners -> `results/realframe/card/`.
2. `calib_f.py OUT.json EDGES...`: focal length from the card (could not be pinned down).
3. `ref_uncertainty.py OUT.json EDGES_009 EDGES_012`: the size reference's own uncertainty.
4. `card_ref.py`: per-lens ellipse reference (FAILED on card #9, kept on record); its mapping and
   rectifying functions are used by the later steps.
5. `segment.py OUT_DIR PHOTOS...` / `run_segment_all.ps1`: frame, paper, hand masks (FROZEN at 01:26).
6. `build_frame.py` (builds v1 to v3) and `build_frame_v4.py CONFIG OUT` (v4 to v8; v8 with
   `build_config_v4.json` is the kept copy): photo #2's lens shape + card #9's rim points -> GLB.
   `rimpoints.py`: rim points on a card plane and the two-lens fits.
7. `check_card12.py`: the copy against held-out card #12 (size check).
8. `pose_fit.py` (FAILED 5 times on build photos, kept) and `pose_fit2.py GLB TEMPLATE MASKS PHOTOS OUT F N...`:
   the copy's pose in a photo from its lens outlines, then IoU, edge distance, components, sheets.
   `run_fscan.ps1` (focal length on build photo #2), `run_heldout.ps1 -F 600 -Tag NAME` (28 held-out
   photos, visible window), `summarize_heldout.py RUN_DIR OUT.json`.
9. `server_rf.js` + `render_rf.js JOBS.json` (copies of r21's renderer; r21's page served read only):
   renders the GLB in three.js r160 to check that it loads with its materials.
10. `run_logged.ps1 -Name N -Script S.py ARGS`: any step with its log and start / end times.
11. `view.py`: contact sheets and enlarged crops, for looking only.
