"""Minimal glTF 2.0 binary (.glb) reader and writer for r21 (no extra packages: numpy only).

read_glb(path) -> dict with 'json', 'bin', and 'parts': a list of dicts, one per mesh primitive
    placed in world space: {name, node, mesh, material, material_name, positions (N,3) float64
    in the file's units (metres by the glTF rule), triangles (M,3) int64}
write_glb(path, parts, materials, extensions_used) writes a glb with one node per part.
    parts: [{name, positions (N,3), triangles (M,3), normals (N,3) or None, material (index)}]
    materials: list of glTF material dicts (written as given)

Supports: node trees with matrix or TRS, float/normalized-int vertex positions (incl.
KHR_mesh_quantization), uint8/16/32 indices, non-indexed triangles. Not supported (raises):
Draco, meshopt, sparse accessors, non-triangle modes.
"""
import json
import struct

import numpy as np

COMPONENT = {5120: np.int8, 5121: np.uint8, 5122: np.int16, 5123: np.uint16, 5125: np.uint32, 5126: np.float32}
NCOMP = {"SCALAR": 1, "VEC2": 2, "VEC3": 3, "VEC4": 4, "MAT4": 16}


def _read_accessor(gj, binbuf, index):
    acc = gj["accessors"][index]
    if "sparse" in acc:
        raise ValueError("sparse accessor not supported")
    bv = gj["bufferViews"][acc["bufferView"]]
    dtype = np.dtype(COMPONENT[acc["componentType"]])
    n = NCOMP[acc["type"]]
    count = acc["count"]
    offset = bv.get("byteOffset", 0) + acc.get("byteOffset", 0)
    stride = bv.get("byteStride", 0) or dtype.itemsize * n
    raw = np.frombuffer(binbuf, dtype=np.uint8, count=stride * (count - 1) + dtype.itemsize * n, offset=offset)
    out = np.empty((count, n), dtype=dtype)
    for k in range(n):
        start = k * dtype.itemsize
        col = np.lib.stride_tricks.as_strided(raw[start:], shape=(count, dtype.itemsize), strides=(stride, 1))
        out[:, k] = np.frombuffer(col.copy().tobytes(), dtype=dtype)
    out = out.astype(np.float64) if dtype != np.float32 else out.astype(np.float64)
    if acc.get("normalized"):
        info = np.iinfo(dtype)
        out = np.maximum(out / info.max, -1.0)
    return out if n > 1 else out[:, 0]


def _node_matrix(node):
    if "matrix" in node:
        return np.array(node["matrix"], dtype=np.float64).reshape(4, 4).T
    t = np.array(node.get("translation", [0, 0, 0]), dtype=np.float64)
    q = np.array(node.get("rotation", [0, 0, 0, 1]), dtype=np.float64)
    s = np.array(node.get("scale", [1, 1, 1]), dtype=np.float64)
    x, y, z, w = q
    r = np.array([[1 - 2 * (y * y + z * z), 2 * (x * y - z * w), 2 * (x * z + y * w)],
                  [2 * (x * y + z * w), 1 - 2 * (x * x + z * z), 2 * (y * z - x * w)],
                  [2 * (x * z - y * w), 2 * (y * z + x * w), 1 - 2 * (x * x + y * y)]])
    m = np.eye(4)
    m[:3, :3] = r * s[None, :]
    m[:3, 3] = t
    return m


def read_glb(path):
    with open(path, "rb") as f:
        data = f.read()
    magic, version, length = struct.unpack_from("<4sII", data, 0)
    if magic != b"glTF" or version != 2:
        raise ValueError("not a glTF 2.0 binary")
    pos = 12
    gj, binbuf = None, b""
    while pos < length:
        clen, ctype = struct.unpack_from("<II", data, pos)
        chunk = data[pos + 8: pos + 8 + clen]
        if ctype == 0x4E4F534A:
            gj = json.loads(chunk.decode("utf-8"))
        elif ctype == 0x004E4942:
            binbuf = chunk
        pos += 8 + clen
    for ext in gj.get("extensionsRequired", []):
        if ext in ("KHR_draco_mesh_compression", "EXT_meshopt_compression"):
            raise ValueError(f"{ext} not supported")
    parts = []
    scene = gj["scenes"][gj.get("scene", 0)]

    def visit(ni, parent):
        node = gj["nodes"][ni]
        m = parent @ _node_matrix(node)
        if "mesh" in node:
            mesh = gj["meshes"][node["mesh"]]
            for pi, prim in enumerate(mesh["primitives"]):
                if prim.get("mode", 4) != 4:
                    raise ValueError("only triangle primitives supported")
                p = _read_accessor(gj, binbuf, prim["attributes"]["POSITION"])
                p = (np.c_[p, np.ones(len(p))] @ m.T)[:, :3]
                if "indices" in prim:
                    tri = _read_accessor(gj, binbuf, prim["indices"]).astype(np.int64).reshape(-1, 3)
                else:
                    tri = np.arange(len(p)).reshape(-1, 3)
                if np.linalg.det(m[:3, :3]) < 0:
                    tri = tri[:, ::-1]
                mi = prim.get("material")
                mname = gj["materials"][mi].get("name", f"mat{mi}") if mi is not None else None
                parts.append({"name": f"{node.get('name', ni)}/{mesh.get('name', node['mesh'])}/{pi}",
                              "node": node.get("name", str(ni)), "mesh": mesh.get("name", str(node["mesh"])),
                              "material": mi, "material_name": mname,
                              "positions": p, "triangles": tri})
        for c in node.get("children", []):
            visit(c, m)

    for ni in scene["nodes"]:
        visit(ni, np.eye(4))
    return {"json": gj, "bin": binbuf, "parts": parts}


