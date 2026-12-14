"""Print the structure of a .glb file (r15, hand model check): nodes with their transforms,
skins and joints, meshes with vertex counts and bounds, materials. Standard library only.

    C:\\Python313\\python.exe -I scripts\\rig\\hand\\inspect_hand_glb.py FILE.glb
"""
import json
import struct
import sys


def main(path):
    with open(path, "rb") as f:
        data = f.read()
    magic, version, length = struct.unpack_from("<4sII", data, 0)
    print(f"file {path}: {len(data)} bytes; magic {magic!r} version {version} length {length}")
    off = 12
    js = None
    while off < len(data):
        clen, ctype = struct.unpack_from("<I4s", data, off)
        print(f"chunk {ctype!r} {clen} bytes")
        if ctype == b"JSON":
            js = json.loads(data[off + 8: off + 8 + clen])
        off += 8 + clen
    print("asset:", js.get("asset"))
    print("scenes:", js.get("scenes"))
    for i, n in enumerate(js.get("nodes", [])):
        keys = {k: n[k] for k in ("translation", "rotation", "scale", "mesh", "skin", "children") if k in n}
        print(f"node {i} {n.get('name')!r} {keys}")
    for i, s in enumerate(js.get("skins", [])):
        print(f"skin {i}: {len(s['joints'])} joints, skeleton {s.get('skeleton')}, inverseBindMatrices {s.get('inverseBindMatrices')}")
    acc = js.get("accessors", [])
    for i, m in enumerate(js.get("meshes", [])):
        for p in m["primitives"]:
            pos = acc[p["attributes"]["POSITION"]]
            print(f"mesh {i} {m.get('name')!r}: attributes {sorted(p['attributes'])}; vertices {pos['count']}; "
                  f"min {pos.get('min')} max {pos.get('max')}; indices {acc[p['indices']]['count'] if 'indices' in p else None}; material {p.get('material')}")
    for i, m in enumerate(js.get("materials", [])):
        print(f"material {i}: {json.dumps(m)}")
    print("textures:", js.get("textures"), "images:", js.get("images"))
    print("animations:", [a.get("name") for a in js.get("animations", [])])


if __name__ == "__main__":
    main(sys.argv[1])
