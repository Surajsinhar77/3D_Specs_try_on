"""Stage 4 analysis of one recorded run (made by measure.js). Run without -I:

    C:\\Python313\\python.exe scripts\\rig\\measure\\analyze_run.py PRODUCT RUN

Reads results/rig/measure/PRODUCT/RUN/run.json and the screencast frames in
work/measure/PRODUCT/RUN/. Writes into results/rig/measure/PRODUCT/RUN/:
  frames.csv     one row per screencast frame: time, frame number shown by the product,
                 frame number in the reference strip, glasses found, lens centres
  summary.json   start-up, bytes, frame rates, delay, glasses lag, placement per segment,
                 glasses missing or off per segment and head angle
  sheet.png      12 frames with the truth (green) and the lens centres found (red)

Method (also in docs/research/r6-measurements.md):
- Where the camera picture lies on the screen: SIFT match of the room behind the head
  (background.png), sharpened with ECC on the shown frame. One mapping per run.
- Frame shown by the product: the rig's frame code read through that mapping.
- Frame in the reference strip (a plain video element of the same camera, added by
  measure.js): the code read in the strip. Reference minus product = frames of delay the
  product adds to the camera picture, both read from the same screenshot.
- Glasses: where the screen differs from the camera frame shown (that frame read from the
  .y4m and mapped to the screen); lens centres = centres of the openings enclosed by
  glasses pixels, refined by an ellipse fit on the rim.
- Glasses lag and placement: each lens centre is modelled as a point fixed to the head
  (3 unknowns per lens, in head coordinates), seen at frame (shown - k). k and the two
  points are fitted to all frames; k = how many frames the glasses trail the face shown;
  what the fit cannot explain = tracking error.
"""
import csv
import json
import math
import os
import sys

import cv2
import numpy as np
from scipy.optimize import least_squares

import mtools as mt

SEGMENTS = ["still", "turn", "nod", "tilt", "nearfar", "shake", "still2"]
OFF_LIMIT = 0.15          # a lens counts as "off" when the fit leaves more than 15% of S


def wrap(d):
    return ((d + mt.NFRAMES // 2) % mt.NFRAMES) - mt.NFRAMES // 2


def load(product, run):
    out_dir = os.path.join(mt.PROJECT, "results", "rig", "measure", product, run)
    with open(os.path.join(out_dir, "run.json"), encoding="utf-8") as f:
        rec = json.load(f)
    work = os.path.join(mt.PROJECT, rec["frameDir"], "..")
    frames = []
    with open(os.path.join(work, "frames.jsonl"), encoding="utf-8") as f:
        for line in f:
            if line.strip():
                frames.append(json.loads(line))
    frames.sort(key=lambda r: r["ts"])
    return out_dir, os.path.join(mt.PROJECT, rec["frameDir"]), rec, frames


def find_mapping(frames, frame_dir, video, click_s, log, rec=None):
    """First frame after the click where the room is found and the code reads."""
    tried = 0
    for fr in frames:
        if fr["ts"] < click_s + 0.5:
            continue
        tried += 1
        if tried % 5 != 1:
            continue
        img = cv2.imread(os.path.join(frame_dir, fr["file"]))
        if img is None:
            continue
        aff, info = mt.register(img, video)
        if aff is None:
            continue
        gray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)
        n, copies = mt.decode_frame(gray, aff, video.layout)
        if n is None:
            log(f"mapping found on {fr['file']} but the code does not read: {copies}")
            continue
        aff2, cc = mt.refine(img, video.frame(n), aff)
        n2, copies2 = mt.decode_frame(gray, aff2, video.layout)
        if n2 != n:
            log(f"ECC moved the mapping so that the code no longer reads ({copies2}); keeping SIFT's")
            aff2 = aff
        info.update(ecc=cc, frame_file=fr["file"], shown_frame=n, copies=copies)
        return aff2, info
    # Fallback 1 (added 05:43: a page that shows only a narrow middle part of the picture has
    # too little of the room): match the camera frame itself, the one the reference strip shows
    # (or a few frames before it), which has the head's many features.
    rect = (rec.get("reference") or {}).get("rect") if rec else None
    if rect:
        for fr in [x for x in frames if x["ts"] >= click_s + 6][:400:20]:
            img = cv2.imread(os.path.join(frame_dir, fr["file"]))
            if img is None:
                continue
            gray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)
            kx = img.shape[1] / fr["dw"]
            n_ref, _ = mt.decode_frame(gray, mt.Affine([[kx, 0, kx * (rect["x"] - 204)], [0, kx, kx * rect["y"]]]), video.layout)
            if n_ref is None:
                continue
            for d in (0, 2, 4, 6):
                aff, info = mt.register(img, video, source=video.frame(n_ref - d))
                if aff is None:
                    continue
                n, copies = mt.decode_frame(gray, aff, video.layout)
                if n is None:
                    continue
                aff2, cc = mt.refine(img, video.frame(n), aff)
                if mt.decode_frame(gray, aff2, video.layout)[0] != n:
                    aff2 = aff
                info.update(ecc=cc, frame_file=fr["file"], shown_frame=n, copies=copies, via="camera frame of the reference strip")
                log(f"mapping from the camera frame {n_ref - d} (reference strip), code reads {n}")
                return aff2, info
    # Fallback 2 (added 05:00: SIFT finds too few features in the dim room): the mapping depends
    # on the page layout only, so take the one found in another run of the same product,
    # accepted only if the frame code reads through it on at least 3 screens after the click.
    res_dir = os.path.join(mt.PROJECT, "results", "rig", "measure", os.path.basename(os.path.normpath(os.path.join(frame_dir, "..", ".."))))
    for other in sorted(os.listdir(res_dir)) if os.path.isdir(res_dir) else []:
        p = os.path.join(res_dir, other, "summary.json")
        if not os.path.exists(p):
            continue
        with open(p, encoding="utf-8") as f:
            m = (json.load(f).get("mapping") or {}).get("M")
        if not m:
            continue
        aff = mt.Affine(m)
        reads = 0
        for fr in [x for x in frames if x["ts"] >= click_s + 0.5][:300:10]:
            img = cv2.imread(os.path.join(frame_dir, fr["file"]))
            if img is not None and mt.decode_frame(cv2.cvtColor(img, cv2.COLOR_BGR2GRAY), aff, video.layout)[0] is not None:
                reads += 1
        if reads >= 3:
            log(f"SIFT found no mapping; using the mapping of run {other} (code read on {reads} of 30 screens tried)")
            return aff, {"from_run": other, "code_reads_of_30": reads, "why": "SIFT found too few features"}
    return None, {"why": f"no mapping found in {tried} frames after the click, nor from other runs"}


