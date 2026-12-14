"""Check one rendered test video: decode the frame code and draw the ground truth.

Usage (needs numpy and opencv, which `-I` hides on this PC, so run without -I):
    C:\\Python313\\python.exe check_video.py results/rig/videos/NAME [--y4m-every N]

1. For every sample PNG (samples/frame_NNNNN.png): decodes the frame code (all three
   copies, also on a mirrored copy of the picture), compares it with NNNNN, draws the
   ground-truth points from NAME-truth.csv, and saves check/frame_NNNNN.png.
2. With --y4m-every N: reads every N-th frame from NAME.y4m (the file the fake camera
   plays), decodes its code, and compares with its position in the file.
Prints one line per picture and a summary.
"""
import os
import sys

import cv2
import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from rig_tools import Mapping, W, H, decode, draw_truth, read_meta, read_truth  # noqa: E402


def y4m_frames(path, every):
    """Yield (index, grey picture) for every `every`-th frame of a 4:2:0 .y4m file."""
    with open(path, "rb") as handle:
        header = handle.readline()
        fields = header.split()
        width = int([f for f in fields if f.startswith(b"W")][0][1:])
        height = int([f for f in fields if f.startswith(b"H")][0][1:])
        frame_bytes = width * height * 3 // 2
        index = 0
        while True:
            marker = handle.readline()
            if not marker:
                return
            if index % every == 0:
                data = handle.read(frame_bytes)
                if len(data) < frame_bytes:
                    return
                yield index, np.frombuffer(data[:width * height], np.uint8).reshape(height, width)
            else:
                handle.seek(frame_bytes, 1)
            index += 1


def main():
    if len(sys.argv) < 2:
        print(__doc__)
        return 2
    video_dir = sys.argv[1]
    name = os.path.basename(os.path.normpath(video_dir))
    meta = read_meta(video_dir)
    layout = meta["code"]["layout"]
    truth = read_truth(os.path.join(video_dir, f"{name}-truth.csv"))
    print(f"{name}: {len(truth)} truth rows; variant {meta['variant']}")
    os.makedirs(os.path.join(video_dir, "check"), exist_ok=True)
    wrong = 0
    checked = 0
    samples = sorted(f for f in os.listdir(os.path.join(video_dir, "samples")) if f.endswith(".png"))
    for file_name in samples:
        expected = int(file_name[6:11])
        image = cv2.imread(os.path.join(video_dir, "samples", file_name))
        gray = cv2.cvtColor(image, cv2.COLOR_BGR2GRAY)
        number, found = decode(gray, Mapping(), layout)
        mirrored_number, _ = decode(gray[:, ::-1].copy(), Mapping(mirrored=True, ox=0), layout)
        row = truth[expected]
        draw_truth(image, row, Mapping(), cv2)
        cv2.imwrite(os.path.join(video_dir, "check", file_name), image)
        ok = number == expected and mirrored_number == expected
        wrong += 0 if ok else 1
        checked += 1
        print(f"  {file_name}: code {number} (mirrored picture: {mirrored_number}) "
              f"{'OK' if ok else 'WRONG ' + str(found)}; segment {row['segment']}, yaw {row['yaw_deg']:.1f}, "
              f"pitch {row['pitch_deg']:.1f}, roll {row['roll_deg']:.1f}, eye distance {row['eye_dist_px']:.1f} px")
    if "--y4m-every" in sys.argv:
        every = int(sys.argv[sys.argv.index("--y4m-every") + 1])
        y4m = os.path.join(video_dir, f"{name}.y4m")
        for index, gray in y4m_frames(y4m, every):
            number, found = decode(gray, Mapping(), layout)
            ok = number == index
            wrong += 0 if ok else 1
            checked += 1
            if not ok or index % (every * 10) == 0:
                print(f"  y4m frame {index}: code {number} {'OK' if ok else 'WRONG ' + str(found)}")
    print(f"checked {checked} pictures; wrong {wrong}")
    return 0 if wrong == 0 else 1


if __name__ == "__main__":
    sys.exit(main())
