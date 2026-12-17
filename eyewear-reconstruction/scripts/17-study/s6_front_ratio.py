"""Study 17, S6-A (NEW module, research/17-study.md 5b): photo ratios in the FRONT photo against seller sizes
the method does not use as its scale, plus the front solid area for the physics check (S6-D).

Usage: python s6_front_ratio.py OUT.json DATA_ROOT [DATA_ROOT ...]     (each root holds <shop>/<frame>/sizes.json)
Reads only. Method, fixed before the run:
  object      = colour distance to the border median > 60 (same rule as bend_iso.py / q3_medial.py), closed 5 px
  openings    = holes of the object (filled object minus object); the two largest holes, one each side of the
                image centre line, areas within a factor 1.5 of each other (gate G1), else NOT MEASURED.
                (The owner's quick test used grey > 180 for the openings: here holes are used so that grey
                reflections on demo lenses do not break the opening; difference recorded as an assumption.)
  A1  aspect  = opening box height / width per side; B_pred = mean aspect x seller A
  A2  scale   = (A + DBL) / distance between the opening box centres (the "lens anchor", 13-front);
                W_pred = object x-extent px x scale  (temples seen from the front are included: bias known)
  area        = (filled object - openings) px x scale^2 (front solid area incl. visible temple parts)
Labels: A1/A2 errors are MEASURED against seller whole-mm sizes (about +-1 mm); area is PHOTO-DERIVED.
"""
import glob
import json
import os
import re
import sys

import cv2
import numpy as np


def num(x):
    m = re.search(r"\d+(\.\d+)?", str(x)) if x is not None else None
    return float(m.group(0)) if m else None


def seller(s):
    if "listed_sizes_as_written" in s:
        L = s["listed_sizes_as_written"]
        return {"A": num(L.get("Lens Width")), "DBL": num(L.get("Bridge width")), "B": num(L.get("Lens Height")),
                "W": num(L.get("Frame Width")), "shop": "zenni"}
    L = s["listed_sizes_mm"]
    return {"A": num(L.get("Lens Width")), "DBL": num(L.get("Bridge Width")), "B": num(L.get("Lens Height")),
            "W": num(L.get("Total Width")), "shop": "ebd"}


def measure(path):
    img = cv2.imread(path)
    if img is None:
        return {"status": "photo not readable"}
    H, W = img.shape[:2]
    bg = np.median(np.concatenate([img[0], img[-1], img[:, 0], img[:, -1]]), axis=0)
    obj = (np.linalg.norm(img.astype(float) - bg, axis=2) > 60).astype(np.uint8)
    obj = cv2.morphologyEx(obj, cv2.MORPH_CLOSE, np.ones((5, 5), np.uint8))
    ff = obj.copy(); mask = np.zeros((H + 2, W + 2), np.uint8)
    cv2.floodFill(ff, mask, (0, 0), 1)                     # outside -> 1
    holes = (ff == 0).astype(np.uint8)                     # not reached from outside and not object
    filled = obj | holes
    n, lab, st, cen = cv2.connectedComponentsWithStats(holes, 8)
    comps = sorted(range(1, n), key=lambda i: -st[i, 4])
    left = [i for i in comps if cen[i][0] < W / 2][:1]
    right = [i for i in comps if cen[i][0] >= W / 2][:1]
    if not left or not right:
        return {"status": "NOT MEASURED (two openings not found)"}
    a, b = left[0], right[0]
    if max(st[a, 4], st[b, 4]) > 1.5 * min(st[a, 4], st[b, 4]) or min(st[a, 4], st[b, 4]) < 0.01 * H * W:
        return {"status": "NOT MEASURED (gate G1: openings unequal or tiny)",
                "areas_px": [int(st[a, 4]), int(st[b, 4])]}
    box = lambda i: (float(st[i, 0] + st[i, 2] / 2), float(st[i, 1] + st[i, 3] / 2), int(st[i, 2]), int(st[i, 3]))
    ca, cb = box(a), box(b)
    xs = np.nonzero(obj.any(axis=0))[0]
    return {"status": "measured", "photo_px": [W, H],
            "aspect_left": round(ca[3] / ca[2], 4), "aspect_right": round(cb[3] / cb[2], 4),
            "centre_dist_px": round(float(np.hypot(cb[0] - ca[0], cb[1] - ca[1])), 1),
            "object_width_px": int(xs.max() - xs.min() + 1),
            "touches_border": bool(xs.min() <= 1 or xs.max() >= W - 2),
            "solid_px": int(filled.sum() - st[a, 4] - st[b, 4])}


def main():
    out_path, roots = sys.argv[1], sys.argv[2:]
    rows = []
    for root in roots:
        for sz in sorted(glob.glob(os.path.join(root, "*", "*", "sizes.json"))):
            s = json.load(open(sz, encoding="utf-8")); sel = seller(s)
            fr = [p for p in s["photos"] if p["view"] == "front"]
            row = {"spec": s["product_name"], "product_id": str(s["product_id"]), "colour": s.get("colour"),
                   "folder": os.path.dirname(sz), **sel}
            if not fr:
                row["status"] = "no front photo"; rows.append(row); continue
            m = measure(os.path.join(os.path.dirname(sz), fr[0]["file"])); row.update(m)
            if m["status"] == "measured" and sel["A"] and sel["DBL"]:
                asp = (m["aspect_left"] + m["aspect_right"]) / 2
                scale = (sel["A"] + sel["DBL"]) / m["centre_dist_px"]
                row["B_pred"] = round(asp * sel["A"], 2)
                row["B_err"] = round(row["B_pred"] - sel["B"], 2) if sel["B"] else None
                row["W_pred"] = round(m["object_width_px"] * scale, 2)
                row["W_err"] = round(row["W_pred"] - sel["W"], 2) if sel["W"] else None
                row["solid_area_mm2"] = round(m["solid_px"] * scale ** 2, 1)
                row["mm_per_px"] = round(scale, 5)
            rows.append(row)
    json.dump(rows, open(out_path, "w", encoding="utf-8"), indent=1)

    def stats(vals):
        v = np.abs(np.array([x for x in vals if x is not None], float))
        return f"n {len(v)} median|err| {np.median(v):.2f} p90 {np.percentile(v, 90):.2f}" if len(v) else "n 0"
    for shop in ("ebd", "zenni"):
        rr = [r for r in rows if r["shop"] == shop]
        meas = [r for r in rr if r.get("status") == "measured"]
        print(f"{shop}: frames {len(rr)} measured {len(meas)} | B {stats([r.get('B_err') for r in meas])} | "
              f"W {stats([r.get('W_err') for r in meas])}")
        bias = [r["B_err"] for r in meas if r.get("B_err") is not None]
        if bias:
            print(f"   B signed median {np.median(bias):+.2f}; W signed median "
                  f"{np.median([r['W_err'] for r in meas if r.get('W_err') is not None]):+.2f}")


if __name__ == "__main__":
    main()
