"""Automatic LOOK CHECK of a built model against its shop photos (2026-12-17, owner: "we had automation script add this
all test case should be pass next time before building any frame"; after his two reviews found dark metal (no
environment), see-through pads that are really black moulded plastic, and a straight arm).

For each part listed in results/23-glb/look-check/<id>-photo-boxes.json:
- photo colour: median (or bright 5 % for thin letters) of a box placed BY EYE on the shop photo (crop re-saved here);
- render colour: the viewer is rendered twice with the same camera, whole model and the part alone (?solo=); the part's
  own visible pixels = differ from the background in the solo picture AND equal in both pictures (not hidden), shrunk by
  one pixel at the edges; median of those pixels in the whole-model picture;
- pass = every channel within the tolerance in the boxes file.
Runs its own local server (serve.py, 127.0.0.1, a free port) and headless Chrome (profile in work/tmp), stops both.
Writes results/23-glb/look-check/<id>.json with the GLB's sha256: the test B10 accepts it only for the current GLB.
Usage: python look_check.py <product_id> [...]"""
import hashlib, json, pathlib, socket, subprocess, sys, time, urllib.request
import numpy as np
from PIL import Image
from scipy.ndimage import binary_erosion
import text_measure as TM

ROOT = pathlib.Path(__file__).resolve().parents[2]
LC = ROOT / "results/23-glb/look-check"
CHROME = pathlib.Path(r"C:\Program Files\Google\Chrome\Application\chrome.exe")
PROFILE = ROOT / "work/tmp/chrome-headless"


def free_port():
    s = socket.socket(); s.bind(("127.0.0.1", 0)); p = s.getsockname()[1]; s.close(); return p


def shoot(port, pid, view, zoom, solo, out, bg=None, fold=False, extra=None):
    url = f"http://127.0.0.1:{port}/eyewear-reconstruction/scripts/23-glb/viewer/index.html?model={pid}&view={view}&zoom={zoom}&bare=1"
    for k, v in (extra or {}).items():                  # viewer test options (fov, tilt) for the shape checks
        url += f"&{k}={v}"
    if solo:
        url += f"&solo={solo}"
    if fold:                                            # closed arms (2026-12-17), e.g. the folded shop photo
        url += "&fold=1"
    if bg:
        url += f"&bg={bg}"
    subprocess.run([str(CHROME), "--headless=new", "--enable-unsafe-swiftshader", f"--user-data-dir={PROFILE}",
                    "--window-size=1400,800", "--virtual-time-budget=9000", f"--screenshot={out}", url], check=True, timeout=120)
    return np.asarray(Image.open(out).convert("RGB")).astype(int)


def photo_colour(p):
    img = Image.open(ROOT / p["picture"]).convert("RGB"); x0, y0, x1, y1 = p["box"]
    crop = img.crop((x0, y0, x1, y1)); a = np.asarray(crop).reshape(-1, 3).astype(float)
    crop.resize(((x1 - x0) * 4, (y1 - y0) * 4), Image.NEAREST).save(LC / p["_pid"] / f"photo_{p['part']}.png")
    if p.get("photo_stat") == "p95":
        lum = a.mean(axis=1); return [int(v) for v in a[lum >= np.percentile(lum, 95)].mean(axis=0)]
    return [int(v) for v in np.median(a, axis=0)]


