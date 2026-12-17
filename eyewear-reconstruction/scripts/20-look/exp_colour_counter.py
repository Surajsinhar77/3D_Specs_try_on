"""Part 8 look: counter tests of the colour claim after the owner's review paste (2026-12-16; rules fixed BEFORE the run).
Writes results/20-look/exp/exp_colour_counter.json and a sheet of the misses. Reads only.

CT1 (the 29): a constant "black/grey" answer vs the photo method on the same 29 (accuracy and balanced accuracy).
CT2 (held-out, study-200: every collected frame with a front photo on disk; not used to make the T1 thresholds):
    seller family from the colour name, by keyword, first match, finish words (matte, satin) ignored:
      mixed: rainbow, multicolor, iridescent, leopard, tortoise, or two colour words (e.g. "White Black") -> not scored
      light: white, cream, frosted, clear, crystal | black: black, charcoal | grey: gray, grey, quartz, gunmetal, silver
      red: red, burgundy, pink | warm: brown, cognac, coffee, taupe, champagne, yellow, orange
      green: green, teal | blue: blue, navy | purple: purple
    photo family: frame pixels as in T1 (grey <= 180, largest piece); "mask failed" if that piece is < 0.3 % or > 40 %
      of the image; median CIELAB; chroma C < 8: L < 30 black, L < 70 grey, else light; else hue h: red [330, 30),
      warm [30, 100), green [100, 200), blue [200, 280), purple [280, 330). Thresholds CHOSEN BY CLAUDE, no source.
    PASS (fixed now): balanced accuracy of the photo method > the majority answer's, AND accuracy >= 80 % on the
      non-black frames whose mask works. Mask failures are counted, never dropped silently.
CT3 (Spencer, listed "Black", noted charcoal): its median L and chroma ranked against the other black frames of the 29.
"""
import json, math, pathlib, re
import cv2, numpy as np

ROOT = pathlib.Path(__file__).resolve().parents[2]
OUT = ROOT / "results/20-look/exp"; OUT.mkdir(parents=True, exist_ok=True)
KEYS = [("light", r"white|cream|frosted|clear|crystal"), ("black", r"black|charcoal"), ("grey", r"gr[ae]y|quartz|gunmetal|silver"),
        ("red", r"red|burgundy|pink"), ("warm", r"brown|cognac|coffee|taupe|champagne|yellow|orange"),
        ("green", r"green|teal"), ("blue", r"blue|navy"), ("purple", r"purple")]
MIXED = r"rainbow|multicolou?r|iridescent|leopard|tortoise"


def seller_family(name):
    n = re.sub(r"\b(matte|satin)\b", "", (name or "").lower())
    if re.search(MIXED, n):
        return "mixed"
    fams = [f for f, p in KEYS if re.search(p, n)]
    return "mixed" if len(fams) > 1 else (fams[0] if fams else "unknown")


def photo_family(path):
    img = cv2.imread(str(path)); g = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)
    n, lab, st, _ = cv2.connectedComponentsWithStats((g <= 180).astype(np.uint8), 8)
    if n < 2:
        return "mask failed", None
    i = 1 + int(np.argmax(st[1:, 4])); frac = st[i, 4] / g.size
    if not 0.003 <= frac <= 0.40:
        return "mask failed", round(float(frac), 4)
    px = cv2.cvtColor(img, cv2.COLOR_BGR2LAB)[lab == i].astype(float)
    L, a, b = np.median(px[:, 0]) * 100 / 255, np.median(px[:, 1]) - 128, np.median(px[:, 2]) - 128
    C, h = math.hypot(a, b), math.degrees(math.atan2(b, a)) % 360
    if C < 8:
        fam = "black" if L < 30 else "grey" if L < 70 else "light"
    else:
        fam = ("red" if h >= 330 or h < 30 else "warm" if h < 100 else "green" if h < 200 else "blue" if h < 280 else "purple")
    return fam, [round(L, 1), round(a, 1), round(b, 1)]


