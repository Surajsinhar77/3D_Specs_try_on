"""Study 17, S6-E (NEW module): tip/pre-bend HEIGHT ratio from the TRUE SIDE view, compared with the three-quarter
taper ratio on the same frames. Rules fixed before the run (research/17-study.md 5b S6-E):
  - frames: bend_iso "measured" set (true side, tip whole, fit sane) of the mirror SET
  - object mask: as bend_iso.py (colour distance > 60 to the border median), flipped as bend_iso recorded
  - width at a centre point = 2 x distance transform (perpendicular to the band, any direction), sampled at
    bend_iso's smoothed centre line (centre_px, oriented photo)
  - windows as taper.py: pre-bend = the 15 % of centre points just before the bend; tip = the last 10 %
    (bend = the centre point nearest bend_iso's axis intersection bend_px)
  - side ratio = median(tip widths) / median(pre-bend widths); in a true side view this is a HEIGHT ratio
    (both temples overlap; the far-temple strip is included in both windows)
  - tip height estimate = side ratio x single-arm height (s4_side_values.json; single-arm measured at 40-55 %)
Label: PHOTO-DERIVED ESTIMATE (no truth for the tip). Usage: python s6e_side_tip.py SET -> prints, writes
work/17-study/mirror/<SET>/results/17-study/side_tip.json
"""
import json
import pathlib
import statistics as st
import sys

import cv2
import numpy as np

ER = pathlib.Path(__file__).resolve().parents[2]
M = ER / "work/17-study/mirror" / sys.argv[1]
iso = json.loads((M / "results/15-temple/checks/bend_iso/bend_iso.json").read_text(encoding="utf-8"))
sv = json.loads((M / "results/17-study/side_values.json").read_text(encoding="utf-8"))
tap = json.loads((M / "results/16-temple-tip/taper.json").read_text(encoding="utf-8"))["specs"]
out = {}
for b in iso:
    pid = str(b["product_id"]); s = sv.get(pid, {})
    if s.get("status") != "measured":
        continue
    t = b["temples"]["single"]
    img = cv2.imread(b["photo"])
    if b["flipped"]:
        img = img[:, ::-1].copy()
    bg = np.median(np.concatenate([img[0], img[-1], img[:, 0], img[:, -1]]), axis=0)
    obj = (np.linalg.norm(img.astype(float) - bg, axis=2) > 60).astype(np.uint8)
    # Amendment 2026-12-16 (before the rerun; applied to every frame): printed text on the arm leaves holes in the
    # mask, and the distance transform then measured the distance to a letter (SEEN on 4481021: the pre-bend window
    # lay on "53[]17 140"; pre-bend width 2 px against band 66 px). Enclosed holes are filled first (flood fill
    # from the border); bend_iso.py is not affected (its run finder bridges gaps <= 8 px; band_px = outer extent
    # on all 24 measured Zenni frames, checked with work/17-study/probe_band.py).
    # (second amendment, same day: the fill started at pixel (0,0), which is object on photos where the frame touches
    # that corner; then the whole background counted as a hole (pre-bend width ~1500 px on 9 frames). Fix: pad with
    # a 1-px empty border, fill from the padding, remove the padding.)
    pad = np.pad(obj, 1); ff = pad.copy()
    cv2.floodFill(ff, np.zeros((pad.shape[0] + 2, pad.shape[1] + 2), np.uint8), (0, 0), 1)
    obj = obj | (ff[1:-1, 1:-1] == 0).astype(np.uint8)
    dt = cv2.distanceTransform(obj, cv2.DIST_L2, 5)
    C = np.array(t["centre_px"]); n = len(C)
    k = int(np.argmin(np.hypot(C[:, 0] - t["bend_px"][0], C[:, 1] - t["bend_px"][1])))
    w = np.array([2 * dt[int(round(y)), int(round(x))] for x, y in C])
    pre = w[max(0, k - int(0.15 * n)):k]; tip = w[int(0.90 * n):]
    if len(pre) < 5 or len(tip) < 5:
        out[pid] = {"spec": b["spec"], "status": "windows too short"}; continue
    ratio = float(np.median(tip) / np.median(pre))
    q = tap.get(b["spec"], {}).get("taper_ratio")
    out[pid] = {"spec": b["spec"], "side_ratio": round(ratio, 3), "q3_taper_ratio": q,
                "single_arm_mm": s.get("single_arm_mm"),
                "tip_height_est_mm": round(ratio * s["single_arm_mm"], 2) if s.get("single_arm_mm") else None,
                # Amendment 2026-12-16 (after seeing that pre-bend width differs from the 40-55 % band, e.g. 53 vs
                # 137 px on 123921: arms narrow along their length, so the pre-set rule's assumption fails): DIRECT
                # estimate = tip width px x the side view's own mm/px (seller L / arm path px) x (1 - strip share);
                # the far-temple strip share measured at 40-55 % is assumed to hold at the tip (unverified).
                "tip_direct_mm": round(float(np.median(tip)) * s["mm_per_px"] * (1 - s["strip_share"]), 2)
                if s.get("strip_share") is not None else None,
                "pre_bend_direct_mm": round(float(np.median(pre)) * s["mm_per_px"] * (1 - s["strip_share"]), 2)
                if s.get("strip_share") is not None else None,
                "pre_px": round(float(np.median(pre)), 1), "tip_px": round(float(np.median(tip)), 1),
                "bend_index_fraction": round(k / n, 3)}
(M / "results/17-study/side_tip.json").write_text(json.dumps(out, indent=1), encoding="utf-8")
ok = [v for v in out.values() if "side_ratio" in v]
sr = [v["side_ratio"] for v in ok]
both = [(v["side_ratio"], v["q3_taper_ratio"]) for v in ok if v["q3_taper_ratio"] is not None]
print(f"{sys.argv[1]}: measured {len(out)}, side ratio n {len(sr)} median {st.median(sr):.3f} "
      f"min {min(sr):.3f} max {max(sr):.3f}")
if len(both) >= 3:
    a, c = np.array(both).T
    print(f"  with three-quarter ratio: n {len(both)} | corr {np.corrcoef(a, c)[0, 1]:.2f} | median side {np.median(a):.3f} "
          f"vs median 3/4 {np.median(c):.3f} | median |diff| {np.median(np.abs(a - c)):.3f}")
th = [v["tip_height_est_mm"] for v in ok if v["tip_height_est_mm"]]
if th:
    print(f"  tip height estimate mm (pre-set rule): n {len(th)} median {st.median(th):.2f} min {min(th):.2f} max {max(th):.2f}")
td = [v["tip_direct_mm"] for v in ok if v.get("tip_direct_mm")]
if td:
    q = st.quantiles(td, n=10)
    print(f"  tip height DIRECT mm: n {len(td)} median {st.median(td):.2f} p10 {q[0]:.2f} p90 {q[-1]:.2f} "
          f"min {min(td):.2f} max {max(td):.2f}")
