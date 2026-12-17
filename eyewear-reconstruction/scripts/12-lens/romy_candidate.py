"""Romy right-lens repair (owner's word 2026-12-15: merge into lens-29.json and re-lock).
Repair only the blocked nose-side segment of Romy's right lens (image left): Romy's left lens mirrored about
the bridge centre, added ONLY in the lower nose-side quarter of the right lens box; the join is smoothed
(Gaussian blur sigma 3 px, threshold half). Label: ESTIMATE.
candidate_mask(gray) is imported by scripts/13-front/build_front.py through the record's "lens_override".
Run as a script: writes the merged outline into results/12-lens/lens-29.json (old outline kept) and an overlay."""
import json, sys
from pathlib import Path
import cv2, numpy as np
HERE = Path(__file__).resolve().parent; ROOT = HERE.parents[1]
sys.path.insert(0, str(HERE)); import remove_arm as ra


def _box(m):
    ys, xs = np.nonzero(m); return xs.min(), xs.max(), ys.min(), ys.max()


def candidate_mask(g):
    _, mr, ml = ra.openings(g); _, cr, _ = ra.clean(mr, True); _, cl, _ = ra.clean(ml, False)
    x0, x1, y0, y1 = _box(cr); lx0 = _box(cl)[0]; mid = (x1 + lx0) / 2
    ys, xs = np.nonzero(cl); mir = np.zeros_like(cr)
    mir[ys, np.clip(np.round(2 * mid - xs).astype(int), 0, g.shape[1] - 1)] = 1
    mir = cv2.morphologyEx(mir, cv2.MORPH_CLOSE, np.ones((3, 3), np.uint8))
    zone = np.zeros_like(cr); zone[(y0 + y1) // 2:, (x0 + x1) // 2:] = 1
    cand = (cr | (mir & zone)).astype(np.uint8)
    sm = cv2.GaussianBlur(cand.astype(np.float32), (0, 0), 3) > 0.5
    return cr, (sm | cr.astype(bool)).astype(np.uint8)   # smoothing never removes original lens pixels


if __name__ == "__main__":
    p = ROOT / "results/12-lens/lens-29.json"; data = json.loads(p.read_text(encoding="utf-8"))
    r = next(x for x in data["records"] if x["spec"] == "Romy")
    img = cv2.imread(r["front_photo"]); g = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)
    cr, cand = candidate_mask(g)
    added = int(cand.sum() - cr.sum())
    cs, _ = cv2.findContours(cand, cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_NONE)
    c = max(cs, key=cv2.contourArea); c = cv2.approxPolyDP(c, 0.0025 * cv2.arcLength(c, True), True)[:, 0, :].astype(float)
    a0, b0 = c.min(0); a1, b1 = c.max(0)
    uv = [[round((x - a0) / (a1 - a0), 4), round((y - b0) / (b1 - b0), 4)] for x, y in c]
    sh = r["lens_shape"]
    if "raw_right_lens_outline_uv_before_repair" not in sh:
        sh["raw_right_lens_outline_uv_before_repair"] = sh["right_lens_outline_uv"]["value"]
    sh["right_lens_outline_uv"] = {"value": uv, "unit": "none (0..1 of lens box)",
                                   "source": "ESTIMATE in the lower nose-side quarter (left lens mirrored, join smoothed); PHOTO SHAPE elsewhere"}
    r["lens_override"] = "romy_candidate.candidate_mask"
    r["known_problem"] = ("right lens: the far temple arm showed on the NOSE side and was kept by the lens rule; repaired "
                          "2026-12-15 (owner's word) in the lower nose-side quarter only; old outline kept")
    data["locked"] = {"status": "LOCKED", "date": "2026-12-15", "note": "re-locked after the Romy repair (owner's word)"}
    p.write_text(json.dumps(data, indent=1), encoding="utf-8")
    ov = img.copy()
    for m, col in ((cr, (0, 0, 255)), (cand, (0, 200, 0))):
        k, _ = cv2.findContours(m.astype(np.uint8), cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_NONE); cv2.drawContours(ov, k, -1, col, 2)
    x0, x1, y0, y1 = _box(cr)
    (ROOT.parent / "work/13-tmp").mkdir(parents=True, exist_ok=True)
    cv2.imwrite(str(ROOT.parent / "work/13-tmp/romy_merged.jpg"), ov[y0 - 40:y1 + 40, x0 - 40:x1 + 120])
    print("added pixels", added, "points", len(uv))