def analyse_frames(rec, frames, frame_dir, video, aff, log):
    ref = rec.get("reference") or {}
    rect = ref.get("rect")
    rows = []
    ref_added_at = None
    for e in rec["events"]:
        if e["what"] == "reference strip added":
            ref_added_at = e["at"] / 1000
    click_s = rec["clickAt"] / 1000
    cache = {}
    for k, fr in enumerate(frames):
        if fr["ts"] < click_s - 1.0:
            continue
        img = cv2.imread(os.path.join(frame_dir, fr["file"]))
        if img is None:
            continue
        gray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)
        kx = img.shape[1] / fr["dw"]
        row = {"i": fr["i"], "ts": fr["ts"], "t": round(fr["ts"] - click_s, 4), "n_ref": None, "n_prod": None,
               "present": 0, "area": None, "lenses": 0, "r_x": None, "r_y": None, "l_x": None, "l_y": None}
        if rect and ref_added_at and fr["ts"] > ref_added_at - 1:
            raff = mt.Affine([[kx, 0, kx * (rect["x"] - 204)], [0, kx, kx * rect["y"]]])
            row["n_ref"], _ = mt.decode_frame(gray, raff, video.layout)
        if aff is not None:
            n, _ = mt.decode_frame(gray, aff, video.layout)
            row["n_prod"] = n
            if n is not None:
                # the same camera frame and the same pixels near the eyes as the screen before:
                # the result is the same, reuse it (saves time; the screencast often repeats)
                t0 = video.rows[n]
                cx, cy = aff((t0["eye_r_px"] + t0["eye_l_px"]) / 2, (t0["eye_r_py"] + t0["eye_l_py"]) / 2)
                h = int(1.5 * t0["eye_dist_px"] * aff.scale)
                patch = img[max(0, int(cy) - h):int(cy) + h, max(0, int(cx) - 2 * h):int(cx) + 2 * h]
                if cache.get("n") == n and cache["patch"].shape == patch.shape and \
                        float(np.abs(cache["patch"].astype(np.int16) - patch).mean()) < 0.5:
                    g = cache["g"]
                else:
                    g = mt.find_glasses(img, video.frame(n), aff, video.rows[n])
                    cache.update(n=n, patch=patch, g=g)
                row["present"] = int(g["present"])
                row["area"] = round(g["area"], 4)
                pts = [aff.inverse(x, y) for x, y in g["lenses"]]
                pts.sort(key=lambda p: p[0])            # smaller x in the camera picture = subject's right eye
                row["lenses"] = len(pts)
                if len(pts) == 2:
                    row["r_x"], row["r_y"] = pts[0]
                    row["l_x"], row["l_y"] = pts[1]
                elif len(pts) == 1:
                    # one lens: give it to the nearer eye of the truth (only to label it)
                    t = video.rows[n]
                    dr = math.hypot(pts[0][0] - t["eye_r_px"], pts[0][1] - t["eye_r_py"])
                    dl = math.hypot(pts[0][0] - t["eye_l_px"], pts[0][1] - t["eye_l_py"])
                    if dr <= dl:
                        row["r_x"], row["r_y"] = pts[0]
                    else:
                        row["l_x"], row["l_y"] = pts[0]
        rows.append(row)
        if len(rows) % 200 == 0:
            log(f"  {len(rows)} frames analysed")
    return rows


