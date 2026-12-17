"""Item 14 hinge: build the hinge record for all 29 specs, following research/14-hinge.md section 8.2 exactly.
Inputs: results/12-lens/lens-29.json, results/13-front/front-29.json, data/.../sizes.json (+ saved Zenni page for
its featureList), results/14-hinge/marks/marks.json (check C4 only).
Output: results/14-hinge/hinge-29.json (schema hinge-v1) and results/14-hinge/<spec>_hinge.jpg."""
import json, re, sys, statistics, pathlib
import cv2
import numpy as np

HERE = pathlib.Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import front_map as fm  # noqa: E402

ROOT = HERE.parents[1]
OUT = ROOT / "results/14-hinge"
NM = "not measurable (photo cut)"
V = lambda v, u, s: {"value": v, "unit": u, "source": s}

lens = json.loads((ROOT / "results/12-lens/lens-29.json").read_text(encoding="utf-8"))["records"]
front = {f["spec"]: f for f in json.loads((ROOT / "results/13-front/front-29.json").read_text(encoding="utf-8"))["records"]}
marks = {m["spec"]: m for m in json.loads((OUT / "marks/marks.json").read_text(encoding="utf-8"))}

# inset = |outer edge point x| - W/2 on the Zenni specs that have both outer edge points (same edge points the
# EyeBuyDirect x uses; v1 hard-coded T3's values, which used the outermost pixel instead: ~0.2 mm mismatch, fixed)
ZENNI_INSETS = []
for _r in lens:
    if _r["shop"].startswith("Zenni"):
        _e = front[_r["spec"]]["front_outer_edge_point_mm"]
        if NM not in (_e["right"]["value"], _e["left"]["value"]):
            _W = _r["lens_position"]["total_front_width"]["value"]
            ZENNI_INSETS.append(round((abs(_e["right"]["value"][0]) + abs(_e["left"]["value"][0])) / 2 - _W / 2, 2))
INSET = round(statistics.median(ZENNI_INSETS), 2)
INSET_MIN, INSET_MAX = min(ZENNI_INSETS), max(ZENNI_INSETS)
MOUNT_SEEN = {"Aura", "Hubris", "Morla", "Romy", "Mandi", "Pacific", "125221", "220421", "4444921"}  # section 1, by eye
LONG_HOUSING_SEEN = {"Bristol", "Effect", "Morla", "Tower", "Emory", "Finn", "Mandi"}               # section 1, by eye
Z_GUESS = 5.0


def key(r):
    return r["product_id"] if r["shop"].startswith("Zenni") else r["spec"]


def seller(r):
    s = json.loads((pathlib.Path(r["folder"]) / "sizes.json").read_text(encoding="utf-8"))
    if r["shop"].startswith("Zenni"):
        tl = s["listed_sizes_as_written"]["Temple Length"]
        temple = float(re.match(r"\s*(\d+(?:\.\d+)?)", tl).group(1))
        page = pathlib.Path(s["page_copy"]).read_text(encoding="utf-8", errors="ignore")
        fl = re.search(r'featureList\\?":\[(.*?)\]', page)
        spring = bool(fl and re.search(r"Spring Hinges", fl.group(1)))
    else:
        temple = float(s["listed_sizes_mm"]["Arm Width (temple length; EyeBuyDirect's own label)"])
        spring = "spring" in s.get("attrs_from_page_json", [])
    return temple, spring


# y GUESS fallback for specs without an outer edge point: median offset (outer edge y - lens box top)
offs = []
for r in lens:
    f = front[r["spec"]]; B = r["lens_height"]["value"]
    for s in ("right", "left"):
        e = f["front_outer_edge_point_mm"][s]["value"]
        if e != NM:
            offs.append(e[1] - (f["lens_centres_mm"][s][1] + B / 2))
Y_OFF = round(statistics.median(offs), 2)


