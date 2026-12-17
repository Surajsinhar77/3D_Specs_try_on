"""Study 17, S6-A test of two hypotheses on the 29 (explanations are hypotheses until tested: mistake 42).
H-W: the +10 mm width error comes from the temples seen in the front photo. Test: results/13-front/front-29.json
     front_width (made after the arm was removed, 12-lens remove_arm) vs seller W, next to this module's W_pred.
     If front-29 is near W while W_pred is +10, H-W holds.
H-B: the +1.1 mm lens height error (EyeBuyDirect) comes from the groove inset (visible opening smaller than the
     lens by inset i per side): B = aspect x (A - 2 ih) + 2 iv. Test with front-29's per-spec insets AND with their
     median (the only form usable on new frames). If the corrected error is centred near 0, H-B holds.
Reads only; prints.
"""
import json
import pathlib
import statistics as st

ER = pathlib.Path(__file__).resolve().parents[2]
mine = {r["spec"]: r for r in json.loads((ER / "results/17-study/s6a-front-29.json").read_text(encoding="utf-8"))}
F = {r["spec"]: r for r in json.loads((ER / "results/13-front/front-29.json").read_text(encoding="utf-8"))["records"]}


def f(x):
    try:
        return float(x)
    except Exception:
        return None


rows = []
for spec, m in mine.items():
    if m.get("status") != "measured" or spec not in F:
        continue
    fr = F[spec]
    ih = f(fr["checks"]["12_groove_inset_horizontal"]["value_mm_per_side"])
    iv = f(fr["checks"]["12b_groove_inset_vertical"]["value_mm_per_side"])
    rows.append({"spec": spec, "shop": m["shop"], "W": m["W"], "W_pred": m["W_pred"], "W_front29": f(fr["front_width"]["value"]),
                 "A": m["A"], "B": m["B"], "asp": (m["aspect_left"] + m["aspect_right"]) / 2, "ih": ih, "iv": iv,
                 "touch": m["touches_border"]})
ihm = st.median([r["ih"] for r in rows if r["ih"] is not None]); ivm = st.median([r["iv"] for r in rows if r["iv"] is not None])
print(f"median insets: horizontal {ihm:.2f} mm, vertical {ivm:.2f} mm per side")
for shop in ("ebd", "zenni"):
    rr = [r for r in rows if r["shop"] == shop]
    e_mine = [r["W_pred"] - r["W"] for r in rr if r["W"]]
    e_f29 = [r["W_front29"] - r["W"] for r in rr if r["W"] and r["W_front29"]]
    print(f"{shop} H-W: W_pred-W median {st.median(e_mine):+.2f} | front29-W median {st.median(e_f29):+.2f} "
          f"(n {len(e_f29)}) | photos touching border {sum(r['touch'] for r in rr)} of {len(rr)}")
    raw = [r["asp"] * r["A"] - r["B"] for r in rr]
    per = [r["asp"] * (r["A"] - 2 * r["ih"]) + 2 * r["iv"] - r["B"] for r in rr if r["ih"] is not None and r["iv"] is not None]
    med = [r["asp"] * (r["A"] - 2 * ihm) + 2 * ivm - r["B"] for r in rr]
    ab = lambda v: st.median([abs(x) for x in v])
    print(f"{shop} H-B: raw signed {st.median(raw):+.2f} |err| {ab(raw):.2f} | per-spec insets signed {st.median(per):+.2f} "
          f"|err| {ab(per):.2f} | median insets signed {st.median(med):+.2f} |err| {ab(med):.2f}")