FAR_YAW = 20.0   # degrees: beyond this turn the far lens is partly hidden behind the nose by a
#                  product that hides what the head hides, so its opening is cut and its centre
#                  is not a lens centre; only the near lens is used (added 03:05, after
#                  Fittingbox front-1; see r6 section 5)


def lens_weights(video, rows):
    """(w_r, w_l): 1 where that lens was found and is not the far lens of a turned head.
    Positive yaw turns the nose to the image right: the left eye (eye_l) is then the far one."""
    yaw = np.array([video.t["yaw_deg"][r["n_prod"]] for r in rows])
    w_r = np.array([r["r_x"] is not None for r in rows]) & ~(yaw < -FAR_YAW)
    w_l = np.array([r["l_x"] is not None for r in rows]) & ~(yaw > FAR_YAW)
    return w_r.astype(float), w_l.astype(float)


FIT_EXCLUDE = ("shake",)   # segments scored with the fit but not used to make it (04:15, after
#                           control V13b: a lagging product's glasses are turned far from the
#                           head shown in the fast shake, and pulled the lag fit off)


def fit_lag(video, rows, ks, exclude=FIT_EXCLUDE):
    """Fit k (frames the glasses trail the shown face) and one head-fixed point per lens.
    Uses every frame with at least one usable lens (see lens_weights), except frames of the
    `exclude` segments, which are only scored (their residuals are returned too)."""
    cand = [r for r in rows if r["n_prod"] is not None and (r["r_x"] is not None or r["l_x"] is not None)]
    if not cand:
        return None
    w_r_all, w_l_all = lens_weights(video, cand)
    keep = (w_r_all + w_l_all) > 0
    use = [r for r, k in zip(cand, keep) if k]
    w_r_all, w_l_all = w_r_all[keep], w_l_all[keep]
    in_fit = np.array([video.segment[r["n_prod"]] not in exclude for r in use], dtype=float)
    w_r, w_l = w_r_all * in_fit, w_l_all * in_fit
    if len(use) < 30 or w_r.sum() < 15 or w_l.sum() < 15:
        return None
    n = np.array([r["n_prod"] for r in use], dtype=float)
    nan = float("nan")
    meas = np.array([[r["r_x"] if r["r_x"] is not None else nan, r["r_y"] if r["r_y"] is not None else nan,
                      r["l_x"] if r["l_x"] is not None else nan, r["l_y"] if r["l_y"] is not None else nan] for r in use])
    meas = np.nan_to_num(meas)          # unused entries get weight 0 below
    eye_r, eye_l = video.landmarks["eye_r"], video.landmarks["eye_l"]

    def residual(params, k):
        pr = mt.project(video, n - k, eye_r + params[:3])
        pl = mt.project(video, n - k, eye_l + params[3:])
        return np.concatenate([(pr[:, 0] - meas[:, 0]) * w_r, (pr[:, 1] - meas[:, 1]) * w_r,
                               (pl[:, 0] - meas[:, 2]) * w_l, (pl[:, 1] - meas[:, 3]) * w_l])

    results = []
    x0 = np.zeros(6)

    n_used = 2 * (w_r.sum() + w_l.sum())

    def run(k):
        nonlocal x0
        sol = least_squares(residual, x0, args=(k,), loss="soft_l1", f_scale=2.0)
        x0 = sol.x
        rms = float(np.sqrt(np.sum(sol.fun ** 2) / n_used))
        results.append((float(k), rms, sol.x))
    # coarse grid (the step of ks), then a fine grid of 1/8 frame around the best
    for k in ks:
        run(k)
    k_best = min(results, key=lambda r: r[1])[0]
    step = float(ks[1] - ks[0]) if len(ks) > 1 else 1.0
    for k in np.arange(k_best - step, k_best + step + 1e-9, 0.125):
        if not any(abs(k - r[0]) < 1e-9 for r in results):
            run(k)
    results.sort(key=lambda r: r[0])
    best = min(results, key=lambda r: r[1])
    k, rms, params = best
    # residuals of every found lens (also the far lens and the excluded segments)
    pr = mt.project(video, n - k, eye_r + params[:3])
    pl = mt.project(video, n - k, eye_l + params[3:])
    raw = np.stack([pr[:, 0] - meas[:, 0], pr[:, 1] - meas[:, 1], pl[:, 0] - meas[:, 2], pl[:, 1] - meas[:, 3]], -1)
    res = raw * np.stack([w_r_all, w_r_all, w_l_all, w_l_all], -1)   # 0 where the lens is not usable
    return {"k": float(k), "rms": rms, "params": params, "curve": [(float(a), float(b)) for a, b, _ in results],
            "frames": n, "res": res, "raw": raw, "use": use, "w_r": w_r_all, "w_l": w_l_all}


