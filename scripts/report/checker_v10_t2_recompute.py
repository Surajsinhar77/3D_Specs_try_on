"""Checker v10: recompute r23 test 2 from the raw per-run files (run.json, shop-log.json).
Does NOT import any r23 code. Own definitions:
- shop files = /r23/shop.html, /r23/shop.js, /r23/shop-img/*, /favicon.ico ; every other file = try-on
- bytes from two sources: (1) the server's own list run.json serverSent.sent (sent = on the wire
  body, raw = unpacked); (2) the page's Resource Timing shop-log resources (encodedBodySize,
  decodedBodySize, transferSize), only entries that ended by the first glasses
- click = run.json tryClick.pageMs (page time since navigation start); first glasses =
  shop-log proto.firstGlassesAt; ready = shop-log shop.preload.doneAt
- throttling check = duration (responseEnd - startTime) of the largest try-on file on the wire
  divided by (latency + encodedBodySize / downloadThroughput)
"""
import json, os, statistics, sys

ROOT = sys.argv[1]
R = os.path.join(ROOT, "results", "proto", "r23")

def load(p):
    with open(p, encoding="utf-8") as f:
        return json.load(f)

def is_shop(path):
    return path in ("/r23/shop.html", "/r23/shop.js", "/favicon.ico") or path.startswith("/r23/shop-img/")

def short(url):
    # Resource Timing names may be full URLs
    i = url.find("127.0.0.1:8793")
    return url[i + len("127.0.0.1:8793"):] if i >= 0 else url

rows = []
for case in ("c1", "A1"):
    for net in ("slow4g", "fast4g"):
        for ct in ("5", "15", "30"):
            for r in (1, 2, 3):
                name = f"T2-{case}-{net}-{ct}-{r}"
                d = os.path.join(R, name)
                run = load(os.path.join(d, "run.json"))
                log = load(os.path.join(d, "shop-log.json"))
                summ = load(os.path.join(d, "summary.json"))
                nc = run["netConditions"]
                click = run["tryClick"]["pageMs"]
                fg = log["proto"]["firstGlassesAt"]
                sent = run["serverSent"]["sent"]
                srv_try_sent = sum(s["sent"] for s in sent if not is_shop(s["path"]))
                srv_try_raw = sum(s["raw"] for s in sent if not is_shop(s["path"]))
                srv_try_n = sum(1 for s in sent if not is_shop(s["path"]))
                srv_shop_sent = sum(s["sent"] for s in sent if is_shop(s["path"]))
                srv_enc = sorted(set(str(s["enc"]) for s in sent if not is_shop(s["path"])))
                srv_hand = [s["path"] for s in sent if "hand" in s["path"]]
                res = log["resources"]
                rt_try = [x for x in res if not is_shop(short(x["name"])) and x["responseEnd"] <= fg]
                rt_enc = sum(x["encodedBodySize"] for x in rt_try)
                rt_dec = sum(x["decodedBodySize"] for x in rt_try)
                rt_tr = sum(x["transferSize"] for x in rt_try)
                rt_before = sum(x["transferSize"] for x in res
                                if not is_shop(short(x["name"])) and x["responseEnd"] <= click)
                wr = log.get("workerResources") or []
                wr_net = [short(x["name"]) for x in wr if x.get("transferSize", 0) > 0]
                big = max(rt_try, key=lambda x: x["encodedBodySize"])
                dur = big["responseEnd"] - big["startTime"]
                expect = nc["latency"] + big["encodedBodySize"] / nc["downloadThroughput"] * 1000
                lts = log["rec"]["longtasks"]
                lt_before = [round(x[1]) for x in lts if x[0] < click]
                lt_c2g = [(round(x[0]), round(x[1]), round(x[0] + x[1], 1)) for x in lts if click <= x[0] < fg]
                lt_after = [round(x[1]) for x in lts if fg <= x[0] <= fg + 8000]
                frames = log["frames"]
                win = [f for f in frames if f.get("done_at") is not None and fg < f["done_at"] <= fg + 8000]
                tot = sorted(f["total_ms"] for f in win)
                face = [f["face_ms"] for f in win]
                p90 = tot[int(round(0.9 * (len(tot) - 1)))] if tot else None
                raf = [t for t in log["raf"] if t <= click]
                gap = max((b - a for a, b in zip(raf, raf[1:])), default=None)
                pre = log["shop"].get("preload") or {}
                rows.append({
                    "run": name, "net": nc["name"], "lat": nc["latency"], "thr": nc["downloadThroughput"],
                    "load": log["nav"]["loadEventEnd"], "click": click,
                    "ready": pre.get("doneAt"), "filesAt": pre.get("filesAt"),
                    "clickedBeforeDone": pre.get("clickedBeforeDone"),
                    "fg": round(fg, 1), "c2g": round(fg - click, 1),
                    "c2g_r23": summ["click_to_first_glasses_ms"],
                    "srv_try_sent": srv_try_sent, "srv_try_raw": srv_try_raw, "srv_try_n": srv_try_n,
                    "srv_shop_sent": srv_shop_sent, "srv_enc": srv_enc, "hand_files": srv_hand,
                    "rt_try_n": len(rt_try), "rt_enc": rt_enc, "rt_dec": rt_dec, "rt_transfer": rt_tr,
                    "rt_before_click_transfer": rt_before,
                    "worker_net_downloads": wr_net,
                    "big": short(big["name"]), "big_bytes": big["encodedBodySize"],
                    "throttle_ratio": round(dur / expect, 3),
                    "lt_before": lt_before, "lt_click_to_glasses": lt_c2g, "lt_after8": lt_after,
                    "pics": len(win), "med": round(statistics.median(tot), 2) if tot else None,
                    "p90": p90, "face_med": round(statistics.median(face), 2) if face else None,
                    "strip_gap_before": round(gap, 1) if gap else None,
                    "handler_delay": round(log["shop"]["click"]["handlerAt"] - click, 1),
                    "gum_before": log["shop"]["click"]["gumBefore"],
                    "gum_total": len(log["rec"]["gum"]),
                    "errors": len(log["rec"]["errors"]), "glLost": len(log["rec"]["glLost"]),
                    "loopErrors": log["proto"]["loopErrors"], "validity": run["validity"],
                    "frame_bytes": [(s["sent"], s["raw"]) for s in sent if s["path"].endswith(".glb")],
                })

