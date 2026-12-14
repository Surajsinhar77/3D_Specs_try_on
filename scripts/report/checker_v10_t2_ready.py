import json, os, sys
R = os.path.join(sys.argv[1], "results", "proto", "r23")
for net in ("slow4g", "fast4g"):
    for ct in ("5", "15", "30"):
        for r in (1, 2, 3):
            n = f"T2-c1-{net}-{ct}-{r}"
            log = json.load(open(os.path.join(R, n, "shop-log.json"), encoding="utf-8"))
            res = [x for x in log["resources"] if x["transferSize"] > 0 and "shop" not in x["name"]]
            last = max(x["responseEnd"] for x in res)
            pre = log["shop"]["preload"]
            prep = log["proto"].get("prep") or {}
            print(n, "load", log["nav"]["loadEventEnd"], "lastTryonDownloadEnd", round(last, 1),
                  "preload.doneAt", pre.get("doneAt"), "prep.endAt", round(prep.get("endAt") or 0, 1),
                  "clickedBeforeDone", pre.get("clickedBeforeDone"), "click", log["shop"]["click"]["at"])
