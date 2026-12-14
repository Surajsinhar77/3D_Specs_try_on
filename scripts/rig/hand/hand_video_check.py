"""r15: events and checks of a hand-over-the-eyes video, from its ground truth and masks.

Usage (needs numpy and opencv; run without -I):
    C:\\Python313\\python.exe scripts\\rig\\hand\\hand_video_check.py NAME [NAME ...]

For each video results/rig/videos/NAME/:
1. Writes NAME-hand-events.json: per hand event, from the truth CSV (not from the meta, whose
   half-zone field was wrong in the first render): first frame the hand is seen, first frame
   it enters the glasses zone, first and last frame an eye point is covered, first frame half
   the zone is covered, the LEAVE frame (first frame after the cover with no hand pixel in
   the zone), the frame the hand is gone from the picture; and the head yaw at the leave frame.
2. Checks every mask file against the truth: hand_px of the truth = white pixels of the mask.
3. Checks that the mask lies on the hand in the video: inside the mask the video frame must
   differ from the same frame of... (not available: no hand-free copy). Instead: the share of
   mask pixels whose colour is skin-like and differs from the background picture.
4. Makes sheet-hand.png: 12 frames of event 1 with the mask outline drawn in green.
"""
import csv
import json
import os
import sys

import cv2
import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, ".."))
sys.path.insert(0, os.path.join(HERE, "..", "measure"))
import mtools as mt  # noqa: E402


def events_from_truth(rows):
    out = []
    for e in sorted({int(r["event"]) for r in rows if int(r["event"]) > 0}):
        ev = [r for r in rows if int(r["event"]) == e]
        n = lambda r: int(r["frame"])  # noqa: E731
        seen = [n(r) for r in ev if int(r["hand_px"]) > 0]
        inz = [n(r) for r in ev if int(r["hand_zone_px"]) > 0]
        eyes = [n(r) for r in ev if int(r["eye_r_covered"]) + int(r["eye_l_covered"]) > 0]
        both = [n(r) for r in ev if int(r["eye_r_covered"]) * int(r["eye_l_covered"]) > 0]
        half = [n(r) for r in ev if float(r["hand_zone_share"]) >= 0.5]
        leave = max(inz) + 1 if inz else None
        out.append({
            "event": e, "rise_start_frame": min(n(r) for r in ev),
            "hand_first_seen_frame": min(seen) if seen else None,
            "zone_enter_frame": min(inz) if inz else None,
            "half_zone_first_frame": min(half) if half else None, "half_zone_last_frame": max(half) if half else None,
            "eyes_covered_first_frame": min(eyes) if eyes else None, "eyes_covered_last_frame": max(eyes) if eyes else None,
            "both_eyes_covered_frames": len(both),
            "leave_frame": leave, "hand_gone_frame": max(seen) + 1 if seen else None,
            "yaw_at_leave_deg": float(rows[leave]["yaw_deg"]) if leave is not None else None,
            "eyes_covered_s": round((max(eyes) - min(eyes) + 1) / 30.0, 3) if eyes else None,
        })
    return out


def main(names):
    for name in names:
        d = os.path.join(mt.VIDEOS, name)
        with open(os.path.join(d, f"{name}-truth.csv"), encoding="utf-8") as f:
            rows = list(csv.DictReader(f))
        events = events_from_truth(rows)
        with open(os.path.join(d, f"{name}-hand-events.json"), "w", encoding="utf-8") as f:
            json.dump({"video": name, "events": events,
                       "leave_definition": "first frame after the cover with no hand pixel inside the glasses zone "
                                           "(centre = eye mid-point, half-width 1.0 S, half-height 0.45 S)"}, f, indent=1)
        print(name, json.dumps(events))
        # masks against the truth
        bad = 0
        checked = 0
        y4m = mt.Y4M(os.path.join(d, f"{name}.y4m"))
        bg = cv2.imread(os.path.join(d, "background.png")).astype(np.int16)
        skin_like = []
        for r in rows:
            k = int(r["frame"])
            path = os.path.join(d, "masks", f"mask_{k:05d}.png")
            has = os.path.exists(path)
            if int(r["hand_px"]) == 0:
                if has:
                    bad += 1
                continue
            checked += 1
            m = cv2.imread(path, cv2.IMREAD_UNCHANGED)
            white = int((m[:, :, 3] > 127).sum()) if m is not None and m.shape[2] == 4 else -1
            if white != int(r["hand_px"]):
                bad += 1
                print(f"  frame {k}: mask has {white} hand pixels, truth says {r['hand_px']}")
            if k % 10 == 0:
                img = y4m.read(k).astype(np.int16)
                inside = m[:, :, 3] > 127
                # differs from the empty room by more than 30 grey levels (the hand covers the room)
                diff = np.abs(img - bg).max(axis=2)
                skin_like.append(float((diff[inside] > 30).mean()))
        print(f"  masks checked {checked}, wrong {bad}; mask pixels that differ from the empty room "
              f"(sampled every 10th frame): min {min(skin_like):.3f} median {np.median(skin_like):.3f}")
        # look sheet of event 1
        ev = events[0]
        picks = list(range(ev["hand_first_seen_frame"], ev["hand_gone_frame"], 4))[:12]
        tiles = []
        for k in picks:
            img = y4m.read(k)
            m = cv2.imread(os.path.join(d, "masks", f"mask_{k:05d}.png"), cv2.IMREAD_UNCHANGED)
            cnts, _ = cv2.findContours((m[:, :, 3] > 127).astype(np.uint8), cv2.RETR_LIST, cv2.CHAIN_APPROX_NONE)
            cv2.drawContours(img, cnts, -1, (0, 255, 0), 1)
            r = rows[k]
            label = f"f{k} {r['hand_phase']} zone {float(r['hand_zone_share']):.2f} eyes {r['eye_r_covered']}{r['eye_l_covered']}"
            cv2.putText(img, label, (8, 470), cv2.FONT_HERSHEY_SIMPLEX, 0.6, (255, 255, 255), 2)
            cv2.putText(img, label, (8, 470), cv2.FONT_HERSHEY_SIMPLEX, 0.6, (0, 0, 0), 1)
            tiles.append(cv2.resize(img, (400, 300)))
        while len(tiles) % 4:
            tiles.append(np.zeros_like(tiles[0]))
        sheet = np.vstack([np.hstack(tiles[i:i + 4]) for i in range(0, len(tiles), 4)])
        out = os.path.join(d, "sheet-hand.png")
        cv2.imwrite(out, sheet)
        print("  sheet", out)


if __name__ == "__main__":
    main(sys.argv[1:])
