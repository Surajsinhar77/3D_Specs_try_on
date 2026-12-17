"""FIT of l1 on the folded photo, measuring part (2026-12-17): renders every variant of exp_l1_fit.mjs closed, front,
near-flat (fov 8, tilt 0), whole and print / logo alone, and measures with text_measure.py (the look check's own
definitions) against pl5143_3. Writes results/23-glb/exp/l1-fit/fit.json. Usage: python exp_l1_fit.py <product_id>"""
import json, pathlib, subprocess, sys, time, urllib.request
import numpy as np
from PIL import Image

ROOT = pathlib.Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / "scripts/23-glb"))
import look_check as LK                                   # its shoot() and free_port(): same camera options
import text_measure as TM

pid = sys.argv[1]; D = ROOT / "results/23-glb/exp/l1-fit"
V = json.loads((D / "variants.json").read_text(encoding="utf-8"))["variants"]
cfg = {g["name"]: g for g in json.loads((ROOT / f"results/23-glb/look-check/{pid}-photo-boxes.json").read_text(encoding="utf-8"))["geometry"]}
gray = lambda a: a[..., 0] * 0.299 + a[..., 1] * 0.587 + a[..., 2] * 0.114
port = LK.free_port()
srv = subprocess.Popen([sys.executable, str(ROOT / "scripts/23-glb/viewer/serve.py"), str(port)], stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
try:
    for _ in range(50):
        try:
            urllib.request.urlopen(f"http://127.0.0.1:{port}/eyewear-reconstruction/results/23-glb/models/index.json", timeout=1); break
        except OSError:
            time.sleep(0.2)
    photo = {n: TM.photo_text(np.asarray(Image.open(ROOT / g["picture"]).convert("L")).astype(float), g["photo_box"], scale_rows=g.get("photo_scale_rows")) for n, g in cfg.items()}
    rows = []
    for v in V:
        r = {"l1": v["l1"], "fold": v["fold"]}
        for n, g in cfg.items():
            ex = {"fov": g["fov"], "tilt": g.get("tilt", 0), "models": f"/eyewear-reconstruction/{v['folder']}/"}
            out = D / v["folder"].split("/")[-1]
            full = gray(LK.shoot(port, pid, g["view"], g["zoom"], None, out / f"full_{n}.png", fold=True, extra=ex))
            solo = gray(LK.shoot(port, pid, g["view"], g["zoom"], g["solo"], out / f"solo_{n}.png", bg="000000", fold=True, extra=ex))
            m = TM.render_text(full, solo)
            r[n] = {k: m[k] for k in g["measures"]} | {"diff": {k: round(m[k] - photo[n][k], 2) for k in g["measures"]}}
        rows.append(r); print(json.dumps({k: (r[k] if k == "l1" else r[k]) for k in r if k != "fold"}), "fold", r["fold"]["left_deg"], r["fold"]["right_deg"])
    (D / "fit.json").write_text(json.dumps({"photo": {n: {k: photo[n][k] for k in cfg[n]["measures"]} for n in cfg}, "variants": rows}, indent=1, default=float), encoding="utf-8")
finally:
    srv.terminate(); srv.wait(timeout=10)
