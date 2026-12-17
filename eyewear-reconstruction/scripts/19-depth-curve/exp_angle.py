"""Part 7 experiment (2026-12-16, after the owner's review paste; written BEFORE the run). Not a build: decides whether
the side-photo front-to-temple angle and a front depth are usable at all. Reads only; writes results/19-depth-curve/exp/.

E1 (maths, no photos): orthographic camera turned by yaw t (0, 5, 10, 15 deg) away from true side. Front edge in 3D =
   (0, cos a, sin a) (a = front lean back from vertical), temple = (s, 0, 1) normalised with spread s = tan(sp),
   sp 0 or 8 deg. Project onto the camera plane; report the projected front-to-temple angle minus the true one.
E2 (the 8 Zenni true side photos; bend_iso.json gives flipped, bend_px, l1_px, centre_px):
   - flip if flipped (front at the left); root_x = bend_x - l1_px; frame pixels = grey <= 110.
   - temple band rows = the centre line's y at root_x +- band_px/2 (excluded).
   - per row below the temple band, within columns 0..root_x+10: back edge = rightmost frame pixel; front silhouette
     = leftmost frame pixel; CUT if the leftmost is at column <= 1 on more than 5 % of those rows.
   - fit x = m*y + c (least squares) to the back-edge points of the upper 60 % of the front below the temple band
     (the endpiece / outer rim part, before the rim turns at the bottom); residual RMS in px.
   - temple axis = least-squares line through centre_px with root_x <= x <= bend_x.
   - projected front-to-temple angle = angle between the back-edge line (pointing down) and the temple axis (pointing
     back), in deg (90 = front square to the temple).
PASS RULES (fixed before the run): the angle is usable as a PHOTO-DERIVED SHAPE ESTIMATE if the back-edge fit works
on >= 6 of 8 frames with RMS <= 2 px and E1 shows <= 1 deg change for yaw <= 10 deg. Depth: a front depth in px can
be used only on frames that are NOT CUT. No mm are computed here (review point 2)."""
import json, math, pathlib
import cv2, numpy as np

ROOT = pathlib.Path(__file__).resolve().parents[2]
OUT = ROOT / "results/19-depth-curve/exp"; OUT.mkdir(parents=True, exist_ok=True)


def ang(u, v):
    u, v = np.asarray(u, float), np.asarray(v, float)
    return math.degrees(math.acos(np.clip(u @ v / np.linalg.norm(u) / np.linalg.norm(v), -1, 1)))


# E1: camera looks along -x (true side: image axes = z (back) to the right, y up). Yaw t turns the view about y.
e1 = []
for a in (5.0, 10.0):
    for sp in (0.0, 8.0):
        front = np.array([0.0, -math.cos(math.radians(a)), -math.sin(math.radians(a))])  # pointing down, leaning back
        temple = np.array([math.tan(math.radians(sp)), 0.0, 1.0])                        # pointing back, spread out
        true = None
        for t in (0.0, 5.0, 10.0, 15.0):
            c, s = math.cos(math.radians(t)), math.sin(math.radians(t))
            ex, ey = np.array([s, 0, c]), np.array([0, 1.0, 0])                          # image right, image up
            p = lambda v: np.array([v @ ex, v @ ey])
            val = ang(p(front), p(temple))
            true = val if t == 0 else true
            e1.append({"front_lean_deg": a, "spread_deg": sp, "yaw_deg": t, "projected_deg": round(val, 3),
                       "change_vs_true_side_deg": round(val - true, 3)})

