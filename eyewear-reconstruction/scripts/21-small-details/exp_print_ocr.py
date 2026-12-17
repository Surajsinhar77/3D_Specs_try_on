"""Part 9 small test T1 (2026-12-17; rules fixed BEFORE the run, no tuning after): can the size printed on the temple's
inner side be READ AUTOMATICALLY from the EyeBuyDirect side photo? (Text reading, not pixels -> mm.)
Tool already on this PC: Tesseract 5.5.0 (C:\\Program Files\\Tesseract-OCR) through pytesseract; temp files in work/.
Crop: the side photo's upper band, exactly as zoom_side_print.py (40 px above the topmost pixel with grey <= 180, down
to 22 % of the image height below it). Pre-processing (fixed): grey, inverted (the print is light on a dark temple),
enlarged 2x (cubic); Tesseract --psm 11 (sparse text), language eng.
Size read: first match of (2 digits) up to 3 non-digits (2 digits) up to 3 non-digits (3 digits) in the OCR text.
Sets:
  DEV = the 21 EyeBuyDirect frames of the 29; truth = the by-eye reading (temple-print-observed.json, all 21 match the
        seller).
  HELD-OUT = every EyeBuyDirect frame in data/study-200 with a side photo and a seller size string; truth = the seller
        size string (a mismatch is looked at: the seller or the reading may be wrong).
PASS (held-out): correct size >= 90 % of frames AND wrong size (a size read that differs from the truth) <= 5 %.
Baseline written beside it: the most common seller size string answered for every frame.
Zenni is not tested: no readable print in its side photos (temple-print-observed.json, 0 of 8).
Writes results/21-small-details/exp/exp_print_ocr.json."""
import collections, json, os, pathlib, re, tempfile

import cv2, numpy as np, pytesseract

ROOT = pathlib.Path(__file__).resolve().parents[2]
TMP = ROOT / "work/tmp-ocr"; TMP.mkdir(parents=True, exist_ok=True)
os.environ["TMP"] = os.environ["TEMP"] = str(TMP); tempfile.tempdir = str(TMP)
pytesseract.pytesseract.tesseract_cmd = r"C:\Program Files\Tesseract-OCR\tesseract.exe"
SIZE = re.compile(r"(\d{2})\D{0,3}(\d{2})\D{0,3}(\d{3})")
nums = lambda t: tuple(int(x) for x in re.findall(r"\d+", t or ""))


def read(img_path):
    img = cv2.imread(str(img_path)); h = img.shape[0]
    g = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)
    ys = np.nonzero((g <= 180).any(axis=1))[0]
    y0 = max(0, int(ys.min()) - 40); y1 = min(h, int(ys.min()) + int(0.22 * h))
    band = cv2.resize(255 - g[y0:y1], None, fx=2, fy=2, interpolation=cv2.INTER_CUBIC)
    text = pytesseract.image_to_string(band, lang="eng", config="--psm 11")
    m = SIZE.search(text)
    return (tuple(int(x) for x in m.groups()) if m else None), " ".join(text.split())


def run(items):
    rows = []
    for pid, path, truth in items:
        got, text = read(path)
        rows.append({"product_id": pid, "truth": truth, "read": got, "ocr_text": text[:200],
                     "result": "none" if got is None else ("correct" if got == truth else "WRONG")})
    c = collections.Counter(r["result"] for r in rows); n = len(rows)
    base = collections.Counter(r["truth"] for r in rows).most_common(1)[0]
    return {"n": n, "correct": c["correct"], "wrong": c["WRONG"], "none": c["none"],
            "correct_share": round(c["correct"] / n, 3), "wrong_share": round(c["WRONG"] / n, 3),
            "baseline_constant_answer": {"answer": base[0], "correct_share": round(base[1] / n, 3)}, "rows": rows}


def side_of(d):
    s = json.loads((d / "sizes.json").read_text(encoding="utf-8"))
    p = next((x for x in s.get("photos") or [] if x.get("view") == "side"), None)
    return s, (d / p["file"]) if p else None


obs = json.loads((ROOT / "results/21-small-details/temple-print-observed.json").read_text(encoding="utf-8"))["by_product_id"]
dev = []
for sz in (ROOT / "data").glob("shop-frames*/eyebuydirect/*/sizes.json"):
    s, p = side_of(sz.parent); o = obs.get(str(s["product_id"]))
    if o and o["print"]:
        m = re.search(r"(\d+)\s*□\s*(\d+)[\s-]+(\d+)", o["print"])
        dev.append((str(s["product_id"]), p, tuple(int(g) for g in m.groups())))
held = []
for d in sorted((ROOT / "data/study-200/eyebuydirect").iterdir()):
    if not (d / "sizes.json").exists():
        continue
    s, p = side_of(d); t = nums(s.get("size_string"))
    if p and p.exists() and len(t) == 3:
        held.append((str(s["product_id"]), p, t))
res = {"date": "2026-12-17", "rules": "scripts/21-small-details/exp_print_ocr.py docstring (fixed before the run)",
       "tesseract": str(pytesseract.get_tesseract_version()), "DEV": run(dev), "HELD_OUT": run(held)}
h = res["HELD_OUT"]; res["HELD_OUT"]["pass"] = h["correct_share"] >= 0.90 and h["wrong_share"] <= 0.05
out = ROOT / "results/21-small-details/exp/exp_print_ocr.json"; out.parent.mkdir(parents=True, exist_ok=True)
out.write_text(json.dumps(res, indent=1, default=list), encoding="utf-8")
for k in ("DEV", "HELD_OUT"):
    print(k, {x: v for x, v in res[k].items() if x != "rows"})
for f in TMP.iterdir():
    f.unlink()
TMP.rmdir()
