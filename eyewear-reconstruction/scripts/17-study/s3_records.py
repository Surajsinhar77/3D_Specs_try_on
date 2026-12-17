"""Study 17, S3: write sizes.json for every downloaded study frame (same format as scripts/06b-shop/finalize.py)
and the study's own source ledger data/study-200/SOURCES.md. The existing data/SOURCES.md is NOT touched.

Usage: python s3_records.py CLOCK_TIME [SHOP]    (HH:MM:SS read in the step before; SHOP = zenni | eyebuydirect, default both)
For each data/study-200/<shop>/<frame>/ that has a draft record work/17-study/<shop>-meta/<id>.json:
  - view label from the file name (rule VIEW_RULE; agrees with the by-eye labels on all 108 suffix-named
    photos of the 29: EyeBuyDirect 84 of 84, Zenni 24 of 24, checked 2026-12-16 with work/17-study/probe_views.py);
    any other file -> "other (not labelled by rule)". The labels are CHECKED BY LOOKING later (S3 look step);
    the result of looking is written in results/17-study/s3-look.json, never silently.
  - pixel size, bytes, SHA-256 from the disk; download time from try-ON/logs/fetch-log.csv.
  - Zenni: "colour" = the chosen variant's colour from the page JSON-LD (s2-zenni-select.json); the page's
    default "Frame Color" (what zenni_collect.py wrote) kept as "colour_page_default".
A frame whose folder has no photo is skipped and counted.
"""
import csv
import datetime
import hashlib
import json
import os
import re
import sys

from PIL import Image

ER = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
TRY = os.path.dirname(ER)
DATA = os.path.join(ER, "data", "study-200")
LEDGER = os.path.join(DATA, "SOURCES.md")
NOTE = "shop product photo, internal R&D only (owner's decision 2026-12-13); shop terms forbid commercial use and redistribution"
VIEW_RULE = [(r"_0\.jpe?g$", "front"), (r"_1\.jpe?g$", "three-quarter"), (r"_2\.jpe?g$", "side"),
             (r"_3\.jpe?g$", "inside (from behind, slightly above)"),
             (r"-front-view\.jpe?g$", "front"), (r"-angle-view\.jpe?g$", "three-quarter"),
             (r"-side-view\.jpe?g$", "side")]


def view_of(fname):
    for pat, lab in VIEW_RULE:
        if re.search(pat, fname.lower()):
            return lab
    return "other (not labelled by rule)"


def download_times():
    out = {}
    with open(os.path.join(TRY, "logs", "fetch-log.csv"), encoding="utf-8", errors="replace", newline="") as f:
        for row in csv.reader(f):
            if len(row) >= 4 and row[2] == "dl_images.py" and row[3] == "HTTP 200":
                out[row[1]] = row[0]
    return out


def main():
    clock = sys.argv[1]
    only = sys.argv[2] if len(sys.argv) > 2 else None
    times = download_times()
    zsel = {}
    zp = os.path.join(ER, "results", "17-study", "s2-zenni-select.json")
    if os.path.exists(zp):
        zsel = {r["sku"]: r for r in json.load(open(zp, encoding="utf-8"))["rows"] if r.get("sku")}
    ledger = open(LEDGER, encoding="utf-8").read() if os.path.exists(LEDGER) else \
        "# Study 17 photo sources (INTERNAL R&D ONLY)\n\n"
    new_lines, n_done, n_empty = [], 0, 0
    for shop, prefix in (("zenni", "zenni"), ("eyebuydirect", "ebd")):
        if only and shop != only:
            continue
        sd = os.path.join(DATA, shop)
        if not os.path.isdir(sd):
            continue
        for fr in sorted(os.listdir(sd)):
            fdir = os.path.join(sd, fr); fid = fr.split("-")[-1]
            meta_p = os.path.join(ER, "work", "17-study", f"{prefix}-meta", f"{fid}.json")
            if not os.path.exists(meta_p):
                continue
            meta = json.load(open(meta_p, encoding="utf-8-sig"))
            by_file = {im["file"]: im["url"] for im in meta.get("images", [])}
            photos = []
            for fname in sorted(os.listdir(fdir)):
                if fname == "sizes.json":
                    continue
                p = os.path.join(fdir, fname); data = open(p, "rb").read()
                with Image.open(p) as im:
                    w, h = im.size; fmt = im.format
                url = by_file.get(fname, "")
                photos.append({"file": fname, "view": view_of(fname), "seen": "label by file-name rule; look step pending",
                               "url": url, "format": fmt, "downloaded": times.get(url, "?"), "pixels": f"{w}x{h}",
                               "bytes": len(data), "sha256": hashlib.sha256(data).hexdigest()})
            if not photos:
                n_empty += 1; continue
            rec = {k: meta[k] for k in meta if k not in ("images", "page_copy")}
            if shop == "zenni" and fid in zsel:
                rec["colour_page_default"] = rec.get("colour")
                rec["colour"] = zsel[fid].get("colour")
            rec["page_copy"] = meta.get("page_copy")
            rec["date"] = datetime.date.today().isoformat()
            rec["clock_time_read"] = clock
            rec["study"] = "17 (research/17-study.md); NOT part of the 29; scripts reading data/shop-frames* do not see it"
            rec["use"] = ("INTERNAL R&D TESTING ONLY (owner's decision 2026-12-13, docs/03-DECISIONS.md 'Item 6, amended'). "
                          "Never ship, share, or put these photos into any report. Listed sizes are whole mm.")
            rec["photos"] = photos
            json.dump(rec, open(os.path.join(fdir, "sizes.json"), "w", encoding="utf-8"), indent=1, ensure_ascii=False)
            n_done += 1
            for ph in photos:
                rel = os.path.relpath(os.path.join(fdir, ph["file"]), ER).replace("\\", "/")
                if f"`{rel}`" not in ledger:
                    new_lines.append(f"- `{rel}`: {ph['url']} | downloaded {ph['downloaded']} | {NOTE} | "
                                     f"{ph['bytes']} bytes | SHA-256 {ph['sha256']}\n")
    with open(LEDGER, "w", encoding="utf-8") as f:
        f.write(ledger + "".join(new_lines))
    print("records written", n_done, "folders without photos", n_empty, "ledger lines added", len(new_lines))


if __name__ == "__main__":
    main()
