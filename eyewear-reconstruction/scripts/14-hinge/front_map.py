"""Front-photo pixel -> front-frame mm mapping, copied from scripts/13-front/build_front.py lines 25-63 (front v2)
so the hinge step uses EXACTLY the front's frame. Guard: validate() recomputes the lens centres for all 29 and
compares them with results/13-front/front-29.json (must match within 0.01 mm), so a drift between the two copies
is caught. build_front.py itself is not imported because it runs the whole front build on import."""
import json, sys
from pathlib import Path
import cv2, numpy as np

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / "scripts/12-lens"))
import remove_arm as ra  # noqa: E402


def box(m):
    ys, xs = np.nonzero(m); return xs.min(), xs.max(), ys.min(), ys.max()


def front_map(r):
    """r = lens-29 record. Returns dict with img, g, masks, frame, sx, sy, xm, oyb, toMM, and lens boxes (px)."""
    img = cv2.imread(r["front_photo"]); g = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY); H, Wp = g.shape
    A = r["lens_width"]["value"]; DBL = r["lens_position"]["gap_between_lenses_bridge"]["value"]
    cx, mr, ml = ra.openings(g)
    _, cr, _ = ra.clean(mr, True); _, cl, _ = ra.clean(ml, False)
    if r.get("lens_override") == "romy_candidate.candidate_mask":
        import romy_candidate
        _, cr = romy_candidate.candidate_mask(g)
    rx0, rx1, ry0, ry1 = box(cr)
    if r["spec"] == "Surrey":
        lx0 = box(cl)[0]; mid = (rx1 + lx0) / 2
        cl = np.zeros_like(cr); ys, xs = np.nonzero(cr)
        xmir = np.clip(np.round(2 * mid - xs).astype(int), 0, Wp - 1); cl[ys, xmir] = 1
        cl = cv2.morphologyEx(cl, cv2.MORPH_CLOSE, np.ones((3, 3), np.uint8))
    lx0, lx1, ly0, ly1 = box(cl)
    cpx = (lx0 + lx1) / 2 - (rx0 + rx1) / 2
    sx = sy = (A + DBL) / cpx
    frame = (g <= 180).astype(np.uint8)
    n, lab, st, _ = cv2.connectedComponentsWithStats(frame, 8)
    big = 1 + int(np.argmax(st[1:, 4]))
    fr = (lab == big).astype(np.uint8)
    xm = int(round((rx1 + lx0) / 2)); col = fr[:, xm]; ys = np.nonzero(col)[0]
    run_end = ys[0]
    while run_end + 1 < H and col[run_end + 1]:
        run_end += 1
    oyb = run_end
    toMM = lambda x, y: (round(float((x - xm) * sx), 2), round(float((oyb - y) * sy), 2))
    return {"img": img, "g": g, "cr": cr, "cl": cl, "fr": fr, "sx": sx, "sy": sy, "xm": xm, "oyb": oyb, "toMM": toMM,
            "rbox": (rx0, rx1, ry0, ry1), "lbox": (lx0, lx1, ly0, ly1)}


def validate():
    lens = json.loads((ROOT / "results/12-lens/lens-29.json").read_text(encoding="utf-8"))["records"]
    front = {f["spec"]: f for f in json.loads((ROOT / "results/13-front/front-29.json").read_text(encoding="utf-8"))["records"]}
    worst = 0.0
    for r in lens:
        m = front_map(r); rx0, rx1, ry0, ry1 = m["rbox"]; lx0, lx1, ly0, ly1 = m["lbox"]
        got = {"right": m["toMM"]((rx0 + rx1) / 2, (ry0 + ry1) / 2), "left": m["toMM"]((lx0 + lx1) / 2, (ly0 + ly1) / 2)}
        for s in ("right", "left"):
            exp = front[r["spec"]]["lens_centres_mm"][s]
            worst = max(worst, abs(got[s][0] - exp[0]), abs(got[s][1] - exp[1]))
    return worst


if __name__ == "__main__":
    w = validate()
    print(f"worst lens-centre difference vs front-29.json: {w:.3f} mm ->", "OK" if w <= 0.01 else "MISMATCH")