def summarise(rec, rows, video, aff, map_info, log):
    click_s = rec["clickAt"] / 1000
    S = {}
    out = {"run": rec["config"]["run"], "product": rec["config"]["product"], "video": rec["config"]["video"],
           "cpu": rec["config"].get("cpu", 1), "network": rec["config"].get("network"), "affinity": rec["config"].get("affinity"),
           "other_agent_chrome_running": [rec.get("otherAgentChromeAtStart"), rec.get("otherAgentChromeAtEnd")],
           "browser": rec.get("browserVersion"), "mapping": aff.to_json() if aff else None, "mapping_info": map_info}
    cpu = [c[1] for c in rec.get("cpuSamples", [])]
    out["machine_cpu_percent"] = {"median": float(np.median(cpu)) if cpu else None, "max": max(cpu) if cpu else None}
    out["screencast_frames"] = len(rows)

    # ---- start-up
    after = [r for r in rows if r["t"] >= 0]
    first_cam = next((r for r in after if r["n_prod"] is not None), None)
    # first glasses = first screen with a PAIR of lens openings (05:01: a loading spinner on
    # the face, a single white ring, was taken for glasses on Auglio)
    first_gl = next((r for r in after if r["n_prod"] is not None and r["present"] and r["lenses"] == 2), None)
    def gap_before(r):
        idx = rows.index(r)
        return round(r["ts"] - rows[idx - 1]["ts"], 3) if idx > 0 else None
    out["startup"] = {
        "click_to_camera_shown_s": round(first_cam["t"], 3) if first_cam else None,
        "click_to_glasses_s": round(first_gl["t"], 3) if first_gl else None,
        "uncertainty_s": gap_before(first_gl) if first_gl else None,
        "load_event_ms": (rec["loadAt"] - rec["navAt"]) if rec.get("loadAt") else None,
        "page_open_to_click_s": round((rec["clickAt"] - rec["navAt"]) / 1000, 3),
    }
    gum = sorted([g for g in rec.get("gum", []) if g.get("calledAt")], key=lambda g: g["calledAt"])
    prod_gum = [g for g in gum if not (rec.get("reference") and abs(g["calledAt"] - (rec["reference"] or {}).get("openedAt", -1)) < 1)]
    out["startup"]["camera_requests"] = [{"called_s": round((g["calledAt"] - rec["clickAt"]) / 1000, 3),
                                          "answered_s": round((g["resolvedAt"] - rec["clickAt"]) / 1000, 3) if g.get("resolvedAt") else None,
                                          "frame": g.get("target"), "origin": g.get("url"), "constraints": g.get("constraints"),
                                          "got": {k: (g.get("settings") or {}).get(k) for k in ("width", "height", "frameRate")}} for g in gum]
    # ---- bytes
    reqs = rec.get("requests", [])
    def total(cond):
        sel = [q for q in reqs if cond(q)]
        return {"bytes": int(sum((q.get("bytes") or 0) or (q.get("chunks") or 0) for q in sel)), "requests": len(sel)}
    t_gl_ms = (first_gl["ts"] * 1000) if first_gl else None
    out["bytes"] = {
        "until_glasses": total(lambda q: t_gl_ms is not None and q.get("endEpochMs") and q["endEpochMs"] <= t_gl_ms) if t_gl_ms else None,
        "until_click": total(lambda q: q.get("endEpochMs") and q["endEpochMs"] <= rec["clickAt"]),
        "whole_run": total(lambda q: True),
        "failed_requests": sum(1 for q in reqs if q.get("failed")),
        "websocket_frames": rec.get("wsFrames"),
        "largest": sorted([{"bytes": (q.get("bytes") or 0) or (q.get("chunks") or 0), "url": q["url"][:140], "type": q.get("type"),
                            "done_s_after_click": round((q["endEpochMs"] - rec["clickAt"]) / 1000, 2) if q.get("endEpochMs") else None}
                           for q in reqs], key=lambda q: -q["bytes"])[:10],
    }
    if not first_gl:
        out["note"] = "no frame with glasses found after the click"
        if not first_cam:
            return out
        # (05:49) the picture is shown but my finder sees no glasses (e.g. tinted or clear-rim
        # frames): rates and picture delay need no glasses, so they are still given
        first_gl = first_cam
        out["finder_saw_no_glasses"] = True   # glasses figures below are NOT valid for this run

    # ---- steady part: from 2 s after the first glasses to the end
    steady = [r for r in rows if r["ts"] >= first_gl["ts"] + 2.0]
    if len(steady) > 10:
        dur = steady[-1]["ts"] - steady[0]["ts"]
        def changes(key):
            vals = [r[key] for r in steady if r[key] is not None]
            return sum(1 for a, b in zip(vals, vals[1:]) if a != b)
        n_ref_ok = sum(1 for r in steady if r["n_ref"] is not None)
        # time between changes of the product's shown frame: robust to screencast frames
        # that were dropped (a dropped change doubles one interval, the median stays)
        ch_t = [b["ts"] for a, b in zip(steady, steady[1:]) if a["n_prod"] is not None and b["n_prod"] is not None and a["n_prod"] != b["n_prod"]]
        iv = np.diff(ch_t) * 1000 if len(ch_t) > 2 else np.array([])
        out["rates_interval"] = {"median_ms": round(float(np.median(iv)), 2) if len(iv) else None,
                                 "rate_from_median": round(1000 / float(np.median(iv)), 2) if len(iv) else None,
                                 "p90_ms": round(float(np.percentile(iv, 90)), 2) if len(iv) else None,
                                 "max_ms": round(float(iv.max()), 1) if len(iv) else None}
        out["rates"] = {
            "seconds": round(dur, 2),
            "screencast_frames_per_s": round((len(steady) - 1) / dur, 2),
            "reference_changes_per_s": round(changes("n_ref") / dur, 2) if n_ref_ok > 10 else None,
            "product_picture_changes_per_s": round(changes("n_prod") / dur, 2),
            "product_frame_read_share": round(sum(1 for r in steady if r["n_prod"] is not None) / len(steady), 4),
            "reference_read_share": round(n_ref_ok / len(steady), 4),
        }
        # glasses moving between consecutive screencast frames, in motion segments only
        moved = total_pairs = 0
        prev = None
        for r in steady:
            if prev and r["r_x"] is not None and prev["r_x"] is not None and r["n_prod"] is not None \
                    and video.segment[r["n_prod"]] in ("turn", "nod", "shake") and r["n_prod"] != prev["n_prod"]:
                total_pairs += 1
                if math.hypot(r["r_x"] - prev["r_x"], r["r_y"] - prev["r_y"]) > 0.3:
                    moved += 1
            prev = r
        out["rates"]["glasses_moved_when_picture_changed_share"] = round(moved / total_pairs, 3) if total_pairs else None
        # delay: reference minus product, same screenshot
        d = np.array([wrap(r["n_ref"] - r["n_prod"]) for r in steady if r["n_ref"] is not None and r["n_prod"] is not None], dtype=float)
        if len(d) > 10:
            out["picture_delay_frames"] = {"n": int(len(d)), "mean": round(float(d.mean()), 3), "median": float(np.median(d)),
                                           "p10": float(np.percentile(d, 10)), "p90": float(np.percentile(d, 90)),
                                           "mean_ms": round(float(d.mean()) * 1000 / mt.FPS, 1)}
    # reference strip: Chrome's own capture-to-display estimate for the plain video element
    refs = [p for p in rec.get("pageLogs", []) if p.get("rigRef")]
    if refs:
        smp = refs[0]["rigRef"]["samples"]
        cap = [s[2] - s[3] for s in smp if s[3] is not None]
        out["reference_capture_to_expected_display_ms"] = {"n": len(cap), "median": round(float(np.median(cap)), 2) if cap else None}
    # fake camera loop check: did the frame number wrap from ~1049 to ~0?
    nr = [r["n_ref"] for r in rows if r["n_ref"] is not None]
    out["fake_camera_wrapped"] = any(a > 1000 and b < 50 for a, b in zip(nr, nr[1:]))

    # ---- glasses lag and placement
    ks = np.arange(-4, 16.01, 0.5)          # then refined to 1/8 frame around the best
    # only screens from the first glasses on (05:45: Auglio's loading spinner before them was fitted)
    fit = fit_lag(video, [r for r in rows if r["ts"] >= first_gl["ts"]], ks)
    if fit:
        k = fit["k"]
        out["glasses_lag_frames"] = round(k, 2)
        out["glasses_lag_ms"] = round(k * 1000 / mt.FPS, 1)
        out["fit_rms_px"] = round(fit["rms"], 3)
        gap = np.linalg.norm(video.landmarks["eye_r"] - video.landmarks["eye_l"])
        out["lens_points_vs_eyes_in_eye_distances"] = {"right": (fit["params"][:3] / gap).round(3).tolist(),
                                                       "left": (fit["params"][3:] / gap).round(3).tolist()}
        out["lag_curve"] = [(a, round(b, 3)) for a, b in fit["curve"]]
        # per segment: lag fitted on that segment alone (k only, the points as fitted overall)
        per_seg = {}
        n_all = fit["frames"]
        seg_of = np.array([video.segment[int(v)] for v in n_all])
        res = fit["res"]
        w_r, w_l = fit["w_r"], fit["w_l"]
        yaw = video.t["yaw_deg"][n_all.astype(int)]
        Sf = video.t["eye_dist_px"][n_all.astype(int)] / np.maximum(np.cos(np.radians(yaw)), 0.5)
        err_r = np.hypot(res[:, 0], res[:, 1])          # 0 where that lens is not used
        err_l = np.hypot(res[:, 2], res[:, 3])
        nl = w_r + w_l
        err = (err_r * w_r + err_l * w_l) / nl           # mean over the lenses used in that frame
        use = fit["use"]
        def raw(u, key, side):
            if u[f"{side}_x"] is None:
                return 0.0
            t = video.rows[u["n_prod"]]
            return math.hypot(u[f"{side}_x"] - t[f"{key}_px"], u[f"{side}_y"] - t[f"{key}_py"])
        raw_r = np.array([raw(u, "eye_r", "r") for u in use])
        raw_l = np.array([raw(u, "eye_l", "l") for u in use])
        raw_e = (raw_r * w_r + raw_l * w_l) / nl
        both = (w_r > 0) & (w_l > 0)
        dvec = np.array([[((u["r_x"] or 0) + (u["l_x"] or 0)) / 2 - (video.rows[u["n_prod"]]["eye_r_px"] + video.rows[u["n_prod"]]["eye_l_px"]) / 2,
                          ((u["r_y"] or 0) + (u["l_y"] or 0)) / 2 - (video.rows[u["n_prod"]]["eye_r_py"] + video.rows[u["n_prod"]]["eye_l_py"]) / 2] for u in use])
        for seg in SEGMENTS:
            m = seg_of == seg
            if m.sum() < 5:
                continue
            e, s = err[m], Sf[m]
            seg_k = None
            if seg not in ("still", "still2"):
                sub = [u for u, mm in zip(use, m) if mm]
                ff = fit_lag(video, sub, np.arange(-4, 16.01, 1.0), exclude=()) if len(sub) >= 30 else None
                seg_k = round(ff["k"], 2) if ff else None
            mb = m & both
            per_seg[seg] = {
                "frames": int(m.sum()),
                "tracking_error_px": {"rms": round(float(np.sqrt(np.mean(e ** 2))), 2), "p95": round(float(np.percentile(e, 95)), 2)},
                "tracking_error_pct_of_S": {"rms": round(float(np.sqrt(np.mean((e / s) ** 2))) * 100, 2), "p95": round(float(np.percentile(e / s, 95)) * 100, 2)},
                "lens_to_eye_centre_px": {"mean": round(float(np.mean(raw_e[m])), 2), "p95": round(float(np.percentile(raw_e[m], 95)), 2)},
                "lens_to_eye_centre_pct_of_S": round(float(np.mean(raw_e[m] / s)) * 100, 2),
                "lens_mid_minus_eye_mid_px": [round(float(dvec[mb, 0].mean()), 2), round(float(dvec[mb, 1].mean()), 2)] if mb.sum() else None,
                "lag_frames_this_segment": seg_k,
            }
        out["per_segment"] = per_seg
        off = (np.maximum(err_r, err_l) / Sf) > OFF_LIMIT
        out["off_share_of_frames_with_two_lenses"] = round(float(off.mean()), 4)
        # near and far lens, every lens found (also the far lens not used in the fit), by |yaw|
        raw_res = fit["raw"]
        er = np.hypot(raw_res[:, 0], raw_res[:, 1])
        el = np.hypot(raw_res[:, 2], raw_res[:, 3])
        has_r = np.array([u["r_x"] is not None for u in use])
        has_l = np.array([u["l_x"] is not None for u in use])
        near = np.where(yaw >= 0, er, el)
        far = np.where(yaw >= 0, el, er)
        has_near = np.where(yaw >= 0, has_r, has_l)
        has_far = np.where(yaw >= 0, has_l, has_r)
        nf = {}
        for a, b in ((0, 10), (10, 20), (20, 30), (30, 46)):
            mm = (np.abs(yaw) >= a) & (np.abs(yaw) < b)
            def rms(v, h):
                sel = v[mm & h]
                return round(float(np.sqrt(np.mean(sel ** 2))), 2) if len(sel) else None
            nf[f"{a}-{b}"] = {"near_rms_px": rms(near, has_near), "far_rms_px": rms(far, has_far),
                              "near_n": int((mm & has_near).sum()), "far_n": int((mm & has_far).sum())}
        out["near_far_by_yaw"] = nf
        S["fit"] = fit

    # ---- missing / found per segment and per head angle (frames where the product's picture is read)
    shown = [r for r in rows if r["n_prod"] is not None and r["ts"] >= first_gl["ts"]]
    def shares(sel):
        if not sel:
            return None
        return {"frames": len(sel), "glasses_missing": round(sum(1 for r in sel if not r["present"]) / len(sel), 4),
                "two_lenses_found": round(sum(1 for r in sel if r["lenses"] == 2) / len(sel), 4)}
    out["missing_per_segment"] = {seg: shares([r for r in shown if video.segment[r["n_prod"]] == seg]) for seg in SEGMENTS}
    bins = {"yaw": [(0, 10), (10, 25), (25, 35), (35, 46)], "pitch": [(0, 10), (10, 20), (20, 26)], "roll": [(0, 10), (10, 21)]}
    out["missing_per_angle"] = {}
    for key, bb in bins.items():
        col = video.t[f"{key}_deg"]
        out["missing_per_angle"][key] = {f"{a}-{b}": shares([r for r in shown if a <= abs(col[r["n_prod"]]) < b]) for a, b in bb}
    return out, S


