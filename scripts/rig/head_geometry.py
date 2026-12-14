"""Head-scan landmarks for the try-on rig, in the scan's own units.

Usage (needs numpy and opencv, which `-I` hides on this PC, so run without -I):
    C:\\Python313\\python.exe head_geometry.py [--ears EAR.json] [--out OUT.json]

What it does:
  1. Reads LeePerrySmith.glb (positions, texture coordinates, triangles).
  2. Eye centres: finds the two small red marker dots on the eyelids in Map-COL.jpg (the
     scan's own markers), and maps each dot's texture position to the 3D point of the
     mesh surface under it (the triangle that holds it in texture space, by barycentric
     weights). three.js loads the colour map with flipY, so image pixel (px, py) is
     texture coordinate (px / W, 1 - py / H).
  3. Nose bridge: the deepest point of the face's centre line between the brow and the
     nose tip (the point a front-facing camera sees nearest the back, on the midline).
  4. Ear rest points: read from EAR.json if given (made by the picking step from side
     views), else left out.
  5. Writes everything to OUT.json (default results/rig/landmarks/landmarks.json) and
     prints it.
"""
import json
import os
import struct
import sys

import cv2
import numpy as np

PROJECT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
MODEL_DIR = os.path.join(PROJECT, "work", "downloads", "leeperrysmith")


def read_glb(path):
    with open(path, "rb") as handle:
        data = handle.read()
    offset = 12
    doc = binary = None
    while offset < len(data):
        length, kind = struct.unpack_from("<I4s", data, offset)
        body = data[offset + 8: offset + 8 + length]
        if kind == b"JSON":
            doc = json.loads(body.decode("utf-8"))
        elif kind == b"BIN\x00":
            binary = body
        offset += 8 + length
    views = doc["bufferViews"]

    def accessor(index):
        acc = doc["accessors"][index]
        view = views[acc["bufferView"]]
        start = view.get("byteOffset", 0) + acc.get("byteOffset", 0)
        width = {"SCALAR": 1, "VEC2": 2, "VEC3": 3}[acc["type"]]
        kind = {5126: np.float32, 5125: np.uint32, 5123: np.uint16}[acc["componentType"]]
        count = acc["count"] * width
        values = np.frombuffer(binary, dtype=kind, count=count, offset=start)
        return values.reshape(-1, width) if width > 1 else values

    prim = doc["meshes"][0]["primitives"][0]
    positions = accessor(prim["attributes"]["POSITION"]).astype(np.float64)
    uvs = accessor(prim["attributes"]["TEXCOORD_0"]).astype(np.float64)
    triangles = accessor(prim["indices"]).astype(np.int64).reshape(-1, 3)
    return positions, uvs, triangles


def red_dots(image_path):
    """Centres (px, py) of the two small saturated red dots near the eyes, sorted by x."""
    image = cv2.imread(image_path)
    b, g, r = [image[:, :, i].astype(np.int32) for i in range(3)]
    mask = ((r > 180) & (r - g > 90) & (r - b > 90)).astype(np.uint8)
    count, labels, stats, centroids = cv2.connectedComponentsWithStats(mask)
    found = []
    for label in range(1, count):
        area = stats[label, cv2.CC_STAT_AREA]
        cx, cy = centroids[label]
        found.append((float(cx), float(cy), int(area)))
    print("red blobs (x, y, area):", [(round(x, 1), round(y, 1), a) for x, y, a in found])
    # The eye markers are the two blobs in the eye band (upper middle of the map).
    eyes = [f for f in found if 250 < f[1] < 360 and 350 < f[0] < 700 and f[2] >= 4]
    eyes.sort(key=lambda f: f[0])
    return eyes, image.shape[1], image.shape[0]


def uv_to_surface(target_uv, positions, uvs, triangles):
    """3D surface points whose texture coordinate is target_uv (one per triangle holding it)."""
    a = uvs[triangles[:, 0]]
    b = uvs[triangles[:, 1]]
    c = uvs[triangles[:, 2]]
    v0 = b - a
    v1 = c - a
    v2 = target_uv[None, :] - a
    d00 = (v0 * v0).sum(1)
    d01 = (v0 * v1).sum(1)
    d11 = (v1 * v1).sum(1)
    d20 = (v2 * v0).sum(1)
    d21 = (v2 * v1).sum(1)
    denom = d00 * d11 - d01 * d01
    ok = np.abs(denom) > 1e-14
    w1 = np.where(ok, (d11 * d20 - d01 * d21) / np.where(ok, denom, 1), -1)
    w2 = np.where(ok, (d00 * d21 - d01 * d20) / np.where(ok, denom, 1), -1)
    w0 = 1 - w1 - w2
    inside = (w0 >= -1e-9) & (w1 >= -1e-9) & (w2 >= -1e-9)
    hits = []
    for index in np.nonzero(inside)[0]:
        tri = triangles[index]
        point = (w0[index] * positions[tri[0]] + w1[index] * positions[tri[1]]
                 + w2[index] * positions[tri[2]])
        hits.append((int(index), point))
    return hits


