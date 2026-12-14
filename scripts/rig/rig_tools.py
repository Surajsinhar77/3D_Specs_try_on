"""Shared tools for the try-on rig: read the ground truth, decode the frame-number code,
draw ground-truth points.

A "mapping" says where the source video's picture lies in another picture (for example a
screenshot of a product page): source pixel (x, y) -> (ox + sx * x', oy + sy * y) with
x' = (W - x) when mirrored, else x. For a source frame itself: ox = oy = 0, sx = sy = 1.
"""
import csv
import json
import os

import numpy as np

W, H = 640, 480


def read_truth(csv_path):
    with open(csv_path, newline="", encoding="utf-8") as handle:
        rows = list(csv.DictReader(handle))
    for row in rows:
        for key, value in row.items():
            if key != "segment":
                try:
                    row[key] = float(value)
                except ValueError:
                    row[key] = value   # r15: text columns of the hand videos (hand_phase)
    return rows


def read_meta(video_dir):
    name = os.path.basename(os.path.normpath(video_dir))
    with open(os.path.join(video_dir, f"{name}-meta.json"), encoding="utf-8") as handle:
        return json.load(handle)


class Mapping:
    def __init__(self, ox=0.0, oy=0.0, sx=1.0, sy=1.0, mirrored=False):
        self.ox, self.oy, self.sx, self.sy, self.mirrored = ox, oy, sx, sy, mirrored

    def __call__(self, x, y):
        xx = (W - x) if self.mirrored else x
        return self.ox + self.sx * xx, self.oy + self.sy * y

    def __repr__(self):
        return (f"Mapping(ox={self.ox:.1f}, oy={self.oy:.1f}, sx={self.sx:.4f}, sy={self.sy:.4f}, "
                f"mirrored={self.mirrored})")


def cell_centres(layout, key):
    """Source-pixel centres of the 28 cells of one code copy (top, left or right)."""
    p = layout[key]
    cell = layout["cell"]
    centres = []
    for k in range(layout["cells"]):
        if p["horizontal"]:
            centres.append((p["x"] + k * cell + cell / 2, p["y"] + cell / 2))
        else:
            centres.append((p["x"] + cell / 2, p["y"] + k * cell + cell / 2))
    return centres


def sample(gray, x, y, radius=1):
    xi, yi = int(round(x - 0.5)), int(round(y - 0.5))
    h, w = gray.shape
    if xi - radius < 0 or yi - radius < 0 or xi + radius >= w or yi + radius >= h:
        return None
    return float(gray[yi - radius:yi + radius + 1, xi - radius:xi + radius + 1].mean())


def decode_copy(gray, mapping, layout, key):
    """Frame number read from one copy of the code, or None with a reason."""
    centres = cell_centres(layout, key)
    cell_px = layout["cell"] * min(abs(mapping.sx), abs(mapping.sy))
    radius = 1 if cell_px >= 5 else 0
    values = []
    for x, y in centres:
        v = sample(gray, *mapping(x, y), radius=radius)
        if v is None:
            return None, "outside the picture"
        values.append(v)
    white = (values[0] + values[-1]) / 2
    black = (values[1] + values[-2]) / 2
    if white - black < 40:
        return None, f"guards not clear (white {white:.0f}, black {black:.0f})"
    bits = [1 if v > (white + black) / 2 else 0 for v in values]
    if bits != bits[::-1]:
        return None, "not the same read from both ends"
    data = bits[2:14]
    if sum(data[:11]) % 2 != data[11]:
        return None, "parity wrong"
    number = 0
    for b in data[:11]:
        number = number * 2 + b
    return number, "ok"


def decode(gray, mapping, layout):
    """Frame number from all three copies: (number or None, {copy: (number, reason)})."""
    found = {key: decode_copy(gray, mapping, layout, key) for key in ("top", "left", "right")}
    numbers = [n for n, _ in found.values() if n is not None]
    if not numbers:
        return None, found
    best = max(set(numbers), key=numbers.count)
    return best, found


POINT_COLOURS = {"eye_r": (0, 255, 0), "eye_l": (0, 200, 255), "bridge": (0, 255, 255),
                 "ear_r": (255, 0, 255), "ear_l": (255, 128, 0)}


def draw_truth(image, row, mapping, cv2):
    for key, colour in POINT_COLOURS.items():
        x, y = mapping(row[f"{key}_px"], row[f"{key}_py"])
        hidden = row[f"{key}_visible"] < 0.5
        X, Y = int(round(x)), int(round(y))
        if hidden:
            cv2.circle(image, (X, Y), 4, colour, 1)
        else:
            cv2.line(image, (X - 5, Y), (X + 5, Y), colour, 1)
            cv2.line(image, (X, Y - 5), (X, Y + 5), colour, 1)
    return image
