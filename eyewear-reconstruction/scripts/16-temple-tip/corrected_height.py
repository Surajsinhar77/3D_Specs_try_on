"""Rule 1 (16-temple-tip.md 14): corrected single-arm height = temple-step height x (1 - strip share), strip = the band
part above the thin light line inside the straight part (40-55 % of the object) of the true side photo.
Writes results/16-temple-tip/corrected_height.json. No names; specs come from the temple file's measured status."""
import json, statistics as st, pathlib
import cv2, numpy as np

ROOT = pathlib.Path(__file__).resolve().parents[2]
I = {r["spec"]: r for r in json.loads((ROOT / "results/15-temple/checks/bend_iso/bend_iso.json").read_text(encoding="utf-8"))}
T = json.loads((ROOT / "results/15-temple/temple-29.json").read_text(encoding="utf-8"))


def strip_share(b):
    img = cv2.imread(b["photo"]); g = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY).astype(float)
    if b["flipped"]:
        img = img[:, ::-1]; g = g[:, ::-1]
    bg = np.median(np.concatenate([img[0], img[-1], img[:, 0], img[:, -1]]), axis=0)
    obj = np.linalg.norm(img.astype(float) - bg, axis=2) > 60
    xs = np.nonzero(obj.any(axis=0))[0]; x0, x1 = xs.min(), xs.max(); L = x1 - x0
    shares = []
    for x in range(x0 + int(0.40 * L), x0 + int(0.55 * L)):
        ys = np.nonzero(obj[:, x])[0]
        if len(ys) < 10:
            continue
        top, bot = ys.min(), ys.max(); h = bot - top + 1
        a, z = top + int(0.08 * h), top + int(0.60 * h); col = g[a:z, x]
        if len(col) < 3:
            continue
        k = int(np.argmax(col))
        if col[k] - float(np.median(g[top:bot + 1, x])) > 15:
            shares.append((a + k - top) / h)
    return (round(st.median(shares), 3), len(shares)) if shares else (None, 0)


out = {}
for x in T["records"]:
    if x["checks"]["status"] != "measured":
        continue
    sh, n = strip_share(I[x["spec"]]); h = x["right"]["temple_height"]["value"]
    if sh is None:
        out[x["spec"]] = {"value": None, "source": "NOT MEASURABLE (no inner line found)"}; continue
    out[x["spec"]] = {"band_height_mm": h, "strip_share": sh, "columns_with_line": n, "value": round(h * (1 - sh), 2), "unit": "mm",
                      "source": "PHOTO-DERIVED ESTIMATE (temple-step height minus the far-temple strip; strip = far temple confirmed "
                                "on #125221 by texture, assumed on the others; joint-proxy scale, perspective unverified)"}
vals = [v["value"] for v in out.values() if v["value"] is not None]
res = {"rule": "16-temple-tip.md 14 rule 1", "measured": out, "guess_median_mm": round(st.median(vals), 2), "n": len(vals),
       "range_mm": [min(vals), max(vals)]}
(ROOT / "results/16-temple-tip/corrected_height.json").write_text(json.dumps(res, indent=1), encoding="utf-8")
for k, v in out.items():
    print(f"{k[-14:]:14s} band {v.get('band_height_mm')} strip {v.get('strip_share')} -> single arm {v['value']} mm")
print("GUESS median", res["guess_median_mm"], "n", res["n"], "range", res["range_mm"])
