"""Extract EyeBuyDirect product records from saved (rendered) pages.

Usage:
    C:\\Python313\\python.exe -I ebd_products.py list SAVED.html [...]      one line per product
    C:\\Python313\\python.exe -I ebd_products.py one SAVED.html PRODUCT_ID   full record as JSON

A product record is the JSON object that holds "product_attrs" (found by brace matching on the
page text with the script-string escapes removed). Reads only; writes nothing.
"""
import json
import re
import sys

FIELDS = ["product_id", "product_name", "product_color", "product_size_abbr", "product_lens_width",
          "product_bridge", "product_temple_length", "product_lens_height", "product_total_width",
          "product_weight", "product_url", "url"]


def clean(t):
    t = t.replace('\\\\\\"', "'")  # deeper-escaped strings inside strings: neutralise
    t = t.replace('\\"', '"').replace("\\/", "/")
    return t


def enclosing(t, k):
    """Start and end of the innermost {...} around index k (string-aware forward match)."""
    depth = 0
    i = k
    while i >= 0:
        c = t[i]
        if c == "}":
            depth += 1
        elif c == "{":
            if depth == 0:
                break
            depth -= 1
        i -= 1
    start = i
    depth, j, ins = 0, start, False
    while j < len(t):
        c = t[j]
        if ins:
            if c == "\\":
                j += 2
                continue
            if c == '"':
                ins = False
        else:
            if c == '"':
                ins = True
            elif c == "{":
                depth += 1
            elif c == "}":
                depth -= 1
                if depth == 0:
                    return start, j + 1
        j += 1
    return start, None


def records(path):
    t = clean(open(path, encoding="utf-8", errors="replace").read())
    out, seen = [], set()
    for m in re.finditer(r'"product_attrs":\[', t):
        s, e = enclosing(t, m.start())
        if e is None or (s, e) in seen:
            continue
        seen.add((s, e))
        span = t[s:e]
        try:
            rec = json.loads(span)
        except Exception:
            rec = {"_raw": span}
            for f in FIELDS + ["product_attrs"]:
                mm = re.search(r'"' + f + r'":("[^"]*"|\d+|\[[^\]]*\])', span)
                if mm:
                    try:
                        rec[f] = json.loads(mm.group(1))
                    except Exception:
                        rec[f] = mm.group(1)
        out.append(rec)
    return out


def main():
    mode = sys.argv[1]
    if mode == "list":
        for path in sys.argv[2:]:
            recs = records(path)
            print(f"# {path}: {len(recs)} records")
            for r in recs:
                attrs = r.get("product_attrs") or []
                keep = [a for a in attrs if a in ("full-rim", "semi-rimless", "rimless", "plastic",
                        "acetate", "metal", "mixed", "tr90", "titanium", "rectangle", "square",
                        "round", "cat-eye", "oval", "geometric", "aviator", "browline", "horn")]
                imgs = (r.get("product_images") or {}).get("frame") if isinstance(r.get("product_images"), dict) else None
                print("|".join(str(x) for x in [
                    r.get("product_id"), r.get("product_name"), r.get("product_color"),
                    f'{r.get("product_lens_width")}-{r.get("product_bridge")}-{r.get("product_temple_length")}',
                    f'B{r.get("product_lens_height")} W{r.get("product_total_width")}',
                    " ".join(keep), f'frameimgs={len(imgs) if imgs else "?"}',
                    r.get("product_url") or r.get("url") or ""]))
    else:
        path, pid = sys.argv[2], sys.argv[3]
        for r in records(path):
            if str(r.get("product_id")) == pid:
                r.pop("_raw", None)
                print(json.dumps(r, indent=1)[:20000])
                return
        print("NOT FOUND")


if __name__ == "__main__":
    main()
