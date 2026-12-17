"""Kept evidence script (2026-12-16, fix 2 of the owner's "yes do all 5 fixes"): re-makes the pictures that the
nose-pad record cites, which had been deleted as scratch (work/17-study/nose-sheet.jpg, pad-detect.jpg, det-18.jpg).
INTERNAL R&D ONLY (shop photos): never in a report, never shipped.

It uses build_nose.py's own functions (detect, constants) through an AST loader (only imports, assignments and
defs; the build loop is not run), so the pictures show exactly what the build used.
Outputs in results/18-nose-pads/evidence/:
  sheet-ebd-inside.jpg   the 21 EyeBuyDirect inside views (from behind), centre crop, labelled
  sheet-zenni.jpg        the 8 Zenni front views (bridge crop) + #4444921's close-up from behind
  detector-v2.jpg        every frame's front photo, bridge crop, v2 search band (blue) and the kept pieces (red)
  detector.json          per frame: v2 pieces (area px, centroid), both-sides flag, pad type in nose-29.json;
                         the counts that 18-nose-pads.md 7 cites; #4444921 pad x-extent vs the opening edge (v1 reason)
"""
import ast, json, pathlib, sys
import cv2, numpy as np

ROOT = pathlib.Path(__file__).resolve().parents[2]
SRC = ROOT / "scripts/18-nose-pads/build_nose.py"
OUT = ROOT / "results/18-nose-pads/evidence"
tree = ast.parse(SRC.read_text(encoding="utf-8"))
keep = [n for n in tree.body if isinstance(n, (ast.Import, ast.ImportFrom, ast.FunctionDef, ast.Assign))
        or (isinstance(n, ast.Expr) and "sys.path" in ast.unparse(n))]
ns = {"__file__": str(SRC)}
exec(compile(ast.Module(body=keep, type_ignores=[]), str(SRC), "exec"), ns)
ra, detect, BAND_IN = ns["ra"], ns["detect"], ns["BAND_IN"]
F = ns["F"]
NOSE = {r["spec"]: r for r in json.loads((ROOT / "results/18-nose-pads/nose-29.json").read_text(encoding="utf-8"))["records"]}


def sizes_of(spec):
    for sz in (ROOT / "data").glob("shop-frames*/*/*/sizes.json"):
        j = json.loads(sz.read_text(encoding="utf-8"))
        if j["product_name"] == spec:
            return j, sz.parent
    raise SystemExit(f"no sizes.json for {spec}")


def label(img, text):
    img = img.copy()
    cv2.rectangle(img, (0, 0), (img.shape[1], 26), (255, 255, 255), -1)
    cv2.putText(img, text[:40], (4, 19), cv2.FONT_HERSHEY_SIMPLEX, 0.55, (0, 0, 0), 1, cv2.LINE_AA)
    return img


def fit(img, w=420, h=260):
    s = min(w / img.shape[1], h / img.shape[0]); img = cv2.resize(img, (int(img.shape[1] * s), int(img.shape[0] * s)))
    c = np.full((h, w, 3), 255, np.uint8); c[:img.shape[0], :img.shape[1]] = img
    return c


def grid(tiles, cols=4):
    rows = [tiles[i:i + cols] + [np.full_like(tiles[0], 255)] * (cols - len(tiles[i:i + cols])) for i in range(0, len(tiles), cols)]
    return np.vstack([np.hstack(r) for r in rows])


def view_file(s, d, test):
    for im in s.get("photos") or s.get("images") or []:
        if test(im.get("view", "")):
            return d / im["file"]
    return None