def build(r):
    f = front[r["spec"]]; zen = r["shop"].startswith("Zenni"); B = r["lens_height"]["value"]
    W = r["lens_position"]["total_front_width"]["value"]
    temple, spring = seller(r)
    rec = {"spec": r["spec"], "shop": r["shop"], "use": "INTERNAL R&D ONLY", "schema_note": "hinge-v1",
           "frame": "front frame: mm; origin nose-rest point; x across (+ = wearer's left = image right); y up; z backwards from the front face",
           "what_this_is_not": "not a measured hinge; no true hinge positions exist for these specs (14-hinge.md 5, 8)"}
    sides = {}
    for s, sign in (("right", -1), ("left", 1)):
        e = f["front_outer_edge_point_mm"][s]["value"]
        # labels v2 (owner's review 2026-12-15): Zenni = seller SEPARATION + a centring assumption; EyeBuyDirect =
        # cross-seller heuristic (GUESS); the Zenni inset range is an observed sample range, not an error bound
        if zen:
            x = V(round(sign * W / 2, 2), "mm", "SELLER SEPARATION (Zenni W = hinge screw to hinge screw) + centring on the origin ASSUMED ("
                  + ("indirectly supported: outer-edge midpoint and bridge centre within 0.2 mm" if e != NM else "side-cut photo: bridge centre only") + ")")
        else:
            x = V(round(e[0] - sign * INSET, 2), "mm", f"GUESS (cross-seller heuristic: front outer edge point minus {INSET} mm, the median inset of {len(ZENNI_INSETS)} Zenni frames; no evidence it transfers to EyeBuyDirect)")
            x["zenni_sample_range_not_an_error_bound"] = [round(e[0] - sign * INSET_MIN, 2), round(e[0] - sign * INSET_MAX, 2)]
        if e != NM:
            y = V(round(e[1], 2), "mm", "GUESS (= y of the front outer edge point; y could not be measured, 14-hinge.md 8.1)")
        else:
            y = V(round(f["lens_centres_mm"][s][1] + B / 2 + Y_OFF, 2), "mm",
                  f"GUESS (lens box top + {Y_OFF} mm, the median outer-edge offset of the other specs; photo cut)")
        sides[s] = {"pivot_x": x, "pivot_y": y, "pivot_z": V(Z_GUESS, "mm", "GUESS (= front depth guess; hinge at the back face)"),
                    "pin_direction": V([0, 1, 0], "unit vector", "GUESS (vertical)"),
                    "opening_angle": V(90, "degrees", "GUESS (design value; not the photo pose)"),
                    "hardware_size": V("not measurable", None, "no reliable scale in the side photos (14-hinge.md 8.1)")}
    rec["right"], rec["left"] = sides["right"], sides["left"]
    k = key(r)
    rec["hinge_type"] = V("spring" if spring else "not listed", None, "SELLER " + ("feature list" if zen else "feature tag"))
    rec["long_housing_seen_in_side_photo"] = V(k in LONG_HOUSING_SEEN, None, "PHOTO OBSERVATION (by eye, 14-hinge.md 1)")
    rec["mounting_style"] = V("rivet-like marks visible" if k in MOUNT_SEEN else "mounting style not determined", None,
                              "PHOTO OBSERVATION (by eye; a mark is not proof of a rivet)")
    rec["temple_length"] = V(temple, "mm", "SELLER (whole temple; for the temple step; not a hinge size)")
    # checks
    ch = {}
    eR, eL = f["front_outer_edge_point_mm"]["right"]["value"], f["front_outer_edge_point_mm"]["left"]["value"]
    if not zen:
        d = round(abs(rec["left"]["pivot_x"]["value"]) - abs(rec["right"]["pivot_x"]["value"]), 2)
        ch["C1_left_right_x_mm"] = {"value": d, "warning": abs(d) > 2}
    elif NM not in (eR, eL):
        inside = all(abs(rec[s]["pivot_x"]["value"]) <= abs(e[0]) for s, e in (("right", eR), ("left", eL)))
        ch["C2_pivot_inside_outline"] = {"value": inside, "warning": not inside,
                                         "inset_per_side_mm": [round(abs(eR[0]) - W / 2, 2), round(abs(eL[0]) - W / 2, 2)]}
    A = r["lens_width"]["value"]
    marg = [round(abs(rec[s]["pivot_x"]["value"]) - (abs(f["lens_centres_mm"][s][0]) + A / 2), 2) for s in ("right", "left")]
    ch["C6_x_beyond_lens_box_edge_mm"] = {"value": marg, "warning": min(marg) <= 0,
                                          "note": ("x is within the lens BOX width; this is width arithmetic only (seller definitions may differ), "
                                                   "not proof of an impossible point: see C7") if min(marg) <= 0 else "ok"}
    # C7 (owner's review 2026-12-15): 2D distance from the pivot to the real lens OUTLINE (seller A x B size), > 0 = outside
    uvk = {"right": "right_lens_outline_uv", "left": "left_lens_outline_uv"}
    c7 = []
    for s in ("right", "left"):
        cx, cy = f["lens_centres_mm"][s]
        P = np.array([((cx - A / 2 + u * A) * 100, (cy + B / 2 - v * B) * 100) for u, v in r["lens_shape"][uvk[s]]["value"]], np.float32).reshape(-1, 1, 2)
        c7.append(round(-cv2.pointPolygonTest(P, (rec[s]["pivot_x"]["value"] * 100, rec[s]["pivot_y"]["value"] * 100), True) / 100, 2))
    ch["C7_distance_outside_lens_outline_mm"] = {"value": c7, "fail": min(c7) <= 0}
    ch["C3_y_left_minus_right_mm"] =round(rec["left"]["pivot_y"]["value"] - rec["right"]["pivot_y"]["value"], 2)
    if k in MOUNT_SEEN:
        mr = [m for m in marks[r["spec"]]["marks"] if m["side"] == "right"]
        ml = [m for m in marks[r["spec"]]["marks"] if m["side"] == "left"]
        pairs = [(a, b) for a in mr for b in ml if abs(a["centre_mm"][1] - b["centre_mm"][1]) <= 1
                 and abs(a["centre_mm"][0] + b["centre_mm"][0]) <= 2]
        if pairs:
            hy = statistics.mean([(a["centre_mm"][1] + b["centre_mm"][1]) / 2 for a, b in pairs])
            gy = (rec["right"]["pivot_y"]["value"] + rec["left"]["pivot_y"]["value"]) / 2
            ch["C4_mark_height_vs_y_guess_mm"] = {"mark_mean_y": round(hy, 2), "guess_mean_y": round(gy, 2),
                                                  "difference": round(hy - gy, 2), "pairs": len(pairs), "note": "info only"}
        else:
            ch["C4_mark_height_vs_y_guess_mm"] = {"note": "no symmetric mark pair found automatically"}
    rec["checks"] = ch
    # overlay on the front photo
    m = fm.front_map(r); ov = m["img"].copy()
    for s in ("right", "left"):
        X = rec[s]["pivot_x"]["value"]; Y = rec[s]["pivot_y"]["value"]
        px, py = int(round(X / m["sx"] + m["xm"])), int(round(m["oyb"] - Y / m["sy"]))
        cv2.circle(ov, (px, py), 12, (0, 0, 255), -1)
        if "zenni_sample_range_not_an_error_bound" in rec[s]["pivot_x"]:
            a, b = [int(round(v / m["sx"] + m["xm"])) for v in rec[s]["pivot_x"]["zenni_sample_range_not_an_error_bound"]]
            cv2.line(ov, (a, py), (b, py), (0, 0, 255), 3)
    cv2.imwrite(str(OUT / (r["spec"].replace(" ", "_").replace("#", "") + "_hinge.jpg")), ov)
    return rec


