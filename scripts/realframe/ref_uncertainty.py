"""r22: the size reference's own uncertainty, from the card pixels only (before any build run).

Usage: python ref_uncertainty.py OUT.json EDGES_009.json EDGES_012.json

For each card photo: how far the mm-per-px at the card's centre moves when every card line is moved
by N(0, 1 px) (500 draws; 1 px because the card edges are blurred over 2 to 3 px); plus the
frame-in-front-of-the-card term (0 to 4 mm, ASSUMED, with Z from f = 600 to 1500 px) and, for the
3-side card #12, the unknown card tilt (0 to 10 degrees, ASSUMED from the tilts of cards 3, 9, 10).
All terms as relative (%) 1-sigma; U95 = 2 x combined. A frame-size check needs the two cards
combined (the copy's scale comes from card #9, the check is card #12).
"""
import json
import math
import sys

import numpy as np

sys.path.insert(0, __import__("os").path.dirname(__import__("os").path.abspath(__file__)))
import card_ref as cr  # noqa: E402


def local_scale(Hm, at_mm):
    # px per mm at a card-plane point, along card x and card y
    def proj(p):
        q = Hm @ np.array([p[0], p[1], 1.0])
        return q[:2] / q[2]
    x, y = at_mm
    sx = np.linalg.norm(proj((x + 1, y)) - proj((x - 1, y))) / 2
    sy = np.linalg.norm(proj((x, y + 1)) - proj((x, y - 1))) / 2
    return sx, sy


def one(info, depth_mm=(0.0, 4.0), tilt_deg=10.0):
    rng = np.random.default_rng(11)
    Hm, kind = cr.mapping(info)
    at = (cr.W / 2, cr.H / 2)
    sx0, sy0 = local_scale(Hm, at)
    draws = []
    for _ in range(500):
        Hj, _ = cr.mapping(info, jitter=1.0, rng=rng)
        draws.append(local_scale(Hj, at))
    d = np.array(draws)
    rel_x = float(np.std(d[:, 0]) / sx0)
    rel_y = float(np.std(d[:, 1]) / sy0)
    card_w_px = sx0 * cr.W
    Zmin = 600 * cr.W / card_w_px
    Zmax = 1500 * cr.W / card_w_px
    dmax = depth_mm[1] / Zmin
    sd_depth = dmax / math.sqrt(12)
    sd_tilt = 0.0 if kind.startswith("homography") else (1 - math.cos(math.radians(tilt_deg))) / math.sqrt(12)
    sd_total = math.sqrt(max(rel_x, rel_y) ** 2 + sd_depth ** 2 + sd_tilt ** 2)
    return {"mapping": kind, "px_per_mm_at_card_centre": [sx0, sy0], "mm_per_px": 1 / ((sx0 + sy0) / 2),
            "card_lines_sd_rel": [rel_x, rel_y], "Z_mm_range": [Zmin, Zmax],
            "depth_term": {"max_rel": dmax, "sd_rel": sd_depth, "one_sided": "true size smaller than measured by 0..max_rel"},
            "tilt_sd_rel": sd_tilt, "total_sd_rel": sd_total, "U95_rel": 2 * sd_total}


def main():
    out = sys.argv[1]
    r9 = one(json.load(open(sys.argv[2], encoding="utf-8")))
    r12 = one(json.load(open(sys.argv[3], encoding="utf-8")))
    comb = math.sqrt(r9["total_sd_rel"] ** 2 + r12["total_sd_rel"] ** 2)
    res = {"card009_scale_source": r9, "card012_check": r12,
           "combined_for_copy_vs_card012": {"sd_rel": comb, "U95_rel": 2 * comb,
                                             "U95_mm_at": {f"{L} mm": 2 * comb * L for L in (20, 40, 45, 50, 70, 130)}},
           "D9_10A_judgeable": {"rule": "reference U95 at most 0.25 mm for A and DBL",
                                "card012_U95_mm_at_45mm": r12["U95_rel"] * 45, "card012_U95_mm_at_20mm": r12["U95_rel"] * 20},
           "not_included": ["card size assumed ID-1 85.60 x 53.98 mm (not measured)", "webcam lens distortion assumed zero",
                            "frame-edge position error on the frame itself (comes from each fit's own bootstrap)"]}
    with open(out, "w", encoding="utf-8") as f:
        json.dump(res, f, indent=1)
    print(json.dumps(res, indent=1))


if __name__ == "__main__":
    main()
