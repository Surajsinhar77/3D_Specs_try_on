"""Print what a .glb holds: extensions, materials (with extension keys), and each primitive's
name, material, vertex and triangle count and bounding box in mm.

Usage: python inspect_glb.py FILE.glb [--json-out FILE.json]
"""
import json
import os
import sys

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from glb_io import read_glb  # noqa: E402

g = read_glb(sys.argv[1])
gj = g["json"]
print("extensionsUsed:", gj.get("extensionsUsed"))
print("extensionsRequired:", gj.get("extensionsRequired"))
for i, m in enumerate(gj.get("materials", [])):
    pbr = m.get("pbrMetallicRoughness", {})
    print(f"material {i} {m.get('name')}: base {pbr.get('baseColorFactor')} metal {pbr.get('metallicFactor')} "
          f"rough {pbr.get('roughnessFactor')} alphaMode {m.get('alphaMode')} ext {json.dumps(m.get('extensions', {}))[:300]}")
allp = []
for p in g["parts"]:
    pos = p["positions"]
    allp.append(pos)
    mn, mx = pos.min(0) * 1000, pos.max(0) * 1000
    print(f"part {p['name']} mat={p['material_name']} v={len(pos)} t={len(p['triangles'])} "
          f"min_mm={np.round(mn, 1).tolist()} max_mm={np.round(mx, 1).tolist()}")
allp = np.vstack(allp)
print("whole bbox mm:", np.round(allp.min(0) * 1000, 2).tolist(), np.round(allp.max(0) * 1000, 2).tolist(),
      "size mm:", np.round((allp.max(0) - allp.min(0)) * 1000, 2).tolist())
print("nodes:", [(n.get("name"), n.get("mesh"), n.get("children")) for n in gj["nodes"]])
if "--json-out" in sys.argv:
    with open(sys.argv[sys.argv.index("--json-out") + 1], "w", encoding="utf-8") as f:
        json.dump(gj, f, indent=1)
