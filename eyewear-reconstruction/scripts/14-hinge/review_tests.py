"""Hinge review tests (2026-12-15), read-only on results.
T2: per spec: shop, seller W, front width (photo, lens anchor), front width - W, half of it (implied hinge inset per
side IF W were hinge-to-hinge), outer edge points x, the midpoint of the outer edge points (c candidate), bridge
centre offset (check 18)."""
import json, pathlib

ROOT = pathlib.Path(__file__).resolve().parents[2]
front = json.loads((ROOT / "results/13-front/front-29.json").read_text(encoding="utf-8"))["records"]
lens = {r["spec"]: r for r in json.loads((ROOT / "results/12-lens/lens-29.json").read_text(encoding="utf-8"))["records"]}
NM = "not measurable (photo cut)"
for r in front:
    W = lens[r["spec"]]["lens_position"]["total_front_width"]["value"]
    fw = r["front_width"]["value"]
    e = r["front_outer_edge_point_mm"]
    eR, eL = e["right"]["value"], e["left"]["value"]
    mid = None if NM in (eR, eL) else round((eR[0] + eL[0]) / 2, 2)
    d = None if fw == NM else round(fw - W, 2)
    print(f'{r["shop"][:5]:5s} {r["spec"][:30]:30s} W={W:6.1f} front={fw if fw == NM else round(fw, 2)!s:>8} '
          f'front-W={d!s:>6} per_side={None if d is None else round(d / 2, 2)!s:>6} '
          f'edge_mid_c={mid!s:>6} bridge_off={r["checks"]["18_bridge_centre_offset_mm"]["value"]}')
