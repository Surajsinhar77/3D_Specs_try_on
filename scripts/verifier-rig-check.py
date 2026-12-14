"""Claim checker: test what scripts/rig/README.md says "works", from the files it names.

Standard library only, so it runs with -I. Reads only; writes nothing.
Usage: C:\\Python313\\python.exe -I scripts\\verifier-rig-check.py
"""

import csv
import json
import os
import sys

PROJECT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
RIG = os.path.join(PROJECT, "results", "rig")
VIDEOS = ["head-v1-front", "head-v1-dim", "head-v1-side", "head-v1-back"]


def y4m_info(path):
    with open(path, "rb") as handle:
        header = handle.readline()
    size = os.path.getsize(path)
    fields = header.decode("ascii", errors="replace").split()
    width = int([f for f in fields if f.startswith("W")][0][1:])
    height = int([f for f in fields if f.startswith("H")][0][1:])
    frame_bytes = 6 + width * height * 3 // 2  # "FRAME\n" + 4:2:0 picture
    body = size - len(header)
    return header, width, height, frame_bytes, body // frame_bytes, body % frame_bytes


def read_row(handle, frame_start, width, y, x0, count):
    handle.seek(frame_start + 6 + y * width + x0)
    return handle.read(count)


def decode_top_code(handle, frame_start, width, layout, extra):
    top = layout["top"]
    cell = layout["cell"]
    cells = layout["cells"]
    y = top["y"] + extra + cell // 2
    row = read_row(handle, frame_start, width, y, top["x"] + extra, cells * cell)
    values = [1 if row[i * cell + cell // 2] >= 128 else 0 for i in range(cells)]
    bits = values[2:14]
    reverse = values[14:26]
    ok_frame = values[0] == 1 and values[1] == 0 and values[26] == 0 and values[27] == 1
    ok_mirror = bits == reverse[::-1]
    number = 0
    for bit in bits[:11]:
        number = number * 2 + bit
    ok_parity = sum(bits) % 2 == 0
    return number, ok_frame and ok_mirror and ok_parity


def check_video(name):
    folder = os.path.join(RIG, "videos", name)
    y4m = os.path.join(folder, name + ".y4m")
    meta = json.load(open(os.path.join(folder, name + "-meta.json"), encoding="utf-8"))
    header, width, height, frame_bytes, frames, leftover = y4m_info(y4m)
    print(f"\n== {name}")
    print(f"y4m header: {header.strip().decode('ascii', errors='replace')}")
    print(f"size {os.path.getsize(y4m):,} bytes; {frames} whole frames of {width}x{height}; leftover bytes {leftover}")
    layout = meta["code"]["layout"]
    results = {}
    for extra in (0, layout.get("border", 0)):
        right = 0
        wrong = []
        with open(y4m, "rb") as handle:
            for index in range(frames):
                start = len(header) + index * frame_bytes
                number, ok = decode_top_code(handle, start, width, layout, extra)
                if ok and number == index:
                    right += 1
                elif len(wrong) < 5:
                    wrong.append((index, number, ok))
        results[extra] = (right, wrong)
        print(f"top code, cell offset +{extra} px: {right} of {frames} frames decode to their own number; first misses {wrong}")
    rows = list(csv.DictReader(open(os.path.join(folder, name + "-truth.csv"), encoding="utf-8")))
    numbers = [int(r["frame"]) for r in rows]
    print(f"truth.csv: {len(rows)} rows; frames {numbers[0]}..{numbers[-1]}; in order: {numbers == list(range(len(rows)))}")
    first = rows[0]
    mid_x = (float(first["eye_r_px"]) + float(first["eye_l_px"])) / 2
    mid_y = (float(first["eye_r_py"]) + float(first["eye_l_py"])) / 2
    print(f"frame 0: eye mid ({mid_x:.1f}, {mid_y:.1f}) px, eye distance {first['eye_dist_px']} px")
    yaws = [float(r["yaw_deg"]) for r in rows]
    pitches = [float(r["pitch_deg"]) for r in rows]
    rolls = [float(r["roll_deg"]) for r in rows]
    dists = [float(r["eye_dist_px"]) for r in rows]
    print(f"yaw {min(yaws):.1f}..{max(yaws):.1f}; pitch {min(pitches):.1f}..{max(pitches):.1f}; "
          f"roll {min(rolls):.1f}..{max(rolls):.1f}; eye distance {min(dists):.1f}..{max(dists):.1f} px")
    print(f"meta: frames {meta.get('frames')}, fps {meta.get('fps')}, focal {meta['camera']['focal_px']:.1f} px, "
          f"render {meta.get('render_seconds')} s, ffmpeg {meta.get('ffmpeg')}")
    samples = sorted(os.listdir(os.path.join(folder, "samples"))) if os.path.isdir(os.path.join(folder, "samples")) else []
    checks = sorted(os.listdir(os.path.join(folder, "check"))) if os.path.isdir(os.path.join(folder, "check")) else []
    print(f"samples/: {len(samples)} files; check/: {len(checks)} files")


def check_shots():
    path = os.path.join(RIG, "fake-camera", "head-v1-front", "shots.json")
    data = json.load(open(path, encoding="utf-8"))
    print("\n== fake camera, shots.json")
    print("top-level keys:", list(data.keys()))
    shots = data.get("shots", [])
    print(f"shots: {len(shots)}")
    for shot in shots:
        status = shot.get("status", {})
        keys = {k: v for k, v in status.items() if k not in ("settings", "label")}
        print(shot.get("file"), shot.get("ms_before"), shot.get("ms_after"), json.dumps(keys)[:300])
    for key in data:
        if key not in ("shots", "chromeArgs"):
            print(key, json.dumps(data[key])[:400])


def check_other():
    print("\n== other files the README names")
    names = [
        os.path.join(PROJECT, "work", "downloads", "leeperrysmith", "LeePerrySmith_License.txt"),
        os.path.join(PROJECT, "work", "downloads", "RECORD.md"),
        os.path.join(RIG, "landmarks", "landmarks.json"),
        os.path.join(RIG, "fittingbox", "explore", "04_consent_buttons.png"),
        os.path.join(PROJECT, "logs", "find-existing-20261210-234616.txt"),
        os.path.join(PROJECT, "scripts", "rig", "check_video.py"),
        os.path.join(PROJECT, "scripts", "rig", "check_screens.py"),
        os.path.join(PROJECT, "scripts", "rig", "fake-camera-check.js"),
        os.path.join(PROJECT, "scripts", "rig", "session.js"),
        os.path.join(PROJECT, "scripts", "rig", "make-videos.js"),
        os.path.join(PROJECT, "scripts", "rig", "stop-server.ps1"),
        r"D:\personal project\NEXA-3\web\gl\vendor\three.module.min.js",
        r"C:\Users\Lenovo\Documents\windows-retail-app\builds\x64\release\src\ffmpeg.exe",
    ]
    for name in names:
        exists = os.path.exists(name)
        size = os.path.getsize(name) if exists else 0
        print(f"{'YES' if exists else 'NO '} {size:>12,}  {name}")
    licence = names[0]
    if os.path.exists(licence):
        print("licence text:", open(licence, encoding="utf-8", errors="replace").read()[:600].replace("\n", " | "))


def main():
    sys.stdout.reconfigure(errors="replace")
    only = sys.argv[1:] or VIDEOS
    for name in only:
        if name in VIDEOS:
            check_video(name)
    if not sys.argv[1:]:
        check_shots()
        check_other()


if __name__ == "__main__":
    main()
