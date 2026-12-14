"""Checker v10: recompute r23 test 1 from the raw per-run files (run.json, shop-log.json).
Does NOT import any r23 code. Own definitions:
- click = run.json tryClick.pageMs (page time when the driver sent the click)
- first glasses = shop-log proto.firstGlassesAt
- long tasks = shop-log rec.longtasks [start, duration]; "before the click" = start < click
- pictures in the 8 s after the first glasses = frames whose done_at is in (fg, fg + 8000]
  (also tried: frames whose t is in [fg, fg + 8000))
- per-picture median = median of frames[].total_ms over those pictures; face median of face_ms
- strip gap before click = largest gap between consecutive raf times with both <= click
Then compares with r23's summary.json of the same run.
"""
import json, os, statistics, sys

ROOT = sys.argv[1]
R = os.path.join(ROOT, "results", "proto", "r23")

def load(p):
    with open(p, encoding="utf-8") as f:
        return json.load(f)

def p90(xs):
    xs = sorted(xs)
    if not xs:
        return None
    k = 0.9 * (len(xs) - 1)
    lo = int(k)
    hi = min(lo + 1, len(xs) - 1)
    return xs[lo] + (xs[hi] - xs[lo]) * (k - lo)

rows = []
cases = ["REF", "b", "a", "c1", "c2"]
for case in cases:
    for ct in ("30", "2"):
        for r in (1, 2, 3):
            name = f"T1-{case}-{ct}-{r}"
            d = os.path.join(R, name)
            run = load(os.path.join(d, "run.json"))
            log = load(os.path.join(d, "shop-log.json"))
            summ = load(os.path.join(d, "summary.json"))
            click = run["tryClick"]["pageMs"]
            fg = log["proto"]["firstGlassesAt"]
            c2g = fg - click
            lts = log["rec"]["longtasks"]
            before = [round(x[1]) for x in lts if x[0] < click]
            between = [round(x[1]) for x in lts if click <= x[0] < fg]
            after = [round(x[1]) for x in lts if fg <= x[0] <= fg + 8000]
            frames = log["frames"]
            win = [f for f in frames if f.get("done_at") is not None and fg < f["done_at"] <= fg + 8000]
            win_b = [f for f in frames if fg <= f["t"] < fg + 8000]
            tot = [f["total_ms"] for f in win]
            face = [f["face_ms"] for f in win]
            raf = [t for t in log["raf"] if t <= click]
            gap = max((b - a for a, b in zip(raf, raf[1:])), default=None)
            s8 = summ["tryon_8s"]
            row = {
                "run": name,
                "click": click,
                "c2g_mine": round(c2g, 1),
                "c2g_r23": summ["click_to_first_glasses_ms"],
                "lt_before_mine": before,
                "lt_before_r23": [round(x[1]) for x in summ["before_click"]["longtasks"]],
                "lt_click_to_glasses_mine": between,
                "lt_after8_mine_count": len(after),
                "lt_after8_mine_max": max(after) if after else 0,
                "pics_mine": len(win),
                "pics_mine_by_t": len(win_b),
                "pics_r23": s8["pictures"],
                "med_mine": round(statistics.median(tot), 2) if tot else None,
                "med_r23": s8["total_ms_median"],
                "p90_mine": round(p90(tot), 2) if tot else None,
                "p90_r23": s8["total_ms_p90"],
                "face_med_mine": round(statistics.median(face), 2) if face else None,
                "face_med_r23": s8["face_ms_median"],
                "strip_gap_before_mine": round(gap, 1) if gap else None,
                "strip_gap_before_r23": summ["before_click"]["anim_longest_gap_ms"],
                "gum_before": log["shop"]["click"]["gumBefore"],
                "enum_before": log["shop"]["click"]["enumerateBefore"],
                "gum_total": len(log["rec"]["gum"]),
                "errors": len(log["rec"]["errors"]),
                "glLost": len(log["rec"]["glLost"]),
                "loopErrors": log["proto"]["loopErrors"],
                "validity": run["validity"],
            }
            rows.append(row)

for row in rows:
    flags = []
    if abs(row["c2g_mine"] - row["c2g_r23"]) > 0.15:
        flags.append("C2G")
    if row["lt_before_mine"] != row["lt_before_r23"]:
        flags.append("LTB")
    if row["pics_mine"] != row["pics_r23"]:
        flags.append("PICS")
    if row["med_mine"] is not None and abs(row["med_mine"] - row["med_r23"]) > 0.15:
        flags.append("MED")
    if row["strip_gap_before_mine"] is not None and abs(row["strip_gap_before_mine"] - row["strip_gap_before_r23"]) > 0.15:
        flags.append("GAP")
    row["DIFF"] = flags
    print(json.dumps(row))

# per-case ranges
print("---- per case ----")
for case in cases:
    for ct in ("30", "2"):
        rs = [r for r in rows if r["run"].startswith(f"T1-{case}-{ct}-")]
        c2g = [r["c2g_mine"] for r in rs]
        print(case, ct, "c2g", c2g, "median", round(statistics.median(c2g), 1),
              "lt_before", [r["lt_before_mine"] for r in rs],
              "after-click", [r["lt_click_to_glasses_mine"] for r in rs],
              "pics", [r["pics_mine"] for r in rs],
              "med", [r["med_mine"] for r in rs], "p90", [r["p90_mine"] for r in rs],
              "face", [r["face_med_mine"] for r in rs],
              "gap", [r["strip_gap_before_mine"] for r in rs])
