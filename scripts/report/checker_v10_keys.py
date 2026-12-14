import json, sys

def walk(o, path, depth, out):
    if depth > 4:
        return
    if isinstance(o, dict):
        for k, v in o.items():
            p = path + "." + k
            if isinstance(v, (dict, list)):
                out.append(f"{p}: {type(v).__name__}({len(v)})")
                walk(v, p, depth + 1, out)
            else:
                s = repr(v)
                out.append(f"{p} = {s[:80]}")
    elif isinstance(o, list):
        if o and isinstance(o[0], (dict, list)):
            walk(o[0], path + "[0]", depth + 1, out)
        elif o:
            out.append(f"{path}[0..] = {repr(o[:4])[:80]}")

for f in sys.argv[1:]:
    with open(f, encoding="utf-8") as fh:
        d = json.load(fh)
    out = []
    walk(d, "", 0, out)
    print("=====", f)
    print("\n".join(out))
