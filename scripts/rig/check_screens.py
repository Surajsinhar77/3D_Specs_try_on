"""Stage 2 check: read the frame code in each camera-page screenshot and draw the ground truth.

Usage (needs numpy and opencv, so run without -I):
    C:\\Python313\\python.exe check_screens.py results/rig/fake-camera/VIDEO_NAME

For each screenshot listed in shots.json: the two video boxes' positions come from the
page (rects, in CSS pixels, times the device pixel ratio). The frame code is decoded in the
box as delivered and in the mirrored box; the ground-truth points of the decoded frame are
drawn in both boxes; the result is saved as check_shot_NN.png. Prints, per shot, the frame
numbers read and, from the first and last shots, the rate at which the fake camera plays.
"""
import json
import os
import sys

import cv2

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from rig_tools import Mapping, decode, draw_truth, read_meta, read_truth  # noqa: E402

PROJECT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))


def main():
    if len(sys.argv) < 2:
        print(__doc__)
        return 2
    shots_dir = sys.argv[1]
    with open(os.path.join(shots_dir, "shots.json"), encoding="utf-8") as handle:
        record = json.load(handle)
    video_dir = os.path.join(PROJECT, "results", "rig", "videos", record["video"])
    meta = read_meta(video_dir)
    layout = meta["code"]["layout"]
    truth = read_truth(os.path.join(video_dir, f"{record['video']}-truth.csv"))
    readings = []
    for shot in record["shots"]:
        image = cv2.imread(os.path.join(shots_dir, shot["file"]))
        gray = cv2.cvtColor(image, cv2.COLOR_BGR2GRAY)
        dpr = shot["status"]["dpr"]
        found = {}
        for key, mirrored in (("raw", False), ("mirror", True)):
            r = shot["status"]["rects"][key]
            mapping = Mapping(ox=r["x"] * dpr, oy=r["y"] * dpr, sx=r["w"] * dpr / meta["width"],
                              sy=r["h"] * dpr / meta["height"], mirrored=mirrored)
            number, copies = decode(gray, mapping, layout)
            found[key] = (number, {k: v[1] for k, v in copies.items()})
            if number is not None and number < len(truth):
                draw_truth(image, truth[number], mapping, cv2)
        cv2.imwrite(os.path.join(shots_dir, "check_" + shot["file"]), image)
        raw_n, mir_n = found["raw"][0], found["mirror"][0]
        readings.append((shot["ms_before"], shot["ms_after"], raw_n, mir_n))
        print(f"{shot['file']}: taken {shot['ms_before']}-{shot['ms_after']} ms after opening; "
              f"frame as delivered {raw_n} {found['raw'][1]}; mirrored {mir_n} {found['mirror'][1]}")
    good = [r for r in readings if r[2] is not None]
    if len(good) >= 2:
        (t0, _, n0, _), (t1, _, n1, _) = good[0], good[-1]
        frames = (n1 - n0) % meta["frames"]
        print(f"frames advanced {frames} in {(t1 - t0) / 1000:.2f} s between first and last readable shot: "
              f"{frames / ((t1 - t0) / 1000):.1f} frames a second (the file is {meta['fps']} a second); "
              "this counts whole loops only if the gap is shorter than the video")
    same = sum(1 for r in readings if r[2] is not None and r[2] == r[3])
    print(f"readable as delivered: {len(good)} of {len(readings)}; both boxes gave the same frame: {same}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
