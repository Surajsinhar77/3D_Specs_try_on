"""Part 9 small test T1b = DATED AMENDMENT of T1 (2026-12-17), written AFTER T1 failed and after looking at the DEV OCR
texts only (results/21-small-details/exp/exp_print_ocr.json DEV rows), BEFORE this run. T1 stays recorded as FAIL.
Cause found on DEV (a hypothesis until this run decides it): Tesseract reads the size print mostly right but reads the
square sign as one character ("54019 140", "52017-140", "58o29", "49q 95"); T1's pattern then split the digits wrongly.
Changed (only the parsing; crop, pre-processing and Tesseract settings exactly as T1):
  size pattern: (2 digits) (any ONE non-space character, optional: the square sign) (optional space) (2 digits)
                (1-2 spaces or hyphens) (3 digits)  -- first match whose numbers are plausible;
  plausible (wide ranges CHOSEN BY CLAUDE, no source): lens 30-70, bridge 10-30, temple 110-160; else "none".
Sets and PASS rule exactly as T1: HELD-OUT correct >= 90 % AND wrong <= 5 %; DEV reported (it was used to design this).
Writes results/21-small-details/exp/exp_print_ocr_v2.json."""
import collections, json, os, pathlib, re, tempfile

import cv2, numpy as np, pytesseract

ROOT = pathlib.Path(__file__).resolve().parents[2]
TMP = ROOT / "work/tmp-ocr"; TMP.mkdir(parents=True, exist_ok=True)
os.environ["TMP"] = os.environ["TEMP"] = str(TMP); tempfile.tempdir = str(TMP)
pytesseract.pytesseract.tesseract_cmd = r"C:\Program Files\Tesseract-OCR\tesseract.exe"
SIZE = re.compile(r"(?=(\d{2})\S?\s?(\d{2})[\s-]{1,2}(\d{3}))")
PLAUSIBLE = lambda a, b, c: 30 <= a <= 70 and 10 <= b <= 30 and 110 <= c <= 160
nums = lambda t: tuple(int(x) for x in re.findall(r"\d+", t or ""))


def read(img_path):
    img = cv2.imread(str(img_path)); h = img.shape[0]
    g = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)
    ys = np.nonzero((g <= 180).any(axis=1))[0]
    y0 = max(0, int(ys.min()) - 40); y1 = min(h, int(ys.min()) + int(0.22 * h))
    band = cv2.resize(255 - g[y0:y1], None, fx=2, fy=2, interpolation=cv2.INTER_CUBIC)
    text = pytesseract.image_to_string(band, lang="eng", config="--psm 11")
    flat = " ".join(text.split())
    for m in SIZE.finditer(flat):
        t = tuple(int(x) for x in m.groups())
        if PLAUSIBLE(*t):
            return t, flat
    return None, flat


def run(items):
    rows = []
    for pid, path, truth in items:
        got, text = read(path)
        rows.append({"product_id": pid, "truth": truth, "read": got, "ocr_text": text[:300],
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
res = {"date": "2026-12-17", "rules": "scripts/21-small-details/exp_print_ocr_v2.py docstring (amendment of T1, fixed before this run)",
       "tesseract": str(pytesseract.get_tesseract_version()), "DEV": run(dev), "HELD_OUT": run(held)}
h = res["HELD_OUT"]; res["HELD_OUT"]["pass"] = h["correct_share"] >= 0.90 and h["wrong_share"] <= 0.05
out = ROOT / "results/21-small-details/exp/exp_print_ocr_v2.json"
out.write_text(json.dumps(res, indent=1, default=list), encoding="utf-8")
for k in ("DEV", "HELD_OUT"):
    print(k, {x: v for x, v in res[k].items() if x != "rows"})
for f in TMP.iterdir():
    f.unlink()
TMP.rmdir()
