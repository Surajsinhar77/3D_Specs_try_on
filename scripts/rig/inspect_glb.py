"""Check a downloaded .glb by its content and print what it holds.

Usage: C:\\Python313\\python.exe -I inspect_glb.py FILE.glb [OTHER.jpg ...]

Prints the GLB header, the JSON part (meshes, accessors with min/max, materials, images,
nodes with their transforms), and for every other file its first bytes and whether it is a
JPEG (FF D8 ... FF D9). Standard library only, so it runs with -I.
"""
import json
import struct
import sys


def show_glb(path):
    with open(path, "rb") as handle:
        data = handle.read()
    magic, version, length = struct.unpack_from("<4sII", data, 0)
    print(f"{path}: {len(data):,} bytes; magic {magic!r}; version {version}; length field {length:,}")
    if magic != b"glTF":
        print("NOT A GLB")
        return
    offset = 12
    doc = None
    while offset < len(data):
        chunk_len, chunk_type = struct.unpack_from("<I4s", data, offset)
        print(f"  chunk {chunk_type!r} {chunk_len:,} bytes")
        if chunk_type == b"JSON":
            doc = json.loads(data[offset + 8: offset + 8 + chunk_len].decode("utf-8"))
        offset += 8 + chunk_len
    if doc is None:
        return
    print("  asset:", doc.get("asset"))
    for key in ("scenes", "nodes", "meshes", "materials", "textures", "images", "samplers"):
        print(f"  {key}: {json.dumps(doc.get(key), indent=None)[:1500]}")
    for index, accessor in enumerate(doc.get("accessors", [])):
        print(f"  accessor {index}: type {accessor.get('type')} count {accessor.get('count')} "
              f"min {accessor.get('min')} max {accessor.get('max')}")


def show_other(path):
    with open(path, "rb") as handle:
        data = handle.read()
    is_jpeg = data[:2] == b"\xff\xd8" and data[-2:] == b"\xff\xd9"
    width = height = None
    index = 2
    while is_jpeg and index < len(data) - 9:
        if data[index] != 0xFF:
            index += 1
            continue
        marker = data[index + 1]
        if marker in (0xC0, 0xC1, 0xC2):
            height, width = struct.unpack_from(">HH", data, index + 5)
            break
        seg_len = struct.unpack_from(">H", data, index + 2)[0]
        index += 2 + seg_len
    print(f"{path}: {len(data):,} bytes; first bytes {data[:4].hex()}; JPEG {is_jpeg}; size {width}x{height}")


def main():
    if len(sys.argv) < 2:
        print(__doc__)
        return 2
    for path in sys.argv[1:]:
        if path.lower().endswith(".glb"):
            show_glb(path)
        else:
            show_other(path)
    return 0


if __name__ == "__main__":
    sys.exit(main())
