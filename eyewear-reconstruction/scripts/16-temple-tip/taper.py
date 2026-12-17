"""Rules 2-4 (16-temple-tip.md 14): three-quarter isolation checks, bend in the projected path, local taper ratio.
Reads results/16-temple-tip/e2/e2.json (q3_medial.py v3) and the three-quarter photos; writes taper.json.
Ratio = median width in the last 10 % of the path / median width in the 15 % of the path just before the bend
(px / px, no scale). No names or hand lists."""
import json, math, statistics as st, pathlib
import cv2, numpy as np

ROOT = pathlib.Path(__file__).resolve().parents[2]
E = json.loads((ROOT / "results/16-temple-tip/e2/e2.json").read_text(encoding="utf-8"))
out = {}
for r in E:
    rec = {"isolation": "failed", "why": r.get("status", "")}
    if "xy" in r:
        sz = next((ROOT / "data").glob(f'shop-frames*/*/*-{r["product_id"]}/sizes.json'))
        j = json.loads(sz.read_text(encoding="utf-8")); ph = [x for x in j["photos"] if x["view"] == "three-quarter"][0]
        img = cv2.imread(str(sz.parent / ph["file"])); H, W = img.shape[:2]
        bg = np.median(np.concatenate([img[0], img[-1], img[:, 0], img[:, -1]]), axis=0)
        obj = np.linalg.norm(img.astype(float) - bg, axis=2) > 60
        xmax = int(np.nonzero(obj.any(axis=0))[0].max())
        P = np.array(r["xy"], float); s = np.array(r["s_px"], float); w = np.array(r["width_px"], float)
        tip_x = P[-1, 0]
        ok_len = s[-1] >= 0.25 * W; ok_tip = abs(tip_x - xmax) <= 0.02 * W
        rec = {"path_px": round(float(s[-1]), 1), "photo_width_px": W, "path_ok": bool(ok_len), "tip_reached": bool(ok_tip)}
        if ok_len and ok_tip:
            n = len(P); a, b = int(0.15 * n), int(0.45 * n)
            d0 = P[b] - P[a]; d0 /= np.linalg.norm(d0)
            step = max(3, int(0.05 * n)); bend = None
            for i in range(int(0.30 * n), n - step):
                d = P[i + step] - P[i]; nd = np.linalg.norm(d)
                if nd == 0:
                    continue
                ang = math.degrees(math.acos(max(-1, min(1, float(np.dot(d0, d / nd))))))
                if ang > 20:
                    bend = i; break
            if bend is None:
                rec.update({"isolation": "passed", "bend": "not found (no turn > 20 degrees)"})
            else:
                pre = w[max(0, bend - int(0.15 * n)):bend]; tip = w[int(0.90 * n):]
                ratio = float(np.median(tip) / np.median(pre))
                rec.update({"isolation": "passed", "bend_index": bend, "bend_fraction": round(bend / n, 3),
                            "pre_bend_width_px": round(float(np.median(pre)), 1), "tip_width_px": round(float(np.median(tip)), 1),
                            "taper_ratio": round(ratio, 3)})
        else:
            rec["isolation"] = "failed"
            rec["why"] = ("path too short" if not ok_len else "") + ("; tip end not at the object's right end" if not ok_tip else "")
    out[r["spec"]] = rec
ratios = [v["taper_ratio"] for v in out.values() if "taper_ratio" in v]
res = {"rule": "16-temple-tip.md 14 rules 2-4", "specs": out, "n_ratio": len(ratios),
       "median_ratio": round(st.median(ratios), 3) if ratios else None,
       "range_ratio": [min(ratios), max(ratios)] if ratios else None}
(ROOT / "results/16-temple-tip/taper.json").write_text(json.dumps(res, indent=1), encoding="utf-8")
for k, v in out.items():
    print(f'{k[-14:]:14s} {v.get("isolation"):7s} {v.get("why", "") or ""} bend {v.get("bend_fraction", v.get("bend", "-"))} '
          f'pre {v.get("pre_bend_width_px", "-")} tip {v.get("tip_width_px", "-")} ratio {v.get("taper_ratio", "-")}')
print("n", res["n_ratio"], "median ratio", res["median_ratio"], "range", res["range_ratio"])