OUT.mkdir(parents=True, exist_ok=True)
ebd, zen, det_tiles, det_rows = [], [], [], []
for f in F:
    s, d = sizes_of(f["spec"]); pid = str(s["product_id"])
    if f["shop"] == "EyeBuyDirect":
        p = view_file(s, d, lambda v: v.startswith("inside"))
        img = cv2.imread(str(p))
        if img is None:
            raise SystemExit(f"STOP {f['spec']}: inside view not readable ({p}; images keys {[list(i) for i in s.get('images', [])][:1]})")
        H, W = img.shape[:2]
        ebd.append(label(fit(img[int(.1 * H):int(.9 * H), int(.25 * W):int(.75 * W)]), f"{f['spec']} {pid} inside"))
    else:
        p = view_file(s, d, lambda v: v == "front")
        img = cv2.imread(str(p)); H, W = img.shape[:2]
        zen.append(label(fit(img[:, int(.3 * W):int(.7 * W)]), f"{pid} front (bridge crop)"))
        q = view_file(s, d, lambda v: "from behind" in v)
        if q:
            zen.append(label(fit(cv2.imread(str(q))), f"{pid} close-up from behind"))
    # detector v2 on the front photo, as the build ran it
    det, (g, cr, cl) = detect(f["front_photo"])
    img = cv2.imread(f["front_photo"])
    bx = lambda m: (np.nonzero(m.any(axis=0))[0].min(), np.nonzero(m.any(axis=0))[0].max(),
                    np.nonzero(m.any(axis=1))[0].min(), np.nonzero(m.any(axis=1))[0].max())
    rx0, rx1, ry0, ry1 = bx(cr); lx0, lx1, ly0, ly1 = bx(cl); xm = (rx1 + lx0) / 2
    y0, y1 = min(ry0, ly0), max(ry1, ly1)
    a, b = int(rx1 - BAND_IN * (rx1 - rx0)), int(lx0 + BAND_IN * (lx1 - lx0))
    cv2.rectangle(img, (a, y0), (b, y1), (255, 0, 0), 2)
    row = {"spec": f["spec"], "product_id": pid, "pad_type": NOSE[f["spec"]]["pad_type"]["value"]}
    for side in ("right", "left"):
        if det[side]:
            area, (cx, cy) = det[side]
            cv2.circle(img, (int(cx), int(cy)), 14, (0, 0, 255), 3)
            row[side] = {"area_px": area, "centroid_px": [round(float(cx), 1), round(float(cy), 1)]}
        else:
            row[side] = None
    row["both_sides_found"] = bool(det["right"] and det["left"])
    if row["pad_type"].startswith("adjustable"):
        # v1 failure reason: the pad piece straddles the right opening's nose-side edge (rx1)
        cand = (np.hypot(*(cv2.cvtColor(cv2.imread(f["front_photo"]), cv2.COLOR_BGR2LAB).astype(float)[..., k] - 128 for k in (1, 2))) > 15)
        n, labm, st, cen = cv2.connectedComponentsWithStats(cand.astype(np.uint8), 8)
        i = int(np.argmin([np.hypot(*(cen[j] - det["right"][1])) if j else 1e9 for j in range(n)]))
        xs = np.nonzero((labm == i).any(axis=0))[0]
        row["v1_reason_right_pad_x_extent_px"] = [int(xs.min()), int(xs.max())]
        row["v1_reason_right_opening_nose_edge_px"] = int(rx1)
    det_rows.append(row)
    H, W = img.shape[:2]
    det_tiles.append(label(fit(img[max(0, y0 - 40):min(H, y1 + 40), max(0, a - 120):min(W, b + 120)]),
                           f"{pid} {'ADJ' if row['pad_type'].startswith('adjustable') else 'moulded'} both={row['both_sides_found']}"))

cv2.imwrite(str(OUT / "sheet-ebd-inside.jpg"), grid(ebd), [cv2.IMWRITE_JPEG_QUALITY, 85])
cv2.imwrite(str(OUT / "sheet-zenni.jpg"), grid(zen, 3), [cv2.IMWRITE_JPEG_QUALITY, 85])
cv2.imwrite(str(OUT / "detector-v2.jpg"), grid(det_tiles), [cv2.IMWRITE_JPEG_QUALITY, 85])
moulded = [r for r in det_rows if r["pad_type"].startswith("integrated")]
summary = {"date": "2026-12-16", "frames": len(det_rows),
           "moulded_with_any_piece": sum(1 for r in moulded if r["right"] or r["left"]),
           "moulded_with_both_sides": sum(1 for r in moulded if r["both_sides_found"]),
           "adjustable_with_both_sides": sum(1 for r in det_rows if r["pad_type"].startswith("adjustable") and r["both_sides_found"]),
           "rows": det_rows, "rule": "scripts/18-nose-pads/evidence_sheets.py docstring"}
(OUT / "detector.json").write_text(json.dumps(summary, indent=1), encoding="utf-8")
print({k: v for k, v in summary.items() if k != "rows"})
for r in det_rows:
    if "v1_reason_right_pad_x_extent_px" in r:
        print(r["spec"], "pad x", r["v1_reason_right_pad_x_extent_px"], "opening edge", r["v1_reason_right_opening_nose_edge_px"])