def nose_bridge(positions, eye_r, eye_l):
    """Deepest midline point between brow and nose tip, as seen from the front (+z)."""
    mid = (eye_r + eye_l) / 2
    eye_gap = np.linalg.norm(eye_r - eye_l)
    band = np.abs(positions[:, 0] - mid[0]) < 0.04 * eye_gap
    front = positions[:, 2] > mid[2] - 0.3 * eye_gap
    line = positions[band & front]
    # Profile of the midline: for each height, the most forward point (largest z).
    heights = np.linspace(mid[1] - 0.9 * eye_gap, mid[1] + 0.6 * eye_gap, 61)
    step = heights[1] - heights[0]
    profile = []
    for height in heights:
        near = line[np.abs(line[:, 1] - height) < step]
        if len(near):
            best = near[np.argmax(near[:, 2])]
            profile.append(best)
    profile = np.array(profile)
    tip = profile[np.argmax(profile[:, 2])]          # nose tip: the most forward point
    above = profile[(profile[:, 1] > tip[1]) & (profile[:, 1] < mid[1] + 0.6 * eye_gap)]
    bridge = above[np.argmin(above[:, 2])]           # deepest point above the tip
    return bridge, tip, profile


def main():
    ears_file = None
    out_file = os.path.join(PROJECT, "results", "rig", "landmarks", "landmarks.json")
    arguments = sys.argv[1:]
    if "--ears" in arguments:
        ears_file = arguments[arguments.index("--ears") + 1]
    if "--out" in arguments:
        out_file = arguments[arguments.index("--out") + 1]

    positions, uvs, triangles = read_glb(os.path.join(MODEL_DIR, "LeePerrySmith.glb"))
    print(f"mesh: {len(positions)} points, {len(triangles)} triangles")
    print("bounds min", positions.min(0).round(4), "max", positions.max(0).round(4))

    dots, width, height = red_dots(os.path.join(MODEL_DIR, "Map-COL.jpg"))
    if len(dots) != 2:
        print("ERROR: expected 2 eye marker dots, found", len(dots))
        return 1
    eyes = []
    for px, py, area in dots:
        target = np.array([px / width, 1.0 - py / height])
        hits = uv_to_surface(target, positions, uvs, triangles)
        print(f"dot at image ({px:.1f}, {py:.1f}) area {area} -> uv {target.round(4)}; "
              f"{len(hits)} triangle(s): {[h[1].round(4).tolist() for h in hits]}")
        if not hits:
            print("ERROR: no triangle holds this texture point")
            return 1
        eyes.append(hits[0][1])
    # Sort so that "right eye" is the subject's right, which is at smaller x if the face
    # looks toward +z with +y up (x then points to the subject's left).
    eyes.sort(key=lambda p: p[0])
    eye_r, eye_l = eyes
    bridge, tip, profile = nose_bridge(positions, eye_r, eye_l)
    eye_gap = float(np.linalg.norm(eye_r - eye_l))
    result = {
        "units": "scan units (as in the .glb)",
        "eye_r": eye_r.round(5).tolist(),
        "eye_l": eye_l.round(5).tolist(),
        "eye_gap_units": round(eye_gap, 5),
        "bridge": bridge.round(5).tolist(),
        "nose_tip": tip.round(5).tolist(),
        "bounds_min": positions.min(0).round(5).tolist(),
        "bounds_max": positions.max(0).round(5).tolist(),
        "eye_dots_in_colour_map_px": [[round(d[0], 2), round(d[1], 2)] for d in dots],
    }
    if ears_file:
        with open(ears_file, encoding="utf-8") as handle:
            ears = json.load(handle)
        result["ear_r"] = ears["ear_r"]
        result["ear_l"] = ears["ear_l"]
    os.makedirs(os.path.dirname(out_file), exist_ok=True)
    with open(out_file, "w", encoding="utf-8") as handle:
        json.dump(result, handle, indent=2)
    print(json.dumps(result, indent=2))
    print("written:", out_file)
    return 0


if __name__ == "__main__":
    sys.exit(main())