def vertex_normals(positions, triangles):
    n = np.zeros_like(positions)
    v = positions[triangles]
    fn = np.cross(v[:, 1] - v[:, 0], v[:, 2] - v[:, 0])
    for k in range(3):
        np.add.at(n, triangles[:, k], fn)
    ln = np.linalg.norm(n, axis=1, keepdims=True)
    ln[ln == 0] = 1
    return n / ln


def write_glb(path, parts, materials, extensions_used=(), asset_note="r21 frame3d"):
    bin_chunks = []
    offset = 0
    gj = {"asset": {"version": "2.0", "generator": asset_note}, "scene": 0, "scenes": [{"nodes": []}],
          "nodes": [], "meshes": [], "accessors": [], "bufferViews": [], "materials": materials}
    if extensions_used:
        gj["extensionsUsed"] = sorted(set(extensions_used))

    def add_view(arr, target):
        nonlocal offset
        b = arr.tobytes()
        pad = (-len(b)) % 4
        gj["bufferViews"].append({"buffer": 0, "byteOffset": offset, "byteLength": len(b), "target": target})
        bin_chunks.append(b + b"\x00" * pad)
        offset += len(b) + pad
        return len(gj["bufferViews"]) - 1

    for i, part in enumerate(parts):
        p = np.asarray(part["positions"], dtype=np.float32)
        t = np.asarray(part["triangles"], dtype=np.uint32).reshape(-1)
        nrm = part.get("normals")
        if nrm is None:
            nrm = vertex_normals(p.astype(np.float64), np.asarray(part["triangles"]).reshape(-1, 3))
        nrm = np.asarray(nrm, dtype=np.float32)
        pv = add_view(p, 34962)
        gj["accessors"].append({"bufferView": pv, "componentType": 5126, "count": len(p), "type": "VEC3",
                                "min": p.min(0).tolist(), "max": p.max(0).tolist()})
        pa = len(gj["accessors"]) - 1
        nv = add_view(nrm, 34962)
        gj["accessors"].append({"bufferView": nv, "componentType": 5126, "count": len(nrm), "type": "VEC3"})
        na = len(gj["accessors"]) - 1
        iv = add_view(t, 34963)
        gj["accessors"].append({"bufferView": iv, "componentType": 5125, "count": len(t), "type": "SCALAR"})
        ia = len(gj["accessors"]) - 1
        prim = {"attributes": {"POSITION": pa, "NORMAL": na}, "indices": ia, "mode": 4}
        if part.get("material") is not None:
            prim["material"] = part["material"]
        gj["meshes"].append({"name": part["name"], "primitives": [prim]})
        gj["nodes"].append({"name": part["name"], "mesh": len(gj["meshes"]) - 1})
        gj["scenes"][0]["nodes"].append(len(gj["nodes"]) - 1)
    binbuf = b"".join(bin_chunks)
    gj["buffers"] = [{"byteLength": len(binbuf)}]
    js = json.dumps(gj, separators=(",", ":")).encode("utf-8")
    js += b" " * ((-len(js)) % 4)
    total = 12 + 8 + len(js) + 8 + len(binbuf)
    with open(path, "wb") as f:
        f.write(struct.pack("<4sII", b"glTF", 2, total))
        f.write(struct.pack("<II", len(js), 0x4E4F534A))
        f.write(js)
        f.write(struct.pack("<II", len(binbuf), 0x004E4942))
        f.write(binbuf)
    return total