def contact_sheet(rows, frame_dir, video, aff, out_path, fit=None):
    shown = [r for r in rows if r["n_prod"] is not None and r["present"]]
    if not shown:
        return None
    picks = []
    for seg in SEGMENTS:
        seg_rows = [r for r in shown if video.segment[r["n_prod"]] == seg]
        if seg_rows:
            picks.append(seg_rows[len(seg_rows) // 3])
            if len(seg_rows) > 6 and seg in ("turn", "nod", "tilt", "nearfar", "shake"):
                picks.append(seg_rows[(2 * len(seg_rows)) // 3])
    picks = picks[:14]
    tiles = []
    for r in picks:
        img = cv2.imread(os.path.join(frame_dir, f"f_{r['i']:05d}.jpg"))
        t = video.rows[r["n_prod"]]
        S = t["eye_dist_px"] * aff.scale
        cx, cy = aff((t["eye_r_px"] + t["eye_l_px"]) / 2, (t["eye_r_py"] + t["eye_l_py"]) / 2)
        for key in ("eye_r", "eye_l", "bridge"):
            X, Y = aff(t[f"{key}_px"], t[f"{key}_py"])
            cv2.drawMarker(img, (int(round(X - .5)), int(round(Y - .5))), (0, 255, 0), cv2.MARKER_CROSS, 14, 1)
        for kx, ky in (("r_x", "r_y"), ("l_x", "l_y")):
            if r[kx] is not None:
                X, Y = aff(r[kx], r[ky])
                cv2.circle(img, (int(round(X - .5)), int(round(Y - .5))), 6, (0, 0, 255), 2)
        half = int(max(1.6 * S, 120))
        pad = cv2.copyMakeBorder(img, half, half, half, half, cv2.BORDER_CONSTANT, value=(0, 0, 0))
        x0, y0 = int(cx - half) + half, int(cy - half * 0.75) + half
        crop = pad[y0:y0 + int(1.5 * half), x0:x0 + 2 * half]
        crop = cv2.resize(crop, (360, 270))
        label = f"f{r['n_prod']} {video.segment[r['n_prod']]} t={r['t']:.1f}s"
        cv2.putText(crop, label, (6, 18), cv2.FONT_HERSHEY_SIMPLEX, 0.5, (255, 255, 255), 2)
        cv2.putText(crop, label, (6, 18), cv2.FONT_HERSHEY_SIMPLEX, 0.5, (0, 0, 0), 1)
        tiles.append(crop)
    while len(tiles) % 4:
        tiles.append(np.zeros_like(tiles[0]))
    sheet = np.vstack([np.hstack(tiles[i:i + 4]) for i in range(0, len(tiles), 4)])
    cv2.imwrite(out_path, sheet)
    return out_path


def main_from_csv(product, run):
    """Summary again from the saved per-frame results (frames.csv) and the saved mapping,
    without the screen pictures (added 06:07: the bulk pictures were deleted at 05:59). Every
    step after the picture stage (fits, rates, start-up, missing) runs with the final code;
    the picture stage (mapping, frame code, glasses finder) is NOT run again."""
    out_dir = os.path.join(mt.PROJECT, "results", "rig", "measure", product, run)
    with open(os.path.join(out_dir, "run.json"), encoding="utf-8") as f:
        rec = json.load(f)
    with open(os.path.join(out_dir, "summary.json"), encoding="utf-8") as f:
        old = json.load(f)
    ints = ("i", "n_ref", "n_prod", "present", "lenses")
    rows = []
    with open(os.path.join(out_dir, "frames.csv"), encoding="utf-8") as f:
        for r in csv.DictReader(f):
            rows.append({k: (None if v == "" else (int(float(v)) if k in ints else float(v))) for k, v in r.items()})
    rows.sort(key=lambda r: r["ts"])
    video = mt.Video(rec["config"]["video"])
    aff = mt.Affine(old["mapping"]["M"]) if old.get("mapping") else None
    result = summarise(rec, rows, video, aff, old.get("mapping_info"), print)
    summary = result[0] if isinstance(result, tuple) else result
    summary["resummarised_from_csv"] = True
    with open(os.path.join(out_dir, "summary.json"), "w", encoding="utf-8") as f:
        json.dump(summary, f, indent=1)
    return 0


def main():
    if len(sys.argv) < 3:
        print(__doc__)
        return 2
    product, run = sys.argv[1], sys.argv[2]
    if len(sys.argv) > 3 and sys.argv[3] == "--from-csv":
        return main_from_csv(product, run)
    out_dir, frame_dir, rec, frames = load(product, run)
    log_path = os.path.join(mt.PROJECT, "logs", f"analyze-{product}-{run}.log")

    def log(line):
        print(line, flush=True)
        with open(log_path, "a", encoding="utf-8") as f:
            f.write(line + "\n")
    log(f"analysing {product}/{run}: {len(frames)} screencast frames")
    video = mt.Video(rec["config"]["video"])
    aff, info = find_mapping(frames, frame_dir, video, rec["clickAt"] / 1000, log, rec)
    log(f"mapping: {aff.to_json() if aff else None} {info}")
    rows = analyse_frames(rec, frames, frame_dir, video, aff, log)
    with open(os.path.join(out_dir, "frames.csv"), "w", encoding="utf-8") as f:
        keys = list(rows[0].keys())
        f.write(",".join(keys) + "\n")
        for r in rows:
            f.write(",".join("" if r[k] is None else (f"{r[k]:.3f}" if isinstance(r[k], float) else str(r[k])) for k in keys) + "\n")
    result = summarise(rec, rows, video, aff, info, log)
    summary, extra = result if isinstance(result, tuple) else (result, {})
    with open(os.path.join(out_dir, "summary.json"), "w", encoding="utf-8") as f:
        json.dump(summary, f, indent=1)
    if aff is not None:
        contact_sheet(rows, frame_dir, video, aff, os.path.join(out_dir, "sheet.png"))
    short = {k: summary.get(k) for k in ("startup", "rates", "picture_delay_frames", "glasses_lag_frames", "glasses_lag_ms",
                                          "fit_rms_px", "off_share_of_frames_with_two_lenses", "fake_camera_wrapped",
                                          "reference_capture_to_expected_display_ms")}
    short["bytes_until_glasses"] = (summary.get("bytes") or {}).get("until_glasses")
    log(json.dumps(short, indent=1))
    for seg, v in (summary.get("per_segment") or {}).items():
        log(f"  {seg}: {json.dumps(v)}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
