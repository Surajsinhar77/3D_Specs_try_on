"""Front-face marks (rivet-like dots) and visible hinge hardware in the FRONT photo, in the front's mm frame.
Rule (fixed before the run): a mark = a small bright component (grey > 150; 15 px <= area <= 0.15% of the
image) inside the frame's outer outline, not touching the background, not inside or next to a lens opening
(lens masks dilated 15 px), and lying between the lens box's outer edge and the front's outer edge on that side.
Also: metal hardware that sticks OUT beyond the frame outline at the outer ends (bright, low saturation,
touching the frame, outside the outline) = 'visible hinge hardware'.
Writes results/14-hinge/marks/<spec>_marks.jpg and marks.json. Read-only on the data."""
import json, sys, pathlib
import cv2, numpy as np

HERE = pathlib.Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import front_map as fm  # noqa: E402

ROOT = HERE.parents[1]
OUT = ROOT / "results/14-hinge/marks"
OUT.mkdir(parents=True, exist_ok=True)


def run(r):
    m = fm.front_map(r); img, g, fr = m["img"], m["g"], m["fr"]; H, W = g.shape
    cs, _ = cv2.findContours(fr, cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_NONE)
    oc = max(cs, key=cv2.contourArea)
    outer = np.zeros_like(fr); cv2.drawContours(outer, [oc], -1, 1, -1)
    lens = cv2.dilate(((m["cr"] > 0) | (m["cl"] > 0)).astype(np.uint8), np.ones((31, 31), np.uint8))
    bright = ((g > 150) & (outer > 0) & (lens == 0)).astype(np.uint8)
    n, lab, st, cen = cv2.connectedComponentsWithStats(bright, 8)
    ox0 = int(np.nonzero(outer.any(axis=0))[0].min()); ox1 = int(np.nonzero(outer.any(axis=0))[0].max())
    rx0 = m["rbox"][0]; lx1 = m["lbox"][1]
    marks = []
    for i in range(1, n):
        x, y, w, h, a = st[i]
        if a < 15 or a > 0.0015 * H * W:
            continue
        cx, cy = cen[i]
        side = "right" if cx < rx0 else ("left" if cx > lx1 else None)   # wearer's right = image left
        if side is None:
            continue
        marks.append({"side": side, "centre_mm": m["toMM"](cx, cy), "area_px": int(a)})
    # hardware outside the outline at the outer ends
    hsv = cv2.cvtColor(img, cv2.COLOR_BGR2HSV)
    metal = ((hsv[:, :, 1] < 120) & (g > 110) & (g < 235) & (outer == 0)).astype(np.uint8)
    near_frame = cv2.dilate(fr, np.ones((7, 7), np.uint8))
    hw = []
    n2, lab2, st2, cen2 = cv2.connectedComponentsWithStats(metal & near_frame, 8)
    for i in range(1, n2):
        x, y, w, h, a = st2[i]
        cx, cy = cen2[i]
        if a < 150 or not (cx < ox0 + 0.04 * W or cx > ox1 - 0.04 * W):
            continue
        hw.append({"side": "right" if cx < W / 2 else "left", "centre_mm": m["toMM"](cx, cy), "area_px": int(a)})
    ov = img.copy()
    for k in marks:
        x = int(k["centre_mm"][0] / m["sx"] + m["xm"]); y = int(m["oyb"] - k["centre_mm"][1] / m["sy"])
        cv2.circle(ov, (x, y), 14, (0, 0, 255), 3)
    for k in hw:
        x = int(k["centre_mm"][0] / m["sx"] + m["xm"]); y = int(m["oyb"] - k["centre_mm"][1] / m["sy"])
        cv2.rectangle(ov, (x - 20, y - 20), (x + 20, y + 20), (255, 0, 255), 3)
    cv2.imwrite(str(OUT / (r["spec"].replace(" ", "_").replace("#", "") + "_marks.jpg")), ov)
    return {"spec": r["spec"], "marks": marks, "hardware_outside_outline": hw}


if __name__ == "__main__":
    lens = json.loads((ROOT / "results/12-lens/lens-29.json").read_text(encoding="utf-8"))["records"]
    res = [run(r) for r in lens]
    (OUT / "marks.json").write_text(json.dumps(res, indent=1), encoding="utf-8")
    for x in res:
        print(x["spec"][:28].ljust(28), "marks", [(k["side"][0], k["centre_mm"]) for k in x["marks"]],
              "| hw", [(k["side"][0], k["centre_mm"], k["area_px"]) for k in x["hardware_outside_outline"]])
