"""Compare every numeric/list VALUE (not the label text) of two temple files. Args: old new."""
import json, sys

a = json.load(open(sys.argv[1], encoding="utf-8"))["records"]; b = json.load(open(sys.argv[2], encoding="utf-8"))["records"]
diff = []


def walk(x, y, p):
    if isinstance(x, dict) and isinstance(y, dict):
        if "value" in x and "value" in y:
            if x["value"] != y["value"]:
                diff.append(p)
            return
        for k in set(x) & set(y):
            walk(x[k], y[k], p + "/" + k)


for r1, r2 in zip(a, b):
    walk(r1, r2, r1["spec"])
print("records", len(a), len(b), "value differences:", len(diff), diff[:5])
