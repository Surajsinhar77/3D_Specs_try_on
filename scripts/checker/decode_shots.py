"""Checker v2: read the rig frame code in a product's screenshots, independently of r5.

For each b*.jpg / *.png in a folder: find where the camera picture lies (SIFT on the room,
r6's mtools.register, read only), read the frame number, and print the head pose of that
frame from the ground truth. Writes nothing; prints one line per picture.

usage: python decode_shots.py FOLDER [VIDEO_NAME] [MAX_PICTURES]   (default video head-v1-front)
"""
import os
import re
import sys

sys.dont_write_bytecode = True
HERE = os.path.dirname(os.path.abspath(__file__))
PROJECT = os.path.dirname(os.path.dirname(HERE))
sys.path.insert(0, os.path.join(PROJECT, "scripts", "rig", "measure"))
sys.path.insert(0, os.path.join(PROJECT, "scripts", "rig"))

import cv2  # noqa: E402
import mtools  # noqa: E402


def main():
    folder = sys.argv[1]
    name = sys.argv[2] if len(sys.argv) > 2 else "head-v1-front"
    video = mtools.Video(name)
    if "," in folder:  # FOLDER,file1,file2,... : only those pictures
        parts = folder.split(",")
        folder, files = parts[0], parts[1:]
    else:
        files = sorted(f for f in os.listdir(folder)
                       if f.lower().endswith((".jpg", ".png")) and not f.startswith("sheet"))
    if len(sys.argv) > 3:
        files = files[:int(sys.argv[3])]
    print(f"video {name}; {len(files)} pictures in {folder}")
    print("file                 t_s     frame  video_s  segment   yaw    pitch  roll  inliers mirrored")
    for f in files:
        m = re.search(r"_t(\d+)", f)
        t = int(m.group(1)) / 1000 if m else float("nan")
        img = cv2.imread(os.path.join(folder, f))
        if img is None:
            print(f"{f:20s} unreadable")
            continue
        aff, info = mtools.register(img, video)
        if aff is None:
            print(f"{f:20s} {t:6.2f}  no mapping (inliers {info.get('inliers')})")
            continue
        gray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)
        n, copies = mtools.decode_frame(gray, aff, video.layout)
        if n is None:
            print(f"{f:20s} {t:6.2f}  code not read {copies} inliers {info['inliers']}")
            continue
        r = video.rows[n]
        print(f"{f:20s} {t:6.2f}  {n:5d}  {n / 30:6.2f}  {r['segment']:8s} {r['yaw_deg']:6.1f} "
              f"{r['pitch_deg']:6.1f} {r['roll_deg']:5.1f}  {info['inliers']:5d}  {aff.mirrored}")


if __name__ == "__main__":
    main()
