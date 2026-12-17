"""Part 11 (GLB) pipeline stage 3 (2026-12-17): embed each frame's print images (make_prints.py) into its GLB.
The Node exporter cannot write images (no canvas in Node), so the build writes a material per text panel and this stage
adds the PNG: appended to the binary chunk (4-byte aligned), with a bufferView, an image, a sampler, a texture, and the
material's baseColorTexture + alphaMode BLEND. Standard glTF 2.0; no library. Idempotent: a material that already has
its image is left unchanged. Updates <product_id>-build.json ('print_embedded', 'logo_embedded'). Reads the GLB back and
checks the image bytes equal the PNG file.
Panels: material 'print' <- prints/<id>.png (model / size print); material 'logo' <- prints/<id>-logo.png (brand word,
added 2026-12-17 after the owner's closed-arm comparison)."""
import json, pathlib, struct, sys

ROOT = pathlib.Path(__file__).resolve().parents[2]
# optional folder argument (2026-12-17, bend experiment variants); default = the real models folder
M = pathlib.Path(sys.argv[1]) if len(sys.argv) > 1 else ROOT / "results/23-glb/models"; P = ROOT / "results/23-glb/prints"
PANELS = [("print", "{pid}.png", "print_embedded"), ("logo", "{pid}-logo.png", "logo_embedded")]


def read(p):
    b = p.read_bytes(); jl = struct.unpack_from("<I", b, 12)[0]
    g = json.loads(b[20:20 + jl]); bin_off = 20 + jl
    bl = struct.unpack_from("<I", b, bin_off)[0]
    return g, bytearray(b[bin_off + 8:bin_off + 8 + bl])


def write(p, g, binc):
    j = json.dumps(g, separators=(",", ":")).encode(); j += b" " * ((4 - len(j) % 4) % 4)
    binc += b"\0" * ((4 - len(binc) % 4) % 4)
    total = 12 + 8 + len(j) + 8 + len(binc)
    p.write_bytes(struct.pack("<4sII", b"glTF", 2, total) + struct.pack("<I4s", len(j), b"JSON") + j
                  + struct.pack("<I4s", len(binc), b"BIN\0") + bytes(binc))


done = []
for glb in sorted(M.glob("*.glb")):
    pid = glb.stem
    for mat_name, png_name, key in PANELS:
        png = P / png_name.format(pid=pid)
        g, binc = read(glb)
        mats = [i for i, m in enumerate(g.get("materials", [])) if m.get("name") == mat_name]
        if not mats or not png.exists():
            continue
        mi = mats[0]
        if "baseColorTexture" in g["materials"][mi].get("pbrMetallicRoughness", {}):
            done.append((pid, mat_name, "already embedded")); continue
        data = png.read_bytes()
        binc += b"\0" * ((4 - len(binc) % 4) % 4); off = len(binc); binc += data
        g.setdefault("bufferViews", []).append({"buffer": 0, "byteOffset": off, "byteLength": len(data)})
        g.setdefault("images", []).append({"bufferView": len(g["bufferViews"]) - 1, "mimeType": "image/png", "name": f"{mat_name}_{pid}"})
        g.setdefault("samplers", []).append({"magFilter": 9729, "minFilter": 9987, "wrapS": 33071, "wrapT": 33071})
        g.setdefault("textures", []).append({"source": len(g["images"]) - 1, "sampler": len(g["samplers"]) - 1})
        m = g["materials"][mi]; pbr = m.setdefault("pbrMetallicRoughness", {})
        pbr["baseColorTexture"] = {"index": len(g["textures"]) - 1}; pbr["baseColorFactor"] = [1, 1, 1, 1]
        m["alphaMode"] = "BLEND"; m["doubleSided"] = False
        g["buffers"][0]["byteLength"] = len(binc) + ((4 - len(binc) % 4) % 4)
        write(glb, g, binc)
        g2, b2 = read(glb); img = next(i for i in g2["images"] if i.get("name") == f"{mat_name}_{pid}")
        v = g2["bufferViews"][img["bufferView"]]
        ok = bytes(b2[v["byteOffset"]:v["byteOffset"] + v["byteLength"]]) == data
        rep_p = M / f"{pid}-build.json"; rep = json.loads(rep_p.read_text(encoding="utf-8"))
        rep[key] = {"png": f"results/23-glb/prints/{png.name}", "bytes": len(data), "read_back_equal": ok}
        rep["glb_bytes"] = glb.stat().st_size
        rep_p.write_text(json.dumps(rep, indent=1, ensure_ascii=False), encoding="utf-8")
        done.append((pid, mat_name, f"embedded {len(data)} bytes, read back equal: {ok}"))
print(done)
