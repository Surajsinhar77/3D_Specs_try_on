"""Item 13 front: data check BEFORE any build (2026-12-14). Reads only; writes results/13-front/data_check.json.
Per spec: lens record, front photo (same as lens), edges the spec touches (dark pixels grey <= 180 within
3 px of a border), seller W and definition, W - (2A + DBL), x/y scale mismatch % (section 4.2), other views,
material."""
import json, re
from pathlib import Path
import cv2, numpy as np

ROOT = Path(__file__).resolve().parents[2]
lens = json.loads((ROOT / "results/12-lens/lens-29.json").read_text(encoding="utf-8"))["records"]
OUT = ROOT / "results/13-front"; OUT.mkdir(parents=True, exist_ok=True)
# v2 (2026-12-15, owner's review; research/14-hinge.md 13): a seller's stated MEASURING INSTRUCTION is kept apart from
# whether each published width follows it and from numeric consistency (checked separately; Suze = apparent conflict).
DEF = {"Zenni": "measuring instruction: hinge screw to hinge screw (Zenni help page and blog); published width follows it: "
                "not established; numeric consistency with the measured front: checked separately",
       "EyeBuyDirect": "measuring instruction: temple screw to temple screw (shop FAQ on 12 of 12 saved product pages); "
                       "published width follows it: not established; numeric consistency with the measured front: checked "
                       "separately (apparent conflict on Suze)"}
rows = []
for r in lens:
    folder = Path(r["folder"]); photo = Path(r["front_photo"])
    d = json.loads((folder / "sizes.json").read_text(encoding="utf-8"))
    img = cv2.imread(str(photo)); g = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY) if img is not None else None
    cut = []
    if g is not None:
        dark = g <= 180
        for name, band in (("top", dark[:3]), ("bottom", dark[-3:]), ("left", dark[:, :3]), ("right", dark[:, -3:])):
            if band.sum() > 5:
                cut.append(name)
    views = sorted({p.get("view", "?").split(" ")[0] for p in d.get("photos", [])})
    A = r["lens_width"]["value"]; B = r["lens_height"]["value"]; DBL = r["lens_position"]["gap_between_lenses_bridge"]["value"]
    W = r["lens_position"]["total_front_width"]["value"]
    bpred = r["seller_conflict"]["lens_height_check"]["value"] + B   # A x photo ratio
    mismatch = round(100 * (B / bpred - 1), 2)
    mat = (d.get("page_text_lines") or {}).get("Material") or d.get("material") or "not listed"
    rows.append({
        "spec": r["spec"], "shop": r["shop"], "lens_record": True,
        "front_photo_exists": photo.exists(), "front_photo_same_as_lens": True,
        "photo_px": None if g is None else f"{g.shape[1]}x{g.shape[0]}",
        "spec_touches_edge": cut, "A": A, "B": B, "DBL": DBL, "W": W,
        "W_definition": DEF.get(r["shop"], "unknown"),
        "W_minus_2A_DBL": None if W is None else round(W - 2 * A - DBL, 2),
        "W_conflict_lens_step": r["seller_conflict"]["conflict"],
        "xy_scale_mismatch_pct": mismatch, "mismatch_over_3pct": abs(mismatch) > 3,
        "views": views, "material": mat})
(OUT / "data_check.json").write_text(json.dumps(rows, indent=1), encoding="utf-8")
for x in rows:
    print(f'{x["spec"][:30]:30s} {x["shop"][:5]} {x["photo_px"]} cut={",".join(x["spec_touches_edge"]) or "-"} '
          f'W={x["W"]} gap={x["W_minus_2A_DBL"]} xy={x["xy_scale_mismatch_pct"]}% views={"/".join(x["views"])} mat={x["material"]}')
print("photos missing:", sum(not x["front_photo_exists"] for x in rows))
print("cut:", sum(bool(x["spec_touches_edge"]) for x in rows), "| side-cut:", sum(any(s in ("left", "right") for s in x["spec_touches_edge"]) for x in rows))
print("W gap < 4:", sum(x["W_minus_2A_DBL"] < 4 for x in rows), "| xy mismatch > 3%:", sum(x["mismatch_over_3pct"] for x in rows))
