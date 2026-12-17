"""Temple review 2 tests (2026-12-15).
T-a  Screw-axis offset sensitivity: the photo root is the temple/endpiece JOINT; ISO measures from the hinge screw
     axis. If the screw axis lies d mm in front of the joint (toward the front; d < 0 = behind), then the photo path
     from the joint = L - d mm, scale k = (L - d) / (l1_px + l2_px), true l1 = l1_px * k + d, r_true = l1 / L.
     d from -3 to +6 mm (no source gives the offset; the barrel sits at the joint).
T-b  View evidence without product names, on every side photo:
     single_band_frac = share of columns (35-60% of the object) with exactly one temple band;
     front_frac = (columns from the front end that are taller than 2.5 band heights) / object length;
     holes = background-coloured areas enclosed by the frame inside the front region (lens openings seen = angled
     view), counted if >= 0.2% of the image.
Read-only."""
import json, pathlib
import cv2, numpy as np

ROOT = pathlib.Path(__file__).resolve().parents[2]
I = {r["product_id"]: r for r in json.loads((ROOT / "results/15-temple/checks/bend_iso/bend_iso.json").read_text(encoding="utf-8"))}
T = json.loads((ROOT / "results/15-temple/temple-29.json").read_text(encoding="utf-8"))
L = {r["spec"]: r["temple_length_L"]["value"] for r in T["records"]}

print("T-a screw offset sensitivity (measured 5)")
for pid in T["measured_set"]:
    b = I[pid]; t = b["temples"]["single"]; Lm = L[b["spec"]]
    row = []
    for d in (-3, 0, 2, 4, 6):
        k = (Lm - d) / (t["l1_px"] + t["l2_px"]); r = (t["l1_px"] * k + d) / Lm
        row.append(f"d{d:+d}: {r:.3f}")
    print(" ", pid, " ".join(row))


def runs(col, gap=8, minlen=3):
    ys = np.nonzero(col)[0]
    if len(ys) == 0:
        return []
    out, s, p = [], ys[0], ys[0]
    for y in ys[1:]:
        if y - p > gap:
            out.append((s, p)); s = y
        p = y
    out.append((s, p))
    return [r for r in out if r[1] - r[0] + 1 >= minlen]


print("T-b view evidence (no names used)")
for sz in sorted((ROOT / "data").glob("shop-frames*/*/*/sizes.json")):
    j = json.loads(sz.read_text(encoding="utf-8"))
    p = [x for x in j["photos"] if x["view"] == "side"][0]
    img = cv2.imread(str(sz.parent / p["file"])); H, W = img.shape[:2]
    bg = np.median(np.concatenate([img[0], img[-1], img[:, 0], img[:, -1]]), axis=0)
    dist = np.linalg.norm(img.astype(float) - bg, axis=2); obj = dist > 60
    colh = obj.sum(axis=0)
    if not (colh[: W // 3].max() >= colh[-W // 3:].max()):
        obj = obj[:, ::-1]; dist = dist[:, ::-1]
    xs = np.nonzero(obj.any(axis=0))[0]; x0, x1 = int(xs.min()), int(xs.max()); Lp = x1 - x0
    cols = range(x0 + int(0.35 * Lp), x0 + int(0.60 * Lp))
    rr = [runs(obj[:, x]) for x in cols]
    single = sum(len(r) == 1 for r in rr) / len(rr)
    bands = [r[0][1] - r[0][0] + 1 for r in rr if len(r) >= 1]
    band = float(np.median(bands))
    tall = [x for x in range(x0, x0 + int(0.4 * Lp)) if obj[:, x].sum() > 2.5 * band]
    fe = (max(tall) + 1) if tall else x0
    front_frac = (fe - x0) / Lp
    # enclosed background-like holes in the front region
    region = (~obj[:, x0:fe + 1]).astype(np.uint8) if fe > x0 else np.zeros((H, 1), np.uint8)
    n, lab, st, _ = cv2.connectedComponentsWithStats(region, 4)
    holes = sum(1 for i in range(1, n) if st[i, 4] >= 0.002 * H * W and st[i, 0] > 0 and st[i, 1] > 0
                and st[i, 0] + st[i, 2] < region.shape[1] and st[i, 1] + st[i, 3] < H)
    print(f"  {j.get('shop', '')[:5]:5s} {j['product_name'][-14:]:14s} single_band {single:.2f} front_frac {front_frac:.3f} holes {holes}")
