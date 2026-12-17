"""Part 8 look: two small feasibility tests BEFORE any plan says "can" (2026-12-16; rules fixed before the run).
Reads the 29 FRONT photos (front-29.json front_photo); writes results/20-look/exp/ (json + a sheet).
Frame pixels: grey <= 180, largest connected piece (the front step's frame rule); frame region = that piece closed
with a 15 px ellipse (fills thin highlight gaps on the frame, not the lens openings).
T1 colour family: median CIELAB (L 0-100, a, b) of the frame pixels. Family: chroma = hypot(a, b);
   "black/grey" if chroma < 8; "red" if a > 8 and a > |b|; "blue" if b < -8 and |b| > |a|; else "other".
   Seller family: name with Burgundy -> red, Navy -> blue, Black -> black/grey. Thresholds CHOSEN BY CLAUDE, no
   source. PASS if the families agree on >= 27 of 29.
T2 finish: highlight share = pixels of the frame region with grey > 150, divided by the frame region. Labels = the
   2026-12-13 by-eye notes (glossy 14, matte 10; by eye, not full zoom: weak truth) and the seller word "Matte" (5).
   PASS if every glossy frame has a larger share than every matte frame (no overlap), else report the overlap and
   the AUC. Studio light differs between shops, so the result is also shown per shop.
No colour is applied to any output here; this only decides what the plan may say."""
import json, math, pathlib
import cv2, numpy as np

ROOT = pathlib.Path(__file__).resolve().parents[2]
OUT = ROOT / "results/20-look/exp"; OUT.mkdir(parents=True, exist_ok=True)
front = json.loads((ROOT / "results/13-front/front-29.json").read_text(encoding="utf-8"))["records"]
look = {r["spec"]: r for r in json.loads((ROOT / "results/20-look/data_check.json").read_text(encoding="utf-8"))["rows"]}


def family_from_lab(L, a, b):
    c = math.hypot(a, b)
    if c < 8:
        return "black/grey"
    if a > 8 and a > abs(b):
        return "red"
    if b < -8 and abs(b) > abs(a):
        return "blue"
    return "other"


def family_from_name(n):
    n = (n or "").lower()
    return "red" if "burgundy" in n else "blue" if "navy" in n else "black/grey" if "black" in n else "unknown"


rows, tiles = [], []
for f in front:
    img = cv2.imread(f["front_photo"]); g = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)
    n, lab, st, _ = cv2.connectedComponentsWithStats((g <= 180).astype(np.uint8), 8)
    fr = (lab == 1 + int(np.argmax(st[1:, 4]))).astype(np.uint8)
    region = cv2.morphologyEx(fr, cv2.MORPH_CLOSE, cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (15, 15)))
    L8 = cv2.cvtColor(img, cv2.COLOR_BGR2LAB)[fr > 0].astype(float)
    L, a, b = np.median(L8[:, 0]) * 100 / 255, np.median(L8[:, 1]) - 128, np.median(L8[:, 2]) - 128
    share = float(((g > 150) & (region > 0)).sum() / max(1, (region > 0).sum()))
    r = look[f["spec"]]; seen = " ".join(r["seen_2026_12_13"]).lower()
    finish_seen = "glossy" if "glossy" in seen else "matte" if "matte" in seen else "not noted"
    rows.append({"spec": f["spec"], "shop": f["shop"], "seller_colour": r["seller_colour"],
                 "lab_median": [round(L, 1), round(a, 1), round(b, 1)], "photo_family": family_from_lab(L, a, b),
                 "seller_family": family_from_name(r["seller_colour"]), "highlight_share": round(share, 4),
                 "finish_seen": finish_seen, "seller_says_matte": "matte" in (r["seller_colour"] or "").lower()})
    vis = img.copy(); vis[(g > 150) & (region > 0)] = (0, 0, 255)
    s = 240 / vis.shape[0]; t = cv2.resize(vis, (int(vis.shape[1] * s), 240))
    cv2.putText(t, f"{f['spec'][-12:]} {finish_seen} {share:.3f}", (4, 18), cv2.FONT_HERSHEY_SIMPLEX, 0.5, (255, 0, 0), 1)
    tiles.append(t)

agree = sum(r["photo_family"] == r["seller_family"] for r in rows)
gl = [r["highlight_share"] for r in rows if r["finish_seen"] == "glossy"]
mt = [r["highlight_share"] for r in rows if r["finish_seen"] == "matte"]
auc = float(np.mean([1.0 if x > y else 0.5 if x == y else 0.0 for x in gl for y in mt])) if gl and mt else None
per_shop = {}
for shop in sorted({r["shop"] for r in rows}):
    g2 = [r["highlight_share"] for r in rows if r["shop"] == shop and r["finish_seen"] == "glossy"]
    m2 = [r["highlight_share"] for r in rows if r["shop"] == shop and r["finish_seen"] == "matte"]
    per_shop[shop] = {"glossy": sorted(g2), "matte": sorted(m2),
                      "no_overlap": bool(g2 and m2 and min(g2) > max(m2))}
w = max(t.shape[1] for t in tiles)
tiles = [cv2.copyMakeBorder(t, 0, 2, 0, w - t.shape[1], cv2.BORDER_CONSTANT, value=(255, 255, 255)) for t in tiles]
cols = 3; tiles += [np.full_like(tiles[0], 255)] * ((-len(tiles)) % cols)
cv2.imwrite(str(OUT / "exp_feasibility.jpg"), np.vstack([np.hstack(tiles[i:i + cols]) for i in range(0, len(tiles), cols)]))
res = {"date": "2026-12-16", "rules": "scripts/20-look/exp_feasibility.py docstring (fixed before the run)",
       "T1": {"agree": f"{agree} of {len(rows)}", "pass": agree >= 27,
              "disagree": [{k: r[k] for k in ("spec", "seller_colour", "lab_median", "photo_family")} for r in rows if r["photo_family"] != r["seller_family"]]},
       "T2": {"glossy_n": len(gl), "matte_n": len(mt), "glossy_min": min(gl), "matte_max": max(mt), "auc": round(auc, 3),
              "pass": min(gl) > max(mt), "per_shop": per_shop},
       "rows": rows}
(OUT / "exp_feasibility.json").write_text(json.dumps(res, indent=1), encoding="utf-8")
print(json.dumps({k: v for k, v in res.items() if k != "rows"}, indent=1))
