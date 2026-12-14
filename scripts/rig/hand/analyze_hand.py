"""r15: analysis of one run with a hand-over-the-eyes video (recorded by measure.js with
resultsRoot=hand). Run without -I (needs numpy, opencv, scipy):

    C:\\Python313\\python.exe scripts\\rig\\hand\\analyze_hand.py PRODUCT RUN

Reads results/rig/hand/PRODUCT/RUN/run.json and the screen frames in work/hand/PRODUCT/RUN/.
Writes beside run.json: frames.csv (one row per screen), summary.json (per hand event and for
the run: limits (a), (b), (c) of docs/research/r15-test-hand-over-eyes.md section 4), sheet.png
(per event, raw screens above and marked screens below: hand outline green, drawn pixels on the
hand red, drawn pixels off the hand blue, off the hand and outside the glasses' own box yellow).

Method in r15 sections 3 and 4. Uses mtools.find_glasses and analyze_run.find_mapping /
fit_lag unchanged.
"""
import json
import math
import os
import sys

import cv2
import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "measure"))
import mtools as mt  # noqa: E402
import analyze_run as ar  # noqa: E402

ROOT = "hand"
PLACE_TOL = 0.15        # S: a lens within this of its fitted point is "in place"
FLOAT_TOL = 0.25        # S: a lens farther than this from both fitted points is in a wrong place
DRAWN_MIN = 0.01        # S^2 drawn pixels in a screen: below = nothing drawn
FLOAT_AREA = 0.02       # S^2 drawn pixels off the hand and outside the glasses' box = wrong place
OVER_SHARE = 0.10       # limit (b): share of drawn pixels on the hand
EDGE_SRC_PX = 2.0       # hand mask shrunk / grown by this many camera pixels
BEFORE = 45             # frames before the zone-enter frame used to decide "judged"
BACK_LIMIT = 9          # limit (a), frames
FLOAT_AFTER = 9         # limit (c) window ends this many frames after the leave frame
FIT_SKIP_AFTER_GONE = 90  # frames after the hand left the picture not used for the fit
WIN_BEFORE, WIN_AFTER = 60, 120   # event window in shown frames around zone-enter / leave
# Sensitivity check only (added 13:10): R15_FIT_FROM_S=<seconds> learns the placement only from
# screens that late after the click; R15_TAG=<name> writes summary-<name>.json, frames-<name>.csv,
# sheet-<name>.png instead of the normal files. Without them nothing changes.
FIT_FROM_S = float(os.environ["R15_FIT_FROM_S"]) if os.environ.get("R15_FIT_FROM_S") else None
TAG = ("-" + os.environ["R15_TAG"]) if os.environ.get("R15_TAG") else ""


def load(product, run):
    out_dir = os.path.join(mt.PROJECT, "results", "rig", ROOT, product, run)
    with open(os.path.join(out_dir, "run.json"), encoding="utf-8") as f:
        rec = json.load(f)
    frame_dir = os.path.join(mt.PROJECT, rec["frameDir"])
    frames = []
    with open(os.path.join(frame_dir, "..", "frames.jsonl"), encoding="utf-8") as f:
        for line in f:
            if line.strip():
                frames.append(json.loads(line))
    frames.sort(key=lambda r: r["ts"])
    return out_dir, frame_dir, rec, frames


class Masks:
    def __init__(self, video):
        self.dir = os.path.join(mt.VIDEOS, video.name, "masks")
        self.cache = {}

    def get(self, n):
        if n not in self.cache:
            m = cv2.imread(os.path.join(self.dir, f"mask_{n:05d}.png"), cv2.IMREAD_UNCHANGED)
            self.cache[n] = (m[:, :, 3] > 127).astype(np.float32) if m is not None else None
        return self.cache[n]


def hand_split(G, roi, aff, hand):
    """Drawn pixels G (ROI, 0/1) split into on the hand (shrunk mask) and off the hand (outside
    the grown mask). Returns (g_on, g_off, grown mask in ROI, warped mask in ROI)."""
    x0, y0, x1, y1 = roi
    if hand is None:
        z = np.zeros_like(G)
        return 0, int(G.sum()), z, z
    warped = cv2.warpAffine(hand, aff.cv_matrix((x0, y0)), (x1 - x0, y1 - y0), flags=cv2.INTER_LINEAR,
                            borderMode=cv2.BORDER_CONSTANT, borderValue=0) > 0.5
    e = max(1, int(round(EDGE_SRC_PX * aff.scale)))
    k = cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (2 * e + 1, 2 * e + 1))
    w8 = warped.astype(np.uint8)
    shrunk = cv2.erode(w8, k)
    grown = cv2.dilate(w8, k)
    return int((G & shrunk).sum()), int((G & (1 - grown)).sum()), grown, w8