for row in rows:
    print(json.dumps(row))

def rng(xs):
    xs = [x for x in xs if x is not None]
    return (min(xs), max(xs)) if xs else None

print("---- per configuration ----")
for case in ("c1", "A1"):
    for net in ("slow4g", "fast4g"):
        for ct in ("5", "15", "30"):
            rs = [r for r in rows if r["run"].startswith(f"T2-{case}-{net}-{ct}-")]
            print(case, net, ct,
                  "load", rng([r["load"] for r in rs]),
                  "ready", rng([r["ready"] for r in rs]),
                  "filesAt", rng([r["filesAt"] for r in rs]),
                  "c2g", rng([r["c2g"] for r in rs]),
                  "open2fg", rng([r["fg"] for r in rs]),
                  "before_click_bytes", sorted(set(r["rt_before_click_transfer"] for r in rs)),
                  "lt_before", [r["lt_before"] for r in rs],
                  "lt_c2g", [[x[1] for x in r["lt_click_to_glasses"]] for r in rs],
                  "after", [len(r["lt_after8"]) for r in rs],
                  "pics", [r["pics"] for r in rs], "med", [r["med"] for r in rs],
                  "p90", [r["p90"] for r in rs], "face", [r["face_med"] for r in rs],
                  "thr", [r["throttle_ratio"] for r in rs])

print("---- totals over 36 ----")
print("srv_try_sent", sorted(set(r["srv_try_sent"] for r in rows)))
print("srv_try_raw", sorted(set(r["srv_try_raw"] for r in rows)))
print("srv_try_n", sorted(set(r["srv_try_n"] for r in rows)))
print("srv_shop_sent", sorted(set(r["srv_shop_sent"] for r in rows)))
print("rt_enc", sorted(set(r["rt_enc"] for r in rows)))
print("rt_dec", sorted(set(r["rt_dec"] for r in rows)))
print("rt_transfer", sorted(set(r["rt_transfer"] for r in rows)))
print("rt_try_n", sorted(set(r["rt_try_n"] for r in rows)))
print("encodings", sorted(set(tuple(r["srv_enc"]) for r in rows)))
print("hand files", sorted(set(tuple(r["hand_files"]) for r in rows)))
print("worker own downloads", sorted(set(tuple(r["worker_net_downloads"]) for r in rows)))
print("frame bytes", sorted(set(tuple(map(tuple, r["frame_bytes"])) for r in rows)))
print("throttle ratio", rng([r["throttle_ratio"] for r in rows]))
print("largest", sorted(set((r["big"], r["big_bytes"]) for r in rows)))
print("lt before click total", sum(len(r["lt_before"]) for r in rows))
print("strip gap before", rng([r["strip_gap_before"] for r in rows]))
print("handler delay", rng([r["handler_delay"] for r in rows]))
print("gum before", sorted(set(r["gum_before"] for r in rows)), "gum total", sorted(set(r["gum_total"] for r in rows)))
print("errors", sum(r["errors"] + r["glLost"] + r["loopErrors"] for r in rows))
print("validity", sorted(set(r["validity"] for r in rows)))
print("n lt c2g per run", sorted(set(len(r["lt_click_to_glasses"]) for r in rows)))
print("cam task", rng([r["lt_click_to_glasses"][0][1] for r in rows]))
print("draw task", rng([max(x[1] for x in r["lt_click_to_glasses"]) for r in rows]))
print("draw task end minus fg", rng([round(max(r["lt_click_to_glasses"], key=lambda x: x[1])[2] - r["fg"], 1) for r in rows]))
print("after8 lt total", sum(len(r["lt_after8"]) for r in rows))
print("pics", rng([r["pics"] for r in rows]))
slow = [r for r in rows if r["med"] > 25]
fast = [r for r in rows if r["med"] <= 25]
print("slow-path runs", len(slow), rng([r["med"] for r in slow]), "p90", rng([r["p90"] for r in slow]),
      "face", rng([r["face_med"] for r in slow]), "p90>33.3:", sum(1 for r in slow if r["p90"] > 33.3))
print("fast-path runs", len(fast), rng([r["med"] for r in fast]), "p90", rng([r["p90"] for r in fast]),
      "face", rng([r["face_med"] for r in fast]))
print("slow by case", {c: sum(1 for r in slow if f"-{c}-" in r["run"]) for c in ("c1", "A1")})
