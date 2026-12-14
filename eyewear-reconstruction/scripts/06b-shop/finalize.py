"""Write sizes.json for one frame folder and add its photo lines to data/SOURCES.md.

Usage:
    C:\\Python313\\python.exe -I finalize.py META.json FRAME_DIR VIEWS.json CLOCK_TIME

META.json   draft record (from ebd_collect.py or zenni_collect.py): shop, name, colour, URL,
            listed sizes, images [{url, file}].
VIEWS.json  {file name: {"view": label, "seen": note}} written after LOOKING at every photo.
            Only files listed here (and present in FRAME_DIR) are kept in sizes.json.
CLOCK_TIME  the clock time read right before this run (HH:MM:SS), written into sizes.json.

For each kept photo: pixel size (Pillow), bytes, SHA-256 are read from the disk.
A SOURCES.md line is appended only if that file's path is not already in SOURCES.md.
"""
import hashlib
import json
import os
import sys

from PIL import Image

ROOT = r"E:\hare krishna\stratup\try-ON\eyewear-reconstruction"
SOURCES = os.path.join(ROOT, "data", "SOURCES.md")
NOTE = ("shop product photo, internal R&D only (owner's decision 2026-12-13); "
        "shop terms forbid commercial use and redistribution")


def download_times():
    """URL -> time of its last 'dl_images.py,HTTP 200' line in try-ON/logs/fetch-log.csv."""
    import csv
    out = {}
    log = r"E:\hare krishna\stratup\try-ON\logs\fetch-log.csv"
    with open(log, encoding="utf-8", errors="replace", newline="") as f:
        for row in csv.reader(f):
            if len(row) >= 4 and row[2] == "dl_images.py" and row[3] == "HTTP 200":
                out[row[1]] = row[0]
    return out


def main():
    meta_path, frame_dir, views_path, clock = sys.argv[1:5]
    times = download_times()
    meta = json.load(open(meta_path, encoding="utf-8-sig"))
    views = json.load(open(views_path, encoding="utf-8-sig"))
    by_file = {im["file"]: im["url"] for im in meta.get("images", [])}
    photos = []
    for fname, v in views.items():
        p = os.path.join(frame_dir, fname)
        if not os.path.exists(p):
            print(f"MISSING {p}")
            continue
        data = open(p, "rb").read()
        with Image.open(p) as im:
            w, h = im.size
            fmt = im.format
        photos.append({"file": fname, "view": v["view"], "seen": v.get("seen", ""),
                       "url": by_file.get(fname, v.get("url", "")), "format": fmt,
                       "downloaded": times.get(by_file.get(fname, v.get("url", "")), "?"),
                       "pixels": f"{w}x{h}", "bytes": len(data),
                       "sha256": hashlib.sha256(data).hexdigest()})
    rec = {k: meta[k] for k in meta if k not in ("images", "page_copy")}
    rec["page_copy"] = meta.get("page_copy")
    rec["date"] = "2026-12-13"
    rec["clock_time_read"] = clock
    rec["use"] = ("INTERNAL R&D TESTING ONLY (owner's decision 2026-12-13, docs/03-DECISIONS.md "
                  "'Item 6, amended'). Never ship, share, or put these photos into any report. "
                  "Listed sizes are whole mm; ISO 12870 allows +-0.5 mm per frame, so they judge "
                  "errors down to about 1 mm, not +-0.5 mm.")
    rec["photos"] = photos
    with open(os.path.join(frame_dir, "sizes.json"), "w", encoding="utf-8") as f:
        json.dump(rec, f, indent=1, ensure_ascii=False)
    existing = open(SOURCES, encoding="utf-8").read() if os.path.exists(SOURCES) else ""
    lines = []
    for ph in photos:
        rel = os.path.relpath(os.path.join(frame_dir, ph["file"]), ROOT).replace("\\", "/")
        if f"`{rel}`" in existing:
            continue
        lines.append(f"- `{rel}`: {ph['url']} | downloaded {ph['downloaded']} | "
                     f"{NOTE} | {ph['bytes']} bytes | SHA-256 {ph['sha256']}\n")
    if lines:
        with open(SOURCES, "a", encoding="utf-8") as f:
            f.writelines(lines)
    print(f"{os.path.basename(frame_dir)}: {len(photos)} photos, {len(lines)} SOURCES lines added")


if __name__ == "__main__":
    main()
