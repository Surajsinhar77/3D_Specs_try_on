"""Checker v10: L2 parts not covered by t1_recompute.py, from raw files: largest strip (raf) gap over
the whole run (page open to 8 s after the first glasses), largest gap between two worked camera
pictures after the first glasses (done_at), largest long task of the whole run, click handling delay."""
import json, os, sys
R = os.path.join(sys.argv[1], "results", "proto", "r23")
for case in ("REF", "b", "a", "c1", "c2"):
    out = []
    for ct in ("30", "2"):
        for r in (1, 2, 3):
            n = f"T1-{case}-{ct}-{r}"
            run = json.load(open(os.path.join(R, n, "run.json"), encoding="utf-8"))
            log = json.load(open(os.path.join(R, n, "shop-log.json"), encoding="utf-8"))
            fg = log["proto"]["firstGlassesAt"]
            click = run["tryClick"]["pageMs"]
            raf = [t for t in log["raf"] if t <= fg + 8000]
            strip = max(b - a for a, b in zip(raf, raf[1:]))
            done = sorted(f["done_at"] for f in log["frames"] if f.get("done_at") and f["done_at"] >= fg and f["done_at"] <= fg + 8000)
            pgap = max(b - a for a, b in zip(done, done[1:]))
            lt = max([x[1] for x in log["rec"]["longtasks"] if x[0] <= fg + 8000] or [0])
            hd = log["shop"]["click"]["handlerAt"] - click
            out.append((n, round(strip, 1), round(pgap, 1), round(lt), round(hd, 1), log["proto"]["status"]))
    print(case, out)
