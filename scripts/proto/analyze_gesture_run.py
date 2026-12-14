"""Analysis of one rig run of the hand-gesture glasses prototype (r17, 2026-12-11).

Run without -I (numpy and opencv are hidden by -I on this PC), from the project folder:

    C:\\Python313\\python.exe scripts\\proto\\analyze_gesture_run.py RUN

Reads results/proto/gesture-tryon/RUN/run.json and page-log.json (made by run-rig-test.js
and the page), the video's truth (results/rig/videos/VIDEO/VIDEO-truth.csv, -events.json,
-meta.json) and the screenshots in work/proto/RUN/shots/. Writes beside run.json:
  frames.csv    one row per worked picture: the page log joined with the truth
  summary.json  the numbers below, and PASS/FAIL against the limits of
                docs/research/r17-prototype-hand-gesture-glasses.md section 4 (written before the runs)
  sheet.png     screenshots during events 1 and 3 (or the touch events): the page's picture with
                the true pinch point (green cross) and the logged grab point (red ring)
Definitions: the write-up, section 3.3.
"""
import csv
import json
import math
import os
import sys

import cv2
import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
PROJECT = os.path.dirname(os.path.dirname(HERE))
sys.path.insert(0, os.path.join(PROJECT, "scripts", "rig"))
import rig_tools as rt  # noqa: E402

LIM = {"sync_median_px": 12.0, "sync_p90_px": 25.0, "lag_abs_frames": 0.5, "picture_delay_median": 2.0,
       "fps_min": 25.0, "total_ms_median_max": 33.0, "fps_min_slowed": 15.0}


def pct(values, q):
    return float(np.percentile(np.array(values, dtype=float), q)) if len(values) else None


def load(run):
    out_dir = os.path.join(PROJECT, "results", "proto", "gesture-tryon", run)
    with open(os.path.join(out_dir, "run.json"), encoding="utf-8") as f:
        rec = json.load(f)
    with open(os.path.join(out_dir, "page-log.json"), encoding="utf-8") as f:
        page = json.load(f)
    vdir = os.path.join(PROJECT, "results", "rig", "videos", rec["video"])
    truth = rt.read_truth(os.path.join(vdir, f"{rec['video']}-truth.csv"))
    with open(os.path.join(vdir, f"{rec['video']}-events.json"), encoding="utf-8") as f:
        events = json.load(f)
    meta = rt.read_meta(vdir)
    return out_dir, rec, page, truth, events, meta


def unwrap(log):
    """Give each log row its video pass (the fake camera loops every 1,050 frames)."""
    p, prev = 0, None
    for r in log:
        c = r["code"]
        if c is None or c < 0:
            r["pass"] = None
            continue
        if prev is not None and c < prev - 500:
            p += 1
        r["pass"] = p
        prev = c
    return log


def fit_lag(rows, truth, ks):
    """k (frames the drawn grab point trails the true pinch point) and a constant offset."""
    n = np.array([r["code"] for r in rows], dtype=float)
    g = np.array([r["grab_pt"] for r in rows], dtype=float)
    tx = np.array([t["pinch_px"] if t["pinch_px"] != "" else np.nan for t in truth], dtype=float)
    ty = np.array([t["pinch_py"] if t["pinch_py"] != "" else np.nan for t in truth], dtype=float)
    idx = np.arange(len(truth), dtype=float)
    curve = []
    for k in ks:
        px = np.interp(n - k, idx, tx)
        py = np.interp(n - k, idx, ty)
        d = np.stack([g[:, 0] - px, g[:, 1] - py], -1)
        ok = np.isfinite(d).all(1)
        if ok.sum() < 10:
            continue
        off = d[ok].mean(0)
        rms = float(np.sqrt(((d[ok] - off) ** 2).sum(1).mean()))
        curve.append((float(k), rms, off.tolist()))
    if not curve:
        return None
    best = min(curve, key=lambda c: c[1])
    return {"k": best[0], "rms_px": round(best[1], 2), "offset_px": [round(v, 2) for v in best[2]],
            "curve": [(round(a, 3), round(b, 2)) for a, b, _ in curve if abs(a - round(a)) < 1e-9]}


