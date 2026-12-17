"""Part 7 methods check (2026-12-16, written BEFORE the run): can any OTHER photo we have give the angle or the wrap?
Maths only, orthographic camera (the most favourable case). Writes results/19-depth-curve/exp/exp_methods.json.

E3 EyeBuyDirect angled side views: camera turned 20, 30, 45 deg off true side; change of the projected front-to-temple
   angle for a front lean of 5 and 10 deg. Rule: usable only if the change is <= 1 deg AND the turn is known.
E5 EyeBuyDirect inside view (from behind, slightly above): the front's top edge appears curved by
   sag_px ~ (half width) * tan(wrap) * sin(elevation). Pairs (wrap, elevation) giving the SAME sag are listed: if
   different wraps give the same picture for plausible elevations, wrap is not identifiable without the elevation.
E7 front view: wrap w shortens a lens's projected width by 1 - cos(w); compared with the seller's whole-mm rounding
   (+-0.5 mm on a 50 mm lens = +-1 %). Rule: wrap is detectable only if 1 - cos(w) > 1 %."""
import json, math, pathlib
import numpy as np

ROOT = pathlib.Path(__file__).resolve().parents[2]
OUT = ROOT / "results/19-depth-curve/exp"; OUT.mkdir(parents=True, exist_ok=True)


def proj_angle(a, t):
    front = np.array([0.0, -math.cos(math.radians(a)), -math.sin(math.radians(a))]); temple = np.array([0.0, 0.0, 1.0])
    ex, ey = np.array([math.sin(math.radians(t)), 0, math.cos(math.radians(t))]), np.array([0, 1.0, 0])
    p = lambda v: np.array([v @ ex, v @ ey]); u, v = p(front), p(temple)
    return math.degrees(math.acos(u @ v / np.linalg.norm(u) / np.linalg.norm(v)))


e3 = [{"front_lean_deg": a, "turn_deg": t, "change_deg": round(proj_angle(a, t) - proj_angle(a, 0), 2)}
      for a in (5.0, 10.0) for t in (20.0, 30.0, 45.0)]
half = 65.0  # mm, about half a 130 mm front (only the ratio matters for identifiability)
target = half * math.tan(math.radians(5)) * math.sin(math.radians(20))
e5 = []
for w in (3.0, 5.0, 8.0, 12.0):
    e = math.degrees(math.asin(min(1.0, target / (half * math.tan(math.radians(w))))))
    e5.append({"wrap_deg": w, "elevation_giving_same_sag_deg": round(e, 1)})
e7 = [{"wrap_deg": w, "projected_shortening_pct": round(100 * (1 - math.cos(math.radians(w))), 2),
       "detectable_vs_1pct_rounding": 100 * (1 - math.cos(math.radians(w))) > 1.0} for w in (3, 5, 8, 10, 15)]
res = {"date": "2026-12-16", "rules": "scripts/19-depth-curve/exp_methods.py docstring (fixed before the run)",
       "E3_angled_side": e3, "E5_inside_view_same_sag": e5, "E7_front_view_wrap": e7}
(OUT / "exp_methods.json").write_text(json.dumps(res, indent=1), encoding="utf-8")
print(json.dumps(res, indent=1))