def scores(rows):
    fams = sorted({r["seller"] for r in rows})
    acc = sum(r["seller"] == r["photo"] for r in rows) / len(rows)
    bal = float(np.mean([np.mean([r["seller"] == r["photo"] for r in rows if r["seller"] == f]) for f in fams]))
    maj = max(fams, key=lambda f: sum(r["seller"] == f for r in rows))
    acc_m = sum(r["seller"] == maj for r in rows) / len(rows)
    bal_m = 1.0 / len(fams)                      # a constant answer recalls only its own family
    return {"n": len(rows), "families": fams, "accuracy": round(acc, 3), "balanced_accuracy": round(bal, 3),
            "majority_answer": maj, "majority_accuracy": round(acc_m, 3), "majority_balanced_accuracy": round(bal_m, 3)}


# CT1
t1 = json.loads((ROOT / "results/20-look/exp/exp_feasibility.json").read_text(encoding="utf-8"))["rows"]
ct1_rows = [{"seller": r["seller_family"], "photo": r["photo_family"]} for r in t1]
ct1 = scores(ct1_rows)
# CT2
rows, miss_tiles = [], []
for sz in sorted((ROOT / "data/study-200").glob("*/*/sizes.json")):
    s = json.loads(sz.read_text(encoding="utf-8"))
    ph = next((p for p in s.get("photos") or [] if p.get("view") == "front"), None)
    if not ph or not (sz.parent / ph["file"]).exists():
        continue
    sf = seller_family(s.get("colour"))
    pf, lab = photo_family(sz.parent / ph["file"])
    rows.append({"frame": sz.parent.name, "colour": s.get("colour"), "seller": sf, "photo": pf, "lab": lab})
scored = [r for r in rows if r["seller"] not in ("mixed", "unknown")]
mask_ok = [r for r in scored if r["photo"] != "mask failed"]
nonblack_ok = [r for r in mask_ok if r["seller"] != "black"]
ct2 = {"frames_with_front_photo": len(rows), "mixed_or_unknown_not_scored": len(rows) - len(scored),
       "mask_failed": {"n": len(scored) - len(mask_ok),
                       "by_seller_family": {f: sum(1 for r in scored if r["photo"] == "mask failed" and r["seller"] == f)
                                            for f in sorted({r["seller"] for r in scored})}},
       "all_scored_incl_mask_failed": scores(scored), "mask_ok": scores(mask_ok),
       "nonblack_mask_ok_accuracy": round(sum(r["seller"] == r["photo"] for r in nonblack_ok) / max(1, len(nonblack_ok)), 3),
       "nonblack_mask_ok_n": len(nonblack_ok),
       "misses": [r for r in scored if r["seller"] != r["photo"]]}
ct2["pass"] = (ct2["mask_ok"]["balanced_accuracy"] > ct2["mask_ok"]["majority_balanced_accuracy"]
               and ct2["nonblack_mask_ok_accuracy"] >= 0.80)
# CT3
blk = [r for r in t1 if r["seller_family"] == "black/grey"]
# the frame is chosen from data (2026-12-16, after test K07 flagged a name in this code): seller name says black, the
# 2026-12-13 by-eye note says charcoal (results/20-look/data_check.json)
dc = json.loads((ROOT / "results/20-look/data_check.json").read_text(encoding="utf-8"))["rows"]
pick = next(d["spec"] for d in dc if "black" in (d["seller_colour"] or "").lower()
            and any("charcoal" in t.lower() for t in d["seen_2026_12_13"]))
sp = next(r for r in t1 if r["spec"] == pick)
ct3 = {"spencer_lab": sp["lab_median"], "black_frames_n": len(blk),
       "spencer_L_rank_from_lightest": 1 + sorted([r["lab_median"][0] for r in blk], reverse=True).index(sp["lab_median"][0]),
       "L_range_black_frames": [min(r["lab_median"][0] for r in blk), max(r["lab_median"][0] for r in blk)]}
res = {"date": "2026-12-16", "rules": "scripts/20-look/exp_colour_counter.py docstring (fixed before the run)",
       "CT1": ct1, "CT2": ct2, "CT3": ct3}
(OUT / "exp_colour_counter.json").write_text(json.dumps(res, indent=1), encoding="utf-8")
print(json.dumps({"CT1": ct1, "CT2": {k: v for k, v in ct2.items() if k != "misses"}, "CT3": ct3}, indent=1))
print("misses:")
for m in ct2["misses"]:
    print(" ", m)
