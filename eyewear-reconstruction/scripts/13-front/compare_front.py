"""Compare two front-29 files: every value must be equal except the seller_definition text. Args: old new."""
import json, sys

a = json.load(open(sys.argv[1], encoding="utf-8")); b = json.load(open(sys.argv[2], encoding="utf-8"))
diff = []


def walk(x, y, p):
    if isinstance(x, dict) and isinstance(y, dict):
        for k in set(x) | set(y):
            if k == "seller_definition":
                continue
            if k not in x or k not in y:
                diff.append(p + "/" + k); continue
            walk(x[k], y[k], p + "/" + k)
    elif isinstance(x, list) and isinstance(y, list):
        if len(x) != len(y):
            diff.append(p); return
        for i, (u, v) in enumerate(zip(x, y)):
            walk(u, v, f"{p}[{i}]")
    elif x != y:
        diff.append(p)


walk(a, b, "")
d1 = {r["spec"]: r["checks"]["14_width_vs_seller"] for r in b["records"] if r["checks"]["14_width_vs_seller"]}
print("differences outside seller_definition:", len(diff), diff[:5])
print("example definition now:", next(iter(d1.values()))["seller_definition"][:90], "...")
