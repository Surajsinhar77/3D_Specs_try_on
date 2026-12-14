"""Checker v8, second read-out: per-run long tasks, strip stops over 100 ms and warm-up lengths
(r19 mode B and C, r20 modes on the page), and how many processor-path runs had a whole-picture
median over the 33 ms budget. Run: C:\\Python313\\python.exe scripts/report/checker_v8_extra.py
"""
import json
import os
import glob

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))


def load(p):
    with open(p, encoding="utf-8") as f:
        return json.load(f)


def warmups(s):
    p = s.get("prepare_times_page_ms") or {}
    out = {}
    if p.get("faceModelAt") is not None and p.get("faceWarmAt") is not None:
        out["face_warm"] = round(p["faceWarmAt"] - p["faceModelAt"], 1)
    if p.get("handModelAt") is not None and p.get("endAt") is not None:
        out["handModel_to_end"] = round(p["endAt"] - p["handModelAt"], 1)
    return out


print("=== r19 per run: shop window long tasks and strip stops; warm-ups on the page")
for d in sorted(glob.glob(os.path.join(ROOT, "results/proto/preload/PJ-*"))):
    s = load(os.path.join(d, "summary.json"))
    sw = s.get("shop_window") or {}
    sp = s.get("shop_during_preload") or {}
    print(f"  {s['run']}: window longtasks={sw.get('longtasks')} longest={sw.get('longest_task_ms')} "
          f"strip_gaps>100={sw.get('anim_gaps_over_100ms')} | during preload longtasks={sp.get('longtasks')} "
          f"gaps>100={sp.get('anim_gaps_over_100ms')} | {warmups(s)} | preload_ms={s.get('preload_duration_ms')}")

print("\n=== r20 per run (WJ, WK): window long tasks, strip gaps > 100 ms, warm-ups on the page, worker times")
for d in sorted(glob.glob(os.path.join(ROOT, "results/proto/warmup/WJ-*")) + glob.glob(os.path.join(ROOT, "results/proto/warmup/WK-*"))):
    s = load(os.path.join(d, "summary.json"))
    sw = s.get("shop_window") or {}
    keys = [k for k in s.keys() if k.startswith("shop_")]
    t8 = s.get("tryon_8s") or {}
    print(f"  {s['run']}: extra={s.get('extra')} window longtasks={sw.get('longtasks')} longest={sw.get('longest_task_ms')} "
          f"gaps>100={sw.get('anim_gaps_over_100ms')} | {warmups(s)} | total_med={t8.get('total_ms_median')} "
          f"fps={t8.get('pictures_per_s')} | shop keys={keys}")

print("\n=== processor-path runs (Bc, Ic, Wck, Jck, Wc, Jc): whole-picture median over 33 ms?")
J = load(os.path.join(ROOT, "results/proto/warmup/judged-warmup-judged+warmup-combo.json"))
over = tot = 0
over4 = tot4 = 0
for name, c in J["cases"].items():
    code = name.split(" ")[0]
    if code in ("Bc", "Ic", "Wck", "Jck", "Wc", "Jc"):
        vals = c["tryon_total_ms"]
        n_over = sum(1 for v in vals if v > 33.0)
        print(f"  {name}: {vals} -> over 33 ms: {n_over} of {len(vals)}")
        over += n_over
        tot += len(vals)
        if code in ("Bc", "Ic", "Wck", "Jck"):
            over4 += n_over
            tot4 += len(vals)
print(f"  Bc+Ic+Wck+Jck: {over4} of {tot4} run medians over 33 ms; all six processor modes: {over} of {tot}")

print("\n=== ratios")
r19 = load(os.path.join(ROOT, "results/proto/preload/summary-preload-judged.json"))["groups"]
a19, b19 = r19["A@30000"]["click_to_first_glasses_ms"], r19["B@30000"]["click_to_first_glasses_ms"]
a20 = J["cases"]["A (today) @ 30 s"]["click_to_glasses_ms"]
b20 = J["cases"]["B (r19 preload) @ 30 s"]["click_to_glasses_ms"]
med = lambda v: sorted(v)[len(v) // 2]
print(f"  r19 A/B medians {med(a19)}/{med(b19)} = {med(a19)/med(b19):.2f}; extremes {min(a19)/max(b19):.2f} to {max(a19)/min(b19):.2f}")
print(f"  r20 A/B medians {med(a20)}/{med(b20)} = {med(a20)/med(b20):.2f}; extremes {min(a20)/max(b20):.2f} to {max(a20)/min(b20):.2f}")
print(f"  Fittingbox 3400-4900 ms against B 423-481 ms: {3400/481:.1f} to {4900/423:.1f}")
SF = load(os.path.join(ROOT, "results/proto/warmup/checks/summary-small-face.json"))
g, c = SF["land-gpu"]["warm1_ms"], SF["land-cpu"]["warm1_ms"]
print(f"  face warm-up GPU/CPU: medians {med(g)}/{med(c)} = {med(g)/med(c):.1f}; extremes {min(g)/max(c):.1f} to {max(g)/min(c):.1f}")
wg = [w["faceWarm"] for case in ("W (worker, graphics chip) @ 30 s", "W (worker, graphics chip) @ 2 s") for w in J["cases"][case]["worker_ms"]]
wg += [w["handWarm"] for case in ("W (worker, graphics chip) @ 30 s", "W (worker, graphics chip) @ 2 s") for w in J["cases"][case]["worker_ms"]]
wc = []
for case in ("Wc (worker, processor) @ 30 s", "Wc (worker, processor) @ 2 s", "Wck (Wc + no dropped camera pictures) @ 30 s",
             "Jc (sign of interest + worker on the processor) @ 30 s", "Jc (sign of interest + worker on the processor) @ 2 s",
             "Jck (Jc + no dropped camera pictures) @ 2 s"):
    for w in J["cases"][case]["worker_ms"]:
        wc += [w["faceWarm"], w["handWarm"]]
print(f"  worker warm-ups GPU {min(wg)}-{max(wg)} ms; CPU {min(wc)}-{max(wc)} ms; ratio medians {med(wg)/med(wc):.1f}")