def check(pid, port):
    cfg = json.loads((LC / f"{pid}-photo-boxes.json").read_text(encoding="utf-8"))
    out = LC / pid; out.mkdir(parents=True, exist_ok=True)
    glb = ROOT / f"results/23-glb/models/{pid}.glb"
    full_cache, rows = {}, []
    for p in cfg["parts"]:
        p["_pid"] = pid
        key = (p["view"], p["zoom"], bool(p.get("fold")))
        if key not in full_cache:
            full_cache[key] = shoot(port, pid, p["view"], p["zoom"], None, out / f"full_{p['view']}_{p['zoom']}{'_fold' if p.get('fold') else ''}.png", fold=bool(p.get("fold")))
        full = full_cache[key]
        solo = shoot(port, pid, p["view"], p["zoom"], p["solo"], out / f"solo_{p['part']}.png", bg="000000", fold=bool(p.get("fold")))
        # solo on a BLACK background (light parts such as print letters stand out); own pixels = not black there and
        # equal in the whole-model picture (not hidden); edges shrunk unless the part is thin strokes (erode 0)
        mask = solo.max(axis=2) > 8
        if not p.get("thin_strokes"):                   # thin antialiased strokes blend with what is behind them, so no
            mask &= np.abs(full - solo).max(axis=2) <= 10   # pixel is equal in both pictures; their bright 5 % is used instead
        if p.get("erode", 1):
            mask = binary_erosion(mask, iterations=p.get("erode", 1))
        Image.fromarray((mask * 255).astype(np.uint8)).save(out / f"mask_{p['part']}.png")
        ph = photo_colour(p)
        if mask.sum() < 20:
            rows.append({"part": p["part"], "photo_rgb": ph, "render_rgb": None, "pixels": int(mask.sum()), "pass": False,
                         "why": "part not visible in this view (fewer than 20 own pixels)"})
            continue
        px = full[mask].astype(float)
        if p.get("photo_stat") == "p95":                 # same measure on both sides (thin bright letters)
            lum = px.mean(axis=1); rr = [int(v) for v in px[lum >= np.percentile(lum, 95)].mean(axis=0)]
        else:
            rr = [int(v) for v in np.median(px, axis=0)]
        diff = int(max(abs(a - b) for a, b in zip(ph, rr)))
        rows.append({"part": p["part"], "photo_rgb": ph, "render_rgb": rr, "max_channel_diff": diff, "pixels": int(mask.sum()),
                     "tolerance": cfg["tolerance_rgb"], "pass": diff <= cfg["tolerance_rgb"], "photo_box": p["box"], "picture": p["picture"]})
    # SHAPE checks (2026-12-17, owner: the closed-arm text did not match although every colour passed): positions in mm
    # on the photo and on a near-flat render (text_measure.py); pass = every listed measure within the tolerance
    geo = []
    for gq in cfg.get("geometry", []):
        ex = {"fov": gq["fov"], "tilt": gq.get("tilt", 0)}
        gray = lambda a: a[..., 0] * 0.299 + a[..., 1] * 0.587 + a[..., 2] * 0.114
        full = gray(shoot(port, pid, gq["view"], gq["zoom"], None, out / f"geo_full_{gq['name']}.png", fold=gq.get("fold", False), extra=ex))
        solo = gray(shoot(port, pid, gq["view"], gq["zoom"], gq["solo"], out / f"geo_solo_{gq['name']}.png", bg="000000", fold=gq.get("fold", False), extra=ex))
        rm = TM.render_text(full, solo)
        pm = TM.photo_text(np.asarray(Image.open(ROOT / gq["picture"]).convert("L")).astype(float), gq["photo_box"], scale_rows=gq.get("photo_scale_rows"))
        d = {k: (None if rm[k] is None else round(abs(rm[k] - pm[k]), 2)) for k in gq["measures"]}
        geo.append({"part": gq["name"], "photo": {k: pm[k] for k in gq["measures"]}, "render": {k: rm[k] for k in gq["measures"]},
                    "diff_mm": d, "tolerance_mm": gq["tolerance_mm"], "pass": all(v is not None and v <= gq["tolerance_mm"] for v in d.values()),
                    "render_letters": rm["letters"], "photo_letters": pm["letters"]})
    res = {"product_id": pid, "date": time.strftime("%Y-%m-%d %H:%M:%S"), "glb_sha256": hashlib.sha256(glb.read_bytes()).hexdigest(),
           "viewer_sha256": hashlib.sha256((ROOT / "scripts/23-glb/viewer/index.html").read_bytes()).hexdigest(),
           "tolerance_rgb": cfg["tolerance_rgb"], "parts": rows, "geometry": geo,
           "all_pass": all(r["pass"] for r in rows) and all(g["pass"] for g in geo)}
    (LC / f"{pid}.json").write_text(json.dumps(res, indent=1), encoding="utf-8")
    return res


if __name__ == "__main__":
    port = free_port()
    srv = subprocess.Popen([sys.executable, str(ROOT / "scripts/23-glb/viewer/serve.py"), str(port)],
                           stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
    try:
        for _ in range(50):
            try:
                urllib.request.urlopen(f"http://127.0.0.1:{port}/eyewear-reconstruction/results/23-glb/models/index.json", timeout=1); break
            except OSError:
                time.sleep(0.2)
        ok = True
        for pid in sys.argv[1:]:
            r = check(pid, port); ok &= r["all_pass"]
            for row in r["parts"]:
                print(f"{pid} {row['part']:14s} photo {row['photo_rgb']} render {row['render_rgb']} diff {row.get('max_channel_diff')} px {row['pixels']} {'PASS' if row['pass'] else 'FAIL'}")
            for g in r["geometry"]:
                print(f"{pid} SHAPE {g['part']:16s} photo {g['photo']} render {g['render']} diff {g['diff_mm']} tol {g['tolerance_mm']} {'PASS' if g['pass'] else 'FAIL'}")
        print("LOOK CHECK", "PASS" if ok else "FAIL")
    finally:
        srv.terminate(); srv.wait(timeout=10)
    sys.exit(0 if ok else 1)
