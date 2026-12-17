"""Independent recompute of every temple formula from the raw inputs (sizes.json text, bend_iso.json, hinge-29.json),
written separately from build_temple.py, compared with temple-29.json. Also: r_offset(d = 0) must equal r_iso."""
import json, math, re, statistics, pathlib

ROOT = pathlib.Path(__file__).resolve().parents[2]
T = json.loads((ROOT / "results/15-temple/temple-29.json").read_text(encoding="utf-8"))
H = {r["spec"]: r for r in json.loads((ROOT / "results/14-hinge/hinge-29.json").read_text(encoding="utf-8"))["records"]}
I = {r["product_id"]: r for r in json.loads((ROOT / "results/15-temple/checks/bend_iso/bend_iso.json").read_text(encoding="utf-8"))}
lens = {r["spec"]: r for r in json.loads((ROOT / "results/12-lens/lens-29.json").read_text(encoding="utf-8"))["records"]}
bad = []


def L_raw(lr):   # independent parse: first number in the seller's temple-length text
    s = json.loads((pathlib.Path(lr["folder"]) / "sizes.json").read_text(encoding="utf-8"))
    txt = json.dumps(s.get("listed_sizes_as_written", {}).get("Temple Length") or
                     s["listed_sizes_mm"]["Arm Width (temple length; EyeBuyDirect's own label)"])
    return float(re.search(r"\d+(\.\d+)?", txt).group(0))


meas = {p for p, b in I.items() if b["view"] == "true side" and not b["tip_cut"] and b["temples"].get("single", {}).get("fit_sane")}
r_med = round(statistics.median(I[p]["temples"]["single"]["r_iso"] for p in meas), 3)
a_med = round(statistics.median(I[p]["temples"]["single"]["tip_axis_angle_deg"] for p in meas), 1)
n = 0
for x in T["records"]:
    lr = lens[x["spec"]]; pid = lr["product_id"]; L = L_raw(lr)
    t = I[pid]["temples"].get("single", {})
    r = t["r_iso"] if pid in meas else r_med; a = t["tip_axis_angle_deg"] if pid in meas else a_med
    if pid in meas:   # r_offset at d = 0 must give back r_iso (k = L / path px)
        k = L / (t["l1_px"] + t["l2_px"])
        if abs(t["l1_px"] * k / L - t["r_iso"]) > 0.0015:
            bad.append(f"{x['spec']}: r_offset(0) != r_iso")
    l1 = r * L; l2 = L - l1
    for s in ("right", "left"):
        h = H[x["spec"]][s]; R = (h["pivot_x"]["value"], h["pivot_y"]["value"], h["pivot_z"]["value"])
        B = (R[0], R[1], R[2] + l1)
        E = (R[0], R[1] - l2 * math.sin(math.radians(a)), R[2] + l1 + l2 * math.cos(math.radians(a)))
        o = x[s]
        checks = [("L", x["temple_length_L"]["value"], L, 1e-9), ("r", o["bend_ratio_r"]["value"], r, 1e-9),
                  ("l1", o["length_to_bend_l1"]["value"], l1, 0.006), ("l2", o["length_of_drop_l2"]["value"], l2, 0.011),
                  ("a", o["tip_angle"]["value"], a, 1e-9)]
        for name, got, want, tol in checks:
            n += 1
            if abs(got - want) > tol:
                bad.append(f"{x['spec']} {s} {name}: {got} vs {want}")
        for name, got, want in (("bend", o["bend_point"]["value"], B), ("end", o["end_point"]["value"], E), ("root", o["root"]["value"], R)):
            n += 1
            if max(abs(g - w) for g, w in zip(got, want)) > 0.02:
                bad.append(f"{x['spec']} {s} {name}: {got} vs {[round(v, 2) for v in want]}")
print("values recomputed independently:", n, "| mismatches:", len(bad), bad[:5])
