"""Checker v10: per run, the page path and URL options; shows what differs between cases."""
import json, os, sys, glob
from urllib.parse import urlparse, parse_qsl
R = os.path.join(sys.argv[1], "results", "proto", "r23")
groups = {}
for d in sorted(glob.glob(os.path.join(R, "T*"))):
    run = json.load(open(os.path.join(d, "run.json"), encoding="utf-8"))
    u = urlparse(run["url"])
    q = dict(parse_qsl(u.query))
    q.pop("run", None)
    key = (u.path, tuple(sorted(q.items())), run.get("clickFrom"), run.get("clickAtMs"), run.get("net"), run.get("video"), run.get("probe"), run.get("afterS"))
    name = os.path.basename(d)
    case = name.rsplit("-", 1)[0]
    groups.setdefault(case, set()).add(key)
for c, ks in groups.items():
    print(c, "configs:", len(ks))
    for k in ks:
        print("   ", k)