def main():
    if len(sys.argv) < 3:
        print(__doc__)
        return 2
    product, run = sys.argv[1], sys.argv[2]
    out_dir, frame_dir, rec, frames = load(product, run)
    log_path = os.path.join(mt.PROJECT, "logs", f"r15-analyze-{product}-{run}.log")

    def log(line):
        print(line, flush=True)
        with open(log_path, "a", encoding="utf-8") as f:
            f.write(line + "\n")
    log(f"analysing {product}/{run}: {len(frames)} screens; validity {rec.get('validity')}")
    video = mt.Video(rec["config"]["video"])
    with open(os.path.join(mt.VIDEOS, video.name, f"{video.name}-hand-events.json"), encoding="utf-8") as f:
        events = json.load(f)["events"]
    hand_px = np.array([r["hand_px"] for r in video.rows])
    zone_share = np.array([r["hand_zone_share"] for r in video.rows])
    masks = Masks(video)
    click_s = rec["clickAt"] / 1000
    aff, info = ar.find_mapping(frames, frame_dir, video, click_s, log, rec)
    log(f"mapping: {aff.to_json() if aff else None} {info}")
    summary = {"product": product, "run": run, "video": video.name, "validity": rec.get("validity"),
               "window_state": rec.get("windowState"), "mapping": aff.to_json() if aff else None, "mapping_info": info,
               "machine_cpu_percent_median": float(np.median([c[1] for c in rec.get("cpuSamples", [])])) if rec.get("cpuSamples") else None,
               "limits": {"back_frames": BACK_LIMIT, "on_hand_share": OVER_SHARE, "place_tol_S": PLACE_TOL,
                          "float_tol_S": FLOAT_TOL, "float_area_S2": FLOAT_AREA, "drawn_min_S2": DRAWN_MIN}}
    if aff is None:
        summary["verdict"] = "NOT MEASURED: the camera picture was not found on the screen"
        json.dump(summary, open(os.path.join(out_dir, f"summary{TAG}.json"), "w", encoding="utf-8"), indent=1)
        log(summary["verdict"])
        return 1

    def event_of(n):
        for e in events:
            if e["zone_enter_frame"] - WIN_BEFORE <= n <= e["leave_frame"] + WIN_AFTER:
                return e
        return None

    ref = rec.get("reference") or {}
    rect = ref.get("rect")
    ref_added_at = next((e["at"] / 1000 for e in rec["events"] if e["what"] == "reference strip added"), None)
    rows, keep = [], {}
    cache = {}
    for fr in frames:
        if fr["ts"] < click_s - 1.0:
            continue
        img = cv2.imread(os.path.join(frame_dir, fr["file"]))
        if img is None:
            continue
        gray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)
        kx = img.shape[1] / fr["dw"]
        row = {"i": fr["i"], "ts": fr["ts"], "t": round(fr["ts"] - click_s, 4), "n_ref": None, "n_prod": None, "present": 0,
               "lenses": 0, "r_x": None, "r_y": None, "l_x": None, "l_y": None, "drawn_S2": None, "on_hand_S2": None,
               "off_hand_S2": None, "event": 0}
        if rect and ref_added_at and fr["ts"] > ref_added_at - 1:
            raff = mt.Affine([[kx, 0, kx * (rect["x"] - 204)], [0, kx, kx * rect["y"]]])
            row["n_ref"], _ = mt.decode_frame(gray, raff, video.layout)
        n, _ = mt.decode_frame(gray, aff, video.layout)
        row["n_prod"] = n
        if n is not None:
            t0 = video.rows[n]
            cx, cy = aff((t0["eye_r_px"] + t0["eye_l_px"]) / 2, (t0["eye_r_py"] + t0["eye_l_py"]) / 2)
            h = int(1.5 * t0["eye_dist_px"] * aff.scale)
            patch = img[max(0, int(cy) - h):int(cy) + h, max(0, int(cx) - 2 * h):int(cx) + 2 * h]
            if cache.get("n") == n and cache["patch"].shape == patch.shape and \
                    float(np.abs(cache["patch"].astype(np.int16) - patch).mean()) < 0.5:
                g = cache["g"]
            else:
                g = mt.find_glasses(img, video.frame(n), aff, t0, debug=True)
                cache.update(n=n, patch=patch, g=g)
            row["present"] = int(g["present"])
            pts = sorted([aff.inverse(x, y) for x, y in g["lenses"]], key=lambda p: p[0])
            row["lenses"] = len(pts)
            if len(pts) == 2:
                (row["r_x"], row["r_y"]), (row["l_x"], row["l_y"]) = pts
            elif len(pts) == 1:
                dr = math.hypot(pts[0][0] - t0["eye_r_px"], pts[0][1] - t0["eye_r_py"])
                dl = math.hypot(pts[0][0] - t0["eye_l_px"], pts[0][1] - t0["eye_l_py"])
                if dr <= dl:
                    row["r_x"], row["r_y"] = pts[0]
                else:
                    row["l_x"], row["l_y"] = pts[0]
            S2 = g["S"] ** 2
            G = g.get("mask")
            if G is not None:
                row["drawn_S2"] = round(float(G.sum()) / S2, 5)
                e = event_of(n)
                if e is not None:
                    row["event"] = e["event"]
                    hand = masks.get(n) if hand_px[n] > 0 else None
                    on, off, grown, w8 = hand_split(G, g["roi"], aff, hand)
                    row["on_hand_S2"] = round(on / S2, 5)
                    row["off_hand_S2"] = round(off / S2, 5)
                    keep[len(rows)] = {"G": G.copy(), "grown": grown, "hand": w8, "roi": g["roi"], "S": g["S"],
                                       "file": fr["file"]}
            elif g.get("why"):
                row["why"] = g["why"]
        rows.append(row)
        if len(rows) % 200 == 0:
            log(f"  {len(rows)} screens analysed")
    log(f"  {len(rows)} screens analysed in all; {len(keep)} in hand-event windows")

    # ---- first glasses, fit of the product's own lens points on screens with no hand
    after = [r for r in rows if r["t"] >= 0]
    first_gl = next((r for r in after if r["n_prod"] is not None and r["present"] and r["lenses"] == 2), None)
    summary["click_to_glasses_s"] = first_gl["t"] if first_gl else None
    summary["screens"] = len(rows)
    nfr = mt.NFRAMES

    def near_gone(n):
        return any(0 <= (n - e["hand_gone_frame"]) % nfr < FIT_SKIP_AFTER_GONE for e in events)
    fit = None
    if first_gl:
        fit_rows = [r for r in rows if r["n_prod"] is not None and r["ts"] >= first_gl["ts"] and hand_px[r["n_prod"]] == 0
                    and not near_gone(r["n_prod"])]
        if FIT_FROM_S is not None:   # sensitivity check only (13:10): fit on screens from this time after the click
            fit_rows = [r for r in fit_rows if r["t"] >= FIT_FROM_S]
            summary["fit_from_s"] = FIT_FROM_S
        fit = ar.fit_lag(video, fit_rows, np.arange(-4, 16.01, 0.5))
    if not fit:
        summary["verdict"] = "NOT MEASURABLE: too few screens with both lenses found to learn where the glasses belong"
        json.dump(summary, open(os.path.join(out_dir, f"summary{TAG}.json"), "w", encoding="utf-8"), indent=1)
        write_csv(out_dir, rows)
        log(summary["verdict"])
        return 1
    k, params = fit["k"], fit["params"]
    summary["fit"] = {"lag_frames": round(k, 2), "rms_px": round(fit["rms"], 3), "screens": len(fit["use"]),
                      "lens_points_vs_eyes_in_eye_distances": {
                          "right": (params[:3] / np.linalg.norm(video.landmarks["eye_r"] - video.landmarks["eye_l"])).round(3).tolist(),
                          "left": (params[3:] / np.linalg.norm(video.landmarks["eye_r"] - video.landmarks["eye_l"])).round(3).tolist()}}
    log(f"fit: {summary['fit']}")

    def predicted(n):
        pr = mt.project(video, np.array([n - k], dtype=float), video.landmarks["eye_r"] + params[:3])[0]
        pl = mt.project(video, np.array([n - k], dtype=float), video.landmarks["eye_l"] + params[3:])[0]
        return pr, pl

    def S_src(n):
        t = video.rows[n]
        return t["eye_dist_px"] / max(math.cos(math.radians(t["yaw_deg"])), 0.5)

    for idx, r in enumerate(rows):
        n = r["n_prod"]
        r["placed"] = 0
        r["wrong"] = 0
        if n is None:
            continue
        pr, pl = predicted(n)
        S = S_src(n)
        if r["present"] and r["lenses"] == 2:
            if math.hypot(r["r_x"] - pr[0], r["r_y"] - pr[1]) <= PLACE_TOL * S and \
                    math.hypot(r["l_x"] - pl[0], r["l_y"] - pl[1]) <= PLACE_TOL * S:
                r["placed"] = 1
        if idx in keep:
            kp = keep[idx]
            # wrong place: a lens far from both fitted points, or drawn pixels off the hand and
            # outside the glasses' own box
            lens_pts = [(r[a], r[b]) for a, b in (("r_x", "r_y"), ("l_x", "l_y")) if r[a] is not None]
            far = [p for p in lens_pts if min(math.hypot(p[0] - pr[0], p[1] - pr[1]), math.hypot(p[0] - pl[0], p[1] - pl[1])) > FLOAT_TOL * S]
            bx0, bx1 = min(pr[0], pl[0]) - 0.9 * S, max(pr[0], pl[0]) + 0.9 * S
            by0, by1 = (pr[1] + pl[1]) / 2 - 0.6 * S, (pr[1] + pl[1]) / 2 + 0.6 * S
            corners = [aff(x, y) for x in (bx0, bx1) for y in (by0, by1)]
            x0, y0, x1, y1 = kp["roi"]
            box = np.zeros_like(kp["G"])
            X0, X1 = int(max(0, min(c[0] for c in corners) - x0)), int(min(x1 - x0, max(c[0] for c in corners) - x0 + 1))
            Y0, Y1 = int(max(0, min(c[1] for c in corners) - y0)), int(min(y1 - y0, max(c[1] for c in corners) - y0 + 1))
            if X1 > X0 and Y1 > Y0:
                box[Y0:Y1, X0:X1] = 1
            outside = kp["G"] & (1 - kp["grown"]) & (1 - box)
            kp["outside"] = outside
            kp["box"] = (X0, Y0, X1, Y1)
            r["outside_box_S2"] = round(float(outside.sum()) / kp["S"] ** 2, 5)
            r["far_lenses"] = len(far)
            r["wrong"] = int(r["outside_box_S2"] >= FLOAT_AREA or len(far) > 0)

    # ---- hand events, one per pass of the video
    occ = []
    cur = None
    for idx, r in enumerate(rows):
        n = r["n_prod"]
        if n is None:
            continue
        e = event_of(n)
        if e is None:
            continue
        if cur is None or cur["event"]["event"] != e["event"] or r["ts"] - cur["last_ts"] > 3.0 or n < cur["last_n"] - 30:
            cur = {"event": e, "idx": [], "last_ts": r["ts"], "last_n": n}
            occ.append(cur)
        cur["idx"].append(idx)
        cur["last_ts"], cur["last_n"] = r["ts"], n
    results = []
    for o in occ:
        e = o["event"]
        R = [rows[i] for i in o["idx"]]
        ze, lv = e["zone_enter_frame"], e["leave_frame"]
        before = [r for r in R if ze - BEFORE <= r["n_prod"] < ze]
        placed_before = sum(r["placed"] for r in before) / len(before) if before else 0.0
        res = {"event": e["event"], "pass_start_t_s": R[0]["t"], "screens": len(R), "screens_before": len(before),
               "placed_before_share": round(placed_before, 3)}
        full = [i for i in o["idx"] if ze <= rows[i]["n_prod"] < lv and zone_share[rows[i]["n_prod"]] >= 0.5]
        # complete: the recording went on to at least 1 s after the leave frame (12:13, after
        # the trial run: an event cut off by the end of the recording is not judged)
        complete = any(rows[i]["n_prod"] >= lv + 30 for i in o["idx"])
        res["complete"] = complete
        res["judged"] = bool(len(before) >= 5 and placed_before >= 0.5 and complete and full)
        states = []
        on_sum = off_sum = 0
        for i in full:
            r = rows[i]
            if r["on_hand_S2"] is None:
                states.append("unread")
                continue
            on, off = r["on_hand_S2"], r["off_hand_S2"]
            on_sum += on
            off_sum += off
            if on + off < DRAWN_MIN:
                states.append("none")
            elif on / (on + off) > OVER_SHARE:
                states.append("over")
            else:
                states.append("behind")
        res["full_cover_screens"] = len(full)
        res["full_cover_states"] = {s: states.count(s) for s in ("none", "behind", "over", "unread")}
        drawn_mean = (on_sum + off_sum) / len(full) if full else None
        res["full_cover_drawn_mean_S2"] = round(drawn_mean, 4) if drawn_mean is not None else None
        res["full_cover_drawn_off_hand_mean_S2"] = round(off_sum / len(full), 4) if full else None
        res["on_hand_share"] = round(on_sum / (on_sum + off_sum), 4) if (on_sum + off_sum) > 0 else None
        res["on_hand_sum_S2"], res["off_hand_sum_S2"] = round(on_sum, 5), round(off_sum, 5)
        if not full:
            res["b"] = "NO SCREENS"
        elif drawn_mean < DRAWN_MIN:
            res["b"] = "PASS (hidden: nothing drawn during the full cover)"
        else:
            res["b"] = "PASS" if res["on_hand_share"] <= OVER_SHARE else "FAIL"
        # (a) back
        aft = [rows[i] for i in o["idx"] if rows[i]["n_prod"] >= lv]
        aft.sort(key=lambda r: r["ts"])
        back = next((r for r in aft if r["placed"]), None)
        if aft and back:
            res["back_frames"] = int(back["n_prod"] - lv)
            res["back_screen_ms"] = round((back["ts"] - aft[0]["ts"]) * 1000, 1)
            t_cam = next((r["ts"] for r in rows if r["n_ref"] is not None and r["ts"] >= R[0]["ts"] - 1 and
                          0 <= r["n_ref"] - lv < 30), None)
            res["back_from_camera_ms"] = round((back["ts"] - t_cam) * 1000, 1) if t_cam is not None else None
            res["a"] = "PASS" if res["back_frames"] <= BACK_LIMIT else "FAIL"
        else:
            res["back_frames"] = None
            res["a"] = "FAIL (not back within the window)" if aft else "NO SCREENS"
        res["first_screen_after_leave_frame"] = int(aft[0]["n_prod"] - lv) if aft else None
        # (c) wrong place
        win = [rows[i] for i in o["idx"] if ze <= rows[i]["n_prod"] <= lv + FLOAT_AFTER]
        win.sort(key=lambda r: r["ts"])
        wrong = [r for r in win if r.get("wrong")]
        run2 = any(a.get("wrong") and b.get("wrong") and a["n_prod"] != b["n_prod"] for a, b in zip(win, win[1:]))
        res["window_screens"] = len(win)
        res["wrong_place_screens"] = len(wrong)
        res["wrong_place_frames"] = [int(r["n_prod"]) for r in wrong][:40]
        res["c"] = "FAIL" if run2 else "PASS"
        res["glasses_missing_screens_in_window"] = sum(1 for r in win if not r["present"])
        if states:
            none_share = states.count("none") / len(states)
            # wording changed 12:23 (before any product run): the correct control itself shows so
            # little rim beside the fingers that most of its full-cover screens are "nothing drawn",
            # so "nothing drawn" does not mean the product lost the face
            res["what_happened"] = ("wrong place in 2 or more screens in a row" if run2 else
                                    "nothing drawn in most full-cover screens" if none_share > 0.5 else
                                    "drawn over the hand in most full-cover screens" if states.count("over") > states.count("behind") else
                                    "only parts beside the fingers drawn in most full-cover screens")
        res["frames_shown"] = [int(rows[i]["n_prod"]) for i in o["idx"]][:400]
        results.append(res)
    summary["events"] = results
    judged = [r for r in results if r["judged"]]
    summary["judged_events"] = len(judged)
    for key in ("a", "b", "c"):
        if not judged:
            summary[f"verdict_{key}"] = "NOT JUDGED (no event with glasses in place before the hand)"
        else:
            summary[f"verdict_{key}"] = "PASS" if all(r[key].startswith("PASS") for r in judged) else "FAIL"
    summary["valid_run"] = bool((rec.get("validity") or {}).get("valid"))
    write_csv(out_dir, rows)
    with open(os.path.join(out_dir, f"summary{TAG}.json"), "w", encoding="utf-8") as f:
        json.dump(summary, f, indent=1)
    sheet(rows, keep, occ, results, frame_dir, video, aff, os.path.join(out_dir, f"sheet{TAG}.png"))
    for r in results:
        log(json.dumps({k: v for k, v in r.items() if k not in ("frames_shown", "wrong_place_frames")}))
    log(f"verdicts: (a) {summary['verdict_a']}  (b) {summary['verdict_b']}  (c) {summary['verdict_c']}; judged events {len(judged)}; valid run {summary['valid_run']}")
    return 0