def main(run):
    out_dir, rec, page, truth, events, meta = load(run)
    log = unwrap(page["log"])
    motion = meta["motion"]
    nT = len(truth)
    summary = {"run": run, "video": rec["video"], "motion": motion, "cpu": rec["cpu"], "delegate": rec["delegate"],
               "validity": rec["validity"], "page_status": rec.get("pageStatus"), "startup": rec.get("startup"),
               "screenshots": len(rec.get("shots", []))}

    # ---- speed
    ts = np.array([r["t"] for r in log])
    dur = (ts[-1] - ts[0]) / 1000 if len(ts) > 1 else 0
    fps = (len(log) - 1) / dur if dur > 0 else 0
    per_s = np.histogram(ts, bins=np.arange(ts[0], ts[-1] + 1000, 1000))[0] if len(ts) > 1 else []
    codes0 = sorted({r["code"] for r in log if r["pass"] == 0})
    worked_share = len(codes0) / (codes0[-1] - codes0[0] + 1) if codes0 else None
    caps = [r["done_at"] - r["cap"] for r in log if r.get("cap") is not None]
    summary["speed"] = {
        "pictures": len(log), "seconds": round(dur, 2), "pictures_per_s": round(fps, 2),
        "pictures_per_s_min_full_second": int(per_s[:-1].min()) if len(per_s) > 2 else None,
        "total_ms_median": round(pct([r["total_ms"] for r in log], 50), 2), "total_ms_p90": round(pct([r["total_ms"] for r in log], 90), 2),
        "total_ms_max": round(max(r["total_ms"] for r in log), 2),
        "face_ms_median": round(pct([r["face_ms"] for r in log], 50), 2), "hand_ms_median": round(pct([r["hand_ms"] for r in log], 50), 2),
        "face_ms_p90": round(pct([r["face_ms"] for r in log], 90), 2), "hand_ms_p90": round(pct([r["hand_ms"] for r in log], 90), 2),
        "draw_ms_median": round(pct([r["draw_ms"] for r in log], 50), 2), "snap_ms_median": round(pct([r["snap_ms"] for r in log], 50), 2),
        "code_ms_median": round(pct([r["code_ms"] for r in log], 50), 2),
        "camera_frames_worked_share": round(worked_share, 3) if worked_share else None,
        "capture_to_drawn_ms_median": round(pct(caps, 50), 1) if caps else None,
        "capture_to_drawn_ms_p90": round(pct(caps, 90), 1) if caps else None,
        "frame_code_unread": sum(1 for r in log if r["code"] is None or r["code"] < 0),
    }
    # r18 (version 3): hand tracker looks, its own time in the worker, the machine's load, the load size
    hw = [r["hw_ms"] for r in log if r.get("hw_ms") is not None]
    summary["speed"]["hand_tracker_ran_share"] = round(float(np.mean([r.get("hrun", 1) for r in log])), 3)
    summary["speed"]["hand_worker_ms_median"] = round(pct(hw, 50), 2) if hw else None
    summary["machine"] = {"busy_before_pct": rec.get("machineBusyBeforePct"), "busy_median_pct": rec.get("machineBusyMedianPct"),
                          "busy_max_pct": rec.get("machineBusyMaxPct")}
    summary["options"] = page.get("options")
    ld = page.get("load") or {}
    summary["load"] = {k: ld.get(k) for k in ("firstGlassesAt", "handReadyAt", "handInitMs", "bytesToFirstGlasses", "bytesAll", "error")}
    summary["loop_errors"] = page.get("loopErrors")
    summary["hand_error"] = page.get("handError")

    # ---- join with truth (first pass only)
    rows = [r for r in log if r["pass"] == 0 and 0 <= r["code"] < nT]
    for r in rows:
        t = truth[r["code"]]
        r["truth"] = t
    with open(os.path.join(out_dir, "frames.csv"), "w", newline="", encoding="utf-8") as f:
        w = csv.writer(f)
        w.writerow(["i", "t", "code", "state", "ev", "face", "hand", "r", "pinch_x", "pinch_y", "grab_x", "grab_y", "anchor_x", "anchor_y",
                    "total_ms", "face_ms", "hand_ms", "truth_phase", "truth_event", "truth_c", "truth_pinch_x", "truth_pinch_y", "truth_eye_dist"])
        for r in rows:
            t = r["truth"]
            w.writerow([r["i"], r["t"], r["code"], r["state"], r["ev"] or "", r["face"], r["hand"], r["r"],
                        *(r["pinch"] or ["", ""]), *(r["grab_pt"] or ["", ""]), *(r["anchor"] or ["", ""]),
                        r["total_ms"], r["face_ms"], r["hand_ms"], t["phase"], t["event"], t["pinch_c"], t["pinch_px"], t["pinch_py"], t["eye_dist_px"]])

    # ---- events
    grabs = [r for r in rows if r["ev"] == "grab"]
    ev_out = []
    windows = []
    for e in events:
        lo, hi = e["start_frame"], e["end_frame"]
        in_ev = [r for r in rows if lo <= r["code"] <= hi]
        d = {"event": e["event"], "frames": [lo, hi], "worked_pictures": len(in_ev),
             "states_seen": sorted({r["state"] for r in in_ev}), "hand_found_share": round(np.mean([r["hand"] for r in in_ev]), 3) if in_ev else None}
        if motion.startswith("touch"):
            d["grabs"] = sum(1 for r in in_ev if r["ev"] == "grab")
            d["grips"] = sum(1 for r in in_ev if r["ev"] == "grip")   # r18: GRIP entries (glasses stay on the face) are counted too
            d["armed"] = any(r["state"] == "ARMED" for r in in_ev)
            ev_out.append(d)
            continue
        arrive, g_t, rel_t = e["arrive_frame"], e["grab_frame"], e["release_frame"]
        windows.append((arrive - 5, rel_t))
        g = [r for r in in_ev if r["ev"] == "grab" and arrive - 5 <= r["code"] <= rel_t]
        d["grab_logged_frame"] = g[0]["code"] if g else None
        d["grab_delay_frames"] = (g[0]["code"] - g_t) if g else None
        span = [r for r in rows if g_t + 10 <= r["code"] <= rel_t - 1]
        held = sum(1 for r in span if r["state"] in ("HELD", "GRIP"))  # r18: GRIP (closed on the hinge, glasses still on the face) counts as held
        d["held_share"] = round(held / len(span), 3) if span else None
        d["grab_ok"] = bool(g) and d["held_share"] is not None and d["held_share"] >= 0.9
        after = [r for r in rows if rel_t <= r["code"] <= rel_t + 15]
        free = any(r["ev"] == "release-free" for r in in_ev)
        on = [r for r in after if r["state"] == "ON_FACE"]
        rel = [r for r in in_ev if r["ev"] == "release-face"]
        d["release_logged_frame"] = rel[0]["code"] if rel else None
        d["release_delay_frames"] = (rel[0]["code"] - rel_t) if rel else None
        d["on_face_frame"] = on[0]["code"] if on else None
        d["put_back_ok"] = bool(on) and not free and bool(rel)
        d["went_free"] = free
        ev_out.append(d)
    summary["events"] = ev_out
    if motion.startswith("touch"):
        false_grabs = len(grabs)
    else:
        false_grabs = sum(1 for r in grabs if not any(a <= r["code"] <= b for a, b in windows))
    summary["false_grabs"] = false_grabs
    summary["grabs_ok"] = sum(1 for d in ev_out if d.get("grab_ok"))
    summary["put_back_ok"] = sum(1 for d in ev_out if d.get("put_back_ok"))

    # ---- sync while HELD
    sync_rows = []
    for d in ev_out:
        if d.get("grab_logged_frame") is None:
            continue
        lo, hi = d["frames"]
        for r in rows:
            if lo <= r["code"] <= hi and r["state"] == "HELD" and r["grab_pt"] and r["code"] >= d["grab_logged_frame"] + 5 \
                    and r["truth"]["hand_shown"] == 1 and r["truth"]["pinch_px"] != "":
                sync_rows.append(r)
    if sync_rows:
        dist = [math.hypot(r["grab_pt"][0] - r["truth"]["pinch_px"], r["grab_pt"][1] - r["truth"]["pinch_py"]) for r in sync_rows]
        dist_s = [dd / r["truth"]["eye_dist_px"] for dd, r in zip(dist, sync_rows)]
        det = [math.hypot(r["pinch"][0] - r["truth"]["pinch_px"], r["pinch"][1] - r["truth"]["pinch_py"]) for r in sync_rows if r["pinch"]]
        gd = [math.hypot(r["grab_pt"][0] - r["pinch"][0], r["grab_pt"][1] - r["pinch"][1]) for r in sync_rows if r["pinch"]]
        lag = fit_lag(sync_rows, truth, np.arange(-5, 10.001, 0.125))
        summary["sync"] = {
            "held_pictures": len(sync_rows),
            "grab_point_to_true_pinch_px": {"median": round(pct(dist, 50), 2), "p90": round(pct(dist, 90), 2), "max": round(max(dist), 2)},
            "as_share_of_eye_distance": {"median": round(pct(dist_s, 50), 3), "p90": round(pct(dist_s, 90), 3)},
            "detected_pinch_to_true_pinch_px": {"median": round(pct(det, 50), 2), "p90": round(pct(det, 90), 2)} if det else None,
            "grab_point_to_detected_pinch_px": {"median": round(pct(gd, 50), 2), "p90": round(pct(gd, 90), 2)} if gd else None,
            "lag_fit": lag,
        }
    else:
        summary["sync"] = None

    # ---- screenshots: picture delay and sheet
    shots = rec.get("shots", [])
    layout = meta["code"]["layout"]
    vw, vh = rec["viewport"]["w"], rec["viewport"]["h"]
    by_code = {}
    for r in rows:
        by_code.setdefault(r["code"], r)
    delays, shot_rows = [], []
    for s in shots:
        img = cv2.imread(os.path.join(PROJECT, s["file"]))
        if img is None:
            continue
        gray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)
        shown, _ = rt.decode(gray, rt.Mapping(0, 0, 1, 1, False), layout)
        ref, _ = rt.decode(gray, rt.Mapping(vw - 320, vh - 240, 0.5, 0.5, False), layout)
        if shown is not None and ref is not None:
            dd = (ref - shown) % 1050
            if dd > 525:
                dd -= 1050
            delays.append(dd)
        shot_rows.append({"shot": s["n"], "shown": shown, "ref": ref, "img": img})
    summary["picture_delay_frames"] = {"screenshots_read": len(delays), "median": pct(delays, 50), "p90": pct(delays, 90),
                                       "min": min(delays) if delays else None, "max": max(delays) if delays else None}

    # sheet: screenshots whose shown frame is in event 1 or 3 (pinch) / events 1 and 4 (touch)
    pick_events = [1, 4] if motion.startswith("touch") else [1, 3]
    spans = [(e["start_frame"], e["end_frame"]) for e in events if e["event"] in pick_events]
    chosen = [s for s in shot_rows if s["shown"] is not None and any(a <= s["shown"] <= b for a, b in spans)]
    if len(chosen) > 20:
        step = len(chosen) / 20
        chosen = [chosen[int(i * step)] for i in range(20)]
    tiles = []
    for s in chosen:
        tile = s["img"][0:480, 0:640].copy()
        t = truth[s["shown"]]
        if t["pinch_px"] != "":
            x, y = int(round(t["pinch_px"])), int(round(t["pinch_py"]))
            cv2.drawMarker(tile, (x, y), (0, 255, 0), cv2.MARKER_CROSS, 18, 2)
        r = by_code.get(s["shown"])
        label = f"f{s['shown']} {t['phase']}"
        if r is not None:
            label += f" {r['state']}"
            if r["grab_pt"]:
                cv2.circle(tile, (int(round(r["grab_pt"][0])), int(round(r["grab_pt"][1]))), 9, (0, 0, 255), 2)
        cv2.rectangle(tile, (0, 450), (640, 480), (0, 0, 0), -1)
        cv2.putText(tile, label, (6, 472), cv2.FONT_HERSHEY_SIMPLEX, 0.7, (255, 255, 255), 2)
        tiles.append(cv2.resize(tile, (320, 240), interpolation=cv2.INTER_AREA))
    if tiles:
        cols = 5
        while len(tiles) % cols:
            tiles.append(np.zeros_like(tiles[0]))
        sheet = np.vstack([np.hstack(tiles[i:i + cols]) for i in range(0, len(tiles), cols)])
        cv2.imwrite(os.path.join(out_dir, "sheet.png"), sheet)
    summary["sheet_tiles"] = len(chosen)

    # ---- verdicts (limits of the write-up, section 4)
    v = {}
    sp = summary["speed"]
    if motion == "pinch":
        v["L1 grabs 5/5 and put back 5/5"] = summary["grabs_ok"] == 5 and summary["put_back_ok"] == 5
    if motion == "pinch-p2":   # r18: fresh straight video with another hand path, reported beside L1
        v["L1 (fresh straight video) grabs 5/5 and put back 5/5"] = summary["grabs_ok"] == 5 and summary["put_back_ok"] == 5
    if motion.startswith("pinch-turn"):
        v["L2 turned: grabs >= 4/5 and put back >= 4/5"] = summary["grabs_ok"] >= 4 and summary["put_back_ok"] >= 4
    v["L3 false grabs = 0"] = false_grabs == 0
    if summary["sync"]:
        g = summary["sync"]["grab_point_to_true_pinch_px"]
        v["L4 sync median <= 12 px and p90 <= 25 px"] = g["median"] <= LIM["sync_median_px"] and g["p90"] <= LIM["sync_p90_px"]
        lagk = summary["sync"]["lag_fit"]["k"] if summary["sync"]["lag_fit"] else None
        v["L5 delay of glasses behind hand within +-0.5 frame"] = lagk is not None and abs(lagk) <= LIM["lag_abs_frames"]
    if delays:
        v["L6 picture delay median <= 2 frames"] = summary["picture_delay_frames"]["median"] <= LIM["picture_delay_median"]
    if rec["cpu"] == 1:
        v["L7 >= 25 pictures/s and whole picture median <= 33 ms"] = sp["pictures_per_s"] >= LIM["fps_min"] and sp["total_ms_median"] <= LIM["total_ms_median_max"]
    elif run.startswith(("P1", "N1", "T1", "R1", "R2", "S4", "C1", "C4", "V2")):
        v[f"L8 slowed {rec['cpu']}x: >= 15 pictures/s"] = sp["pictures_per_s"] >= LIM["fps_min_slowed"]
    summary["verdicts"] = {k: ("PASS" if ok else "FAIL") for k, ok in v.items()}
    if rec["cpu"] != 1 and not run.startswith(("P1", "N1", "T1", "R1", "R2", "S4", "C1", "C4", "V2")):
        summary["verdicts"]["L8"] = "REMOVED by the owner's decision of 2026-12-11 14:20; not judged"
    with open(os.path.join(out_dir, "summary.json"), "w", encoding="utf-8") as f:
        json.dump(summary, f, indent=2)
    short = {k: summary[k] for k in ("run", "validity", "page_status", "grabs_ok", "put_back_ok", "false_grabs", "picture_delay_frames", "verdicts")}
    print(json.dumps(short, indent=1))
    print(json.dumps(summary["speed"], indent=1))
    if summary["sync"]:
        print(json.dumps({k: summary["sync"][k] for k in summary["sync"] if k != "lag_fit"}, indent=1))
        lf = summary["sync"]["lag_fit"]
        print("lag fit:", json.dumps({k: lf[k] for k in ("k", "rms_px", "offset_px")} if lf else None))
    for d in ev_out:
        print(json.dumps(d))


if __name__ == "__main__":
    if len(sys.argv) != 2:
        print(__doc__)
        sys.exit(2)
    main(sys.argv[1])
