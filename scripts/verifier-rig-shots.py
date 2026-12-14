"""Claim checker: read the frame-number code in the rig's stage-2 screenshots myself.

Standard library only (a small PNG reader with zlib), so it runs with -I. Reads only.
Usage: C:\\Python313\\python.exe -I scripts\\verifier-rig-shots.py shot_00.png shot_06.png ...
Also prints the eye distance per motion segment from the front video's truth file.
"""

import csv
import json
import os
import struct
import sys
import zlib

PROJECT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SHOTS = os.path.join(PROJECT, "results", "rig", "fake-camera", "head-v1-front")
VIDEO = os.path.join(PROJECT, "results", "rig", "videos", "head-v1-front")


def read_png(path):
    data = open(path, "rb").read()
    assert data[:8] == b"\x89PNG\r\n\x1a\n"
    pos = 8
    idat = b""
    while pos < len(data):
        length = struct.unpack(">I", data[pos:pos + 4])[0]
        kind = data[pos + 4:pos + 8]
        body = data[pos + 8:pos + 8 + length]
        if kind == b"IHDR":
            width, height, depth, colour = struct.unpack(">IIBB", body[:10])
        elif kind == b"IDAT":
            idat += body
        pos += 12 + length
    channels = {2: 3, 6: 4, 0: 1, 4: 2}[colour]
    assert depth == 8
    raw = zlib.decompress(idat)
    stride = width * channels
    rows = []
    previous = bytearray(stride)
    pos = 0
    for _ in range(height):
        kind = raw[pos]
        line = bytearray(raw[pos + 1:pos + 1 + stride])
        pos += 1 + stride
        for i in range(stride):
            left = line[i - channels] if i >= channels else 0
            up = previous[i]
            corner = previous[i - channels] if i >= channels else 0
            if kind == 1:
                line[i] = (line[i] + left) & 255
            elif kind == 2:
                line[i] = (line[i] + up) & 255
            elif kind == 3:
                line[i] = (line[i] + ((left + up) >> 1)) & 255
            elif kind == 4:
                p = left + up - corner
                pa, pb, pc = abs(p - left), abs(p - up), abs(p - corner)
                pred = left if pa <= pb and pa <= pc else (up if pb <= pc else corner)
                line[i] = (line[i] + pred) & 255
        rows.append(line)
        previous = line
    return width, height, channels, rows


def grey(rows, channels, x, y):
    line = rows[y]
    return line[x * channels] if channels < 3 else sum(line[x * channels:x * channels + 3]) // 3


def decode(rows, channels, x0, y0, cell=8, cells=28):
    values = [1 if grey(rows, channels, x0 + i * cell + cell // 2, y0 + cell // 2) >= 128 else 0
              for i in range(cells)]
    bits = values[2:14]
    ok = values[0] == 1 and values[1] == 0 and values[26] == 0 and values[27] == 1
    ok = ok and bits == values[14:26][::-1] and sum(bits) % 2 == 0
    number = 0
    for bit in bits[:11]:
        number = number * 2 + bit
    return number if ok else None


def main():
    sys.stdout.reconfigure(errors="replace")
    shots = json.load(open(os.path.join(SHOTS, "shots.json"), encoding="utf-8"))["shots"]
    by_file = {s["file"]: s for s in shots}
    for name in sys.argv[1:]:
        width, height, channels, rows = read_png(os.path.join(SHOTS, name))
        rects = by_file[name]["status"]["rects"]
        found = {}
        for box in ("raw", "mirror"):
            r = rects[box]
            # top strip starts 208 px from the box's left edge, 4 px from its top (layout in meta.json);
            # the strip is centred, so in the mirrored box it starts at the same x
            found[box] = decode(rows, channels, r["x"] + 208, r["y"] + 4)
        print(f"{name}: {width}x{height}; code read raw={found['raw']} mirror={found['mirror']}; "
              f"page framesSeen={by_file[name]['status'].get('framesSeen')}")
    rows = list(csv.DictReader(open(os.path.join(VIDEO, "head-v1-front-truth.csv"), encoding="utf-8")))
    segments = {}
    for row in rows:
        segments.setdefault(row["segment"], []).append(float(row["eye_dist_px"]))
    for name, values in segments.items():
        print(f"segment {name}: eye distance {min(values):.1f} to {max(values):.1f} px")


if __name__ == "__main__":
    main()