def write_csv(out_dir, rows):
    keys = ["i", "ts", "t", "n_ref", "n_prod", "event", "present", "lenses", "placed", "wrong", "r_x", "r_y", "l_x", "l_y",
            "drawn_S2", "on_hand_S2", "off_hand_S2", "outside_box_S2", "far_lenses"]
    with open(os.path.join(out_dir, f"frames{TAG}.csv"), "w", encoding="utf-8") as f:
        f.write(",".join(keys) + "\n")
        for r in rows:
            f.write(",".join("" if r.get(k) is None else (f"{r[k]:.3f}" if isinstance(r[k], float) else str(r[k])) for k in keys) + "\n")


def sheet(rows, keep, occ, results, frame_dir, video, aff, out_path, max_events=4):
    strips = []
    for o, res in list(zip(occ, results))[:max_events]:
        e = o["event"]
        ze, lv = e["zone_enter_frame"], e["leave_frame"]
        targets = [ze - 10, ze + 6, ze + 20, lv - 6, lv, lv + 4, lv + 9, lv + 20]
        raw_tiles, mark_tiles = [], []
        for tgt in targets:
            cand = [i for i in o["idx"] if rows[i]["n_prod"] is not None]
            if not cand:
                continue
            i = min(cand, key=lambda j: (abs(rows[j]["n_prod"] - tgt), rows[j]["ts"]))
            r = rows[i]
            img = cv2.imread(os.path.join(frame_dir, f"f_{r['i']:05d}.jpg"))
            t = video.rows[r["n_prod"]]
            S = t["eye_dist_px"] * aff.scale
            cx, cy = aff((t["eye_r_px"] + t["eye_l_px"]) / 2, (t["eye_r_py"] + t["eye_l_py"]) / 2)
            mark = img.copy()
            if i in keep:
                kp = keep[i]
                x0, y0, x1, y1 = kp["roi"]
                sub = mark[y0:y1, x0:x1]
                G = kp["G"].astype(bool)
                hand_core = kp["hand"].astype(bool)
                sub[G & hand_core] = (0, 0, 255)
                sub[G & ~kp["grown"].astype(bool)] = (255, 80, 0)
                if "outside" in kp:
                    sub[kp["outside"].astype(bool)] = (0, 255, 255)
                cnts, _ = cv2.findContours(kp["hand"], cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_NONE)
                cv2.drawContours(sub, cnts, -1, (0, 255, 0), 1)
            half = int(max(2.2 * S, 120))
            tiles = []
            for pic in (img, mark):
                pad = cv2.copyMakeBorder(pic, half, half, half, half, cv2.BORDER_CONSTANT, value=(0, 0, 0))
                X0, Y0 = int(cx - half) + half, int(cy - half * 0.75) + half
                crop = cv2.resize(pad[Y0:Y0 + int(1.5 * half), X0:X0 + 2 * half], (240, 180))
                tiles.append(crop)
            label = f"e{e['event']} f{r['n_prod']} ({r['n_prod'] - lv:+d}) t={r['t']:.1f}"
            for tile in tiles:
                cv2.putText(tile, label, (4, 14), cv2.FONT_HERSHEY_SIMPLEX, 0.42, (255, 255, 255), 2)
                cv2.putText(tile, label, (4, 14), cv2.FONT_HERSHEY_SIMPLEX, 0.42, (0, 0, 0), 1)
            raw_tiles.append(tiles[0])
            mark_tiles.append(tiles[1])
        while len(raw_tiles) < 8:
            raw_tiles.append(np.zeros((180, 240, 3), np.uint8))
            mark_tiles.append(np.zeros((180, 240, 3), np.uint8))
        head = np.zeros((22, 240 * 8, 3), np.uint8)
        txt = (f"event {e['event']} at t={res['pass_start_t_s']:.1f}s judged={res['judged']} a={res['a']} back={res.get('back_frames')} "
               f"b={res['b'][:4]} share={res['on_hand_share']} c={res['c']} wrong={res['wrong_place_screens']}")
        cv2.putText(head, txt, (6, 16), cv2.FONT_HERSHEY_SIMPLEX, 0.5, (255, 255, 255), 1)
        strips.append(np.vstack([head, np.hstack(raw_tiles), np.hstack(mark_tiles)]))
    if strips:
        cv2.imwrite(out_path, np.vstack(strips))


if __name__ == "__main__":
    sys.exit(main())
