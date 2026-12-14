"""Short summary of a page log (r17).
Usage: C:\\Python313\\python.exe -I scripts\\proto\\show_log.py RUN
Reads results/proto/gesture-tryon/RUN/page-log.json and prints: pictures, time, pictures a second,
face found / held / none, hand found, states, events, unread frame codes, median ms, errors."""
import collections
import json
import os
import statistics
import sys

here = os.path.dirname(os.path.abspath(__file__))
path = os.path.join(here, "..", "..", "results", "proto", "gesture-tryon", sys.argv[1], "page-log.json")
with open(path, encoding="utf-8") as f:
    d = json.load(f)
log = d["log"]
secs = (log[-1]["t"] - log[0]["t"]) / 1000
print(f"pictures {len(log)} in {secs:.2f} s = {(len(log) - 1) / secs:.1f}/s; snap {d.get('snapNote')}; loop errors {d.get('loopErrors')} {d.get('lastError') or ''}")
print("face:", dict(collections.Counter(r["face"] for r in log)), " hand found:", sum(r["hand"] for r in log))
print("states:", dict(collections.Counter(r["state"] for r in log)))
print("events:", [(r["code"], r["ev"]) for r in log if r["ev"]][:40])
print("code unread:", sum(1 for r in log if r["code"] < 0), " snap kind:", dict(collections.Counter(r["snapKind"] for r in log)))
for k in ("snap_ms", "code_ms", "face_ms", "hand_ms", "draw_ms", "total_ms"):
    v = [r[k] for r in log]
    print(f"{k}: median {statistics.median(v):.2f}  max {max(v):.2f}")
hw = [r["hw_ms"] for r in log if r.get("hw_ms") is not None]   # r18: hand tracker's own time in its thread
print("hand tracker ran on share of pictures:", round(sum(r.get("hrun", 1) for r in log) / len(log), 3),
      " worker ms median:", round(statistics.median(hw), 2) if hw else None, " options:", d.get("options"), " load:", {k: v for k, v in (d.get("load") or {}).items() if k != "resources"})
t0 = log[0]["t"]
per = collections.Counter(int((r["t"] - t0) // 1000) for r in log)
print("pictures in each second:", [per[s] for s in range(int(secs) + 1)])
gaps = [b["code"] - a["code"] for a, b in zip(log, log[1:]) if a["code"] >= 0 and b["code"] >= 0]
print("camera frames between worked pictures:", dict(sorted(collections.Counter(gaps).items())))
caps = [r["done_at"] - r["cap"] for r in log if r.get("cap") is not None]
print("capture to drawn ms median:", round(statistics.median(caps), 1) if caps else None, " eye distance S median:",
      statistics.median([r["S"] for r in log if r["S"]]) if any(r["S"] for r in log) else None)