bend = json.loads((ROOT / "results/15-temple/checks/bend_iso/bend_iso.json").read_text(encoding="utf-8"))
e2, tiles = [], []
for r in bend:
    if r.get("view") != "true side":
        continue
    t = next(iter(r["temples"].values()))
    img = cv2.imread(r["photo"]); img = cv2.flip(img, 1) if r["flipped"] else img
    g = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY); H, W = g.shape; fr = g <= 110
    bx, by = t["bend_px"]; root_x = int(round(bx - t["l1_px"]))
    pts = np.array([p for p in t["centre_px"] if root_x <= p[0] <= bx], float)
    row = {"spec": r["spec"], "root_x": root_x}
    if len(pts) < 20 or root_x < 5:
        row["status"] = "no usable temple axis or root"; e2.append(row); continue
    m_t, c_t = np.polyfit(pts[:, 0], pts[:, 1], 1)                       # temple: y = m_t x + c_t
    y_root = m_t * root_x + c_t; half = t["band_px"] / 2
    cols = slice(0, min(W, root_x + 10))
    back, frontsil = [], []
    for y in range(int(y_root + half) + 2, H):
        xs = np.nonzero(fr[y, cols])[0]
        if len(xs):
            back.append((y, xs.max())); frontsil.append((y, xs.min()))
    if len(back) < 30:
        row["status"] = "front not found below the temple band"; e2.append(row); continue
    back, frontsil = np.array(back, float), np.array(frontsil, float)
    cut_frac = float(np.mean(frontsil[:, 1] <= 1))
    up = back[: int(0.6 * len(back))]
    m_b, c_b = np.polyfit(up[:, 0], up[:, 1], 1)                         # back edge: x = m_b y + c_b
    rms = float(np.sqrt(np.mean((up[:, 1] - (m_b * up[:, 0] + c_b)) ** 2)))
    down = np.array([m_b, 1.0]); backdir = np.array([1.0, m_t])           # image coords (x right, y down)
    a = ang(down, backdir)
    row.update({"status": "measured", "back_edge_rms_px": round(rms, 2), "back_edge_lean_deg": round(math.degrees(math.atan(m_b)), 2),
                "temple_axis_tilt_deg": round(math.degrees(math.atan(m_t)), 2), "projected_front_to_temple_deg": round(a, 2),
                "front_cut_by_border_frac": round(cut_frac, 3), "front_cut": cut_frac > 0.05,
                "front_profile_px_median": None if cut_frac > 0.05 else float(np.median(back[:, 1] - frontsil[:, 1]))})
    e2.append(row)
    vis = img.copy()
    for y, x in up.astype(int):
        vis[y, max(0, x - 1):x + 2] = (0, 0, 255)
    xs = np.arange(root_x, int(bx)); cv2.polylines(vis, [np.stack([xs, (m_t * xs + c_t)], 1).astype(np.int32)], False, (0, 200, 0), 2)
    crop = vis[:, : min(W, root_x + 300)]
    s = 400 / crop.shape[0]; crop = cv2.resize(crop, (int(crop.shape[1] * s), 400))
    cv2.putText(crop, f"{r['product_id']} {a:.1f} cut={row['front_cut']}", (4, 20), cv2.FONT_HERSHEY_SIMPLEX, 0.6, (255, 0, 0), 2)
    tiles.append(crop)

if tiles:
    w = max(t.shape[1] for t in tiles)
    cv2.imwrite(str(OUT / "exp_angle.jpg"), np.vstack([cv2.copyMakeBorder(t, 0, 4, 0, w - t.shape[1], cv2.BORDER_CONSTANT, value=(255, 255, 255)) for t in tiles]))
measured = [x for x in e2 if x.get("status") == "measured"]
ok = [x for x in measured if x["back_edge_rms_px"] <= 2]
e1_max10 = max(abs(x["change_vs_true_side_deg"]) for x in e1 if x["yaw_deg"] <= 10)
res = {"date": "2026-12-16", "rules": "scripts/19-depth-curve/exp_angle.py docstring (fixed before the run)",
       "E1": e1, "E1_max_change_yaw_le_10_deg": round(e1_max10, 3), "E2": e2,
       "verdict": {"back_edge_fit_ok": f"{len(ok)} of {sum(1 for r in bend if r.get('view') == 'true side')}",
                   "angle_usable": len(ok) >= 6 and e1_max10 <= 1.0,
                   "frames_not_cut": sum(1 for x in measured if not x["front_cut"])}}
(OUT / "exp_angle.json").write_text(json.dumps(res, indent=1), encoding="utf-8")
print("E1 max change (yaw<=10):", res["E1_max_change_yaw_le_10_deg"])
for x in e1:
    if x["yaw_deg"] in (10.0, 15.0):
        print("  E1", x)
for x in e2:
    print(x)
print(res["verdict"])