recs = [build(r) for r in lens]
(OUT / "hinge-29.json").write_text(json.dumps({"schema": "hinge-v1", "count": len(recs), "rules": "research/14-hinge.md section 8.2",
                                               "inset_mm": INSET, "y_guess_offset_mm": Y_OFF, "records": recs}, indent=1), encoding="utf-8")
print("ZENNI_INSETS", ZENNI_INSETS, "INSET", INSET, "Y_OFF", Y_OFF, "n_offsets", len(offs))
for x in recs:
    c = x["checks"]
    print(f'{x["spec"][:28]:28s} xR={x["right"]["pivot_x"]["value"]:7.2f} xL={x["left"]["pivot_x"]["value"]:7.2f} '
          f'yR={x["right"]["pivot_y"]["value"]:6.2f} yL={x["left"]["pivot_y"]["value"]:6.2f} type={x["hinge_type"]["value"]:10s} '
          f'mount={x["mounting_style"]["value"][:6]} temple={x["temple_length"]["value"]} '
          f'C1={c.get("C1_left_right_x_mm", {}).get("value")} C2={c.get("C2_pivot_inside_outline", {}).get("inset_per_side_mm")} '
          f'C4={c.get("C4_mark_height_vs_y_guess_mm", {}).get("difference", c.get("C4_mark_height_vs_y_guess_mm", {}).get("note"))}')
