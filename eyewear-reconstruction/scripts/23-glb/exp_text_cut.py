"""EXPERIMENT v2, measuring part (2026-12-17, after the owner's pasted review of 23-glb.md section 15).
Same definitions on the shop photo and on every render (no orthographic proxy):
- scale: the frame's dark horizontal extent = seller front width 143.82 mm (comparison scale);
- text line: rows of the print letters; "drop below top" = text line centre minus the front's top edge at the text, mm;
- letters: on a render the print is ALSO rendered alone on black (same camera): each letter = a run of bright columns
  there; its visible share = bright pixels of that letter in the whole-model picture / in the print-alone picture.
  On the photo (letters behind the arm are not visible at all) each visible run's bright height / the letter height.
Camera: near-flat lens (?fov=8) and a tilt (?tilt=deg, view from above) calibrated on the photo by the text line's drop
below the front's top edge, which does not depend on the bend. Variants: results/23-glb/exp/variants/ (8 models).
Writes results/23-glb/exp/text-cut-<id>.json. Usage: python exp_text_cut.py <product_id> <tilt_deg,...>"""
import json, pathlib, socket, subprocess, sys, time, urllib.request
import numpy as np
from PIL import Image

ROOT = pathlib.Path(__file__).resolve().parents[2]
CHROME = r"C:\Program Files\Google\Chrome\Application\chrome.exe"; PROFILE = ROOT / "work/tmp/chrome-headless"
EXP = ROOT / "results/23-glb/exp"; SHOTS = EXP / "text-cut-shots"; SHOTS.mkdir(parents=True, exist_ok=True)
PHOTO = ROOT / "data/shop-frames/eyebuydirect/ebd-bristol-matte-black-13603/pl5143_3.jpg"
WIDTH_MM = 143.82


def shoot(port, pid, models, tilt, out, solo=None):
    url = (f"http://127.0.0.1:{port}/eyewear-reconstruction/scripts/23-glb/viewer/index.html?model={pid}&view=front&fold=1"
           f"&fov=8&zoom=1.6&bare=1&tilt={tilt}&models=/eyewear-reconstruction/{models}/")
    if solo:
        url += f"&solo={solo}&bg=000000"
    subprocess.run([CHROME, "--headless=new", "--enable-unsafe-swiftshader", f"--user-data-dir={PROFILE}", "--window-size=1400,800",
                    "--virtual-time-budget=9000", f"--screenshot={out}", url], check=True, timeout=120)
    return np.asarray(Image.open(out).convert("L")).astype(float)


def scale(gray):
    cols = np.where((gray < 110).any(axis=0))[0]
    return float(cols.min()), (cols.max() - cols.min()) / WIDTH_MM


def runs(mask_cols):
    c = np.where(mask_cols)[0]; out = []
    if not len(c):
        return out
    s = p = c[0]
    for x in c[1:]:
        if x - p > 2:
            out.append((s, p)); s = x
        p = x
    out.append((s, p)); return out


def top_edge(gray, x, y_text):
    col = gray[:int(y_text), int(x)]; dark = np.where(col < 110)[0]
    return float(dark[0]) if len(dark) else float("nan")


def photo_measure():
    g = np.asarray(Image.open(PHOTO).convert("L")).astype(float); left, ppm = scale(g[250:450])
    y0, y1, x0, x1 = 395, 432, 590, 760                         # the BRIST... letters (looked at, zoomed crops)
    b = g[y0:y1, x0:x1] > 170; rows = np.where(b.any(axis=1))[0]; cap = rows.max() - rows.min() + 1
    letters = [{"from_mm": round((x0 + a - left) / ppm, 2), "to_mm": round((x0 + c - left) / ppm, 2),
                "visible_height_share": round(float(np.ptp(np.where(b[:, a:c + 1].any(axis=1))[0]) + 1) / cap, 2)} for a, c in runs(b.any(axis=0))]
    yc = y0 + (rows.min() + rows.max()) / 2; xc = x0 + (b.any(axis=0).nonzero()[0].mean())
    return {"left_px": left, "px_per_mm": round(ppm, 3), "first_letter_mm": letters[0]["from_mm"], "letters": letters,
            "text_drop_below_top_mm": round((yc - top_edge(g, xc, yc)) / ppm, 2)}


def render_measure(port, pid, models, tilt, tag):
    full = shoot(port, pid, models, tilt, SHOTS / f"{tag}_full.png")
    solo = shoot(port, pid, models, tilt, SHOTS / f"{tag}_print.png", solo="print_")
    left, ppm = scale(full)
    m = solo > 120; rows = np.where(m.any(axis=1))[0]; yc = (rows.min() + rows.max()) / 2
    letters = []
    for a, c in runs(m.any(axis=0)):
        own = m[:, a:c + 1]; vis = own & (full[:, a:c + 1] > 120)
        letters.append({"from_mm": round((a - left) / ppm, 2), "to_mm": round((c - left) / ppm, 2), "visible_share": round(vis.sum() / own.sum(), 2)})
    xc = np.where(m.any(axis=0))[0][:40].mean()                 # over the first letters
    last_vis = max((l["to_mm"] for l in letters if l["visible_share"] > 0.05), default=None)
    return {"px_per_mm": round(ppm, 3), "first_letter_mm": letters[0]["from_mm"] if letters else None,
            "last_visible_letter_ends_mm": last_vis, "letters_mostly_visible": sum(l["visible_share"] >= 0.5 for l in letters),
            "text_drop_below_top_mm": round((yc - top_edge(full, xc, yc)) / ppm, 2), "letters": letters}


if __name__ == "__main__":
    pid, tilts = sys.argv[1], [float(t) for t in sys.argv[2].split(",")]
    s = socket.socket(); s.bind(("127.0.0.1", 0)); port = s.getsockname()[1]; s.close()
    srv = subprocess.Popen([sys.executable, str(ROOT / "scripts/23-glb/viewer/serve.py"), str(port)], stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
    try:
        for _ in range(50):
            try:
                urllib.request.urlopen(f"http://127.0.0.1:{port}/eyewear-reconstruction/results/23-glb/models/index.json", timeout=1); break
            except OSError:
                time.sleep(0.2)
        res = {"photo": photo_measure(), "renders": []}
        print("PHOTO", json.dumps({k: v for k, v in res["photo"].items() if k != "letters"}), [(l["from_mm"], l["visible_height_share"]) for l in res["photo"]["letters"]])
        V = [v for v in json.loads((EXP / "variants.json").read_text(encoding="utf-8"))["variants"] if v["key"].startswith(sys.argv[3])] if len(sys.argv) > 3 else json.loads((EXP / "variants.json").read_text(encoding="utf-8"))["variants"]
        for v in V:
            for t in tilts:
                r = render_measure(port, pid, f"results/23-glb/exp/variants/{v['key']}", t, f"{v['key']}_t{int(t)}")
                r.update({"variant": v["key"], "tilt_deg": t, "pose_clash_free": v["pose_clash_free"]}); res["renders"].append(r)
                print(v["key"].ljust(36), f"tilt {t:4.0f}", {k: r[k] for k in ("first_letter_mm", "last_visible_letter_ends_mm", "letters_mostly_visible", "text_drop_below_top_mm")}, "clash-free" if v["pose_clash_free"] else "CLASH")
        (EXP / f"text-cut-{pid}.json").write_text(json.dumps(res, indent=1, default=float), encoding="utf-8")
    finally:
        srv.terminate(); srv.wait(timeout=10)
