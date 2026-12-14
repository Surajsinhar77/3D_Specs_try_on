"""Print format, pixel size, bytes and SHA-256 of image files.

Usage: C:\\Python313\\python.exe -I imginfo.py FILE [FILE ...]
"""
import hashlib
import os
import sys

from PIL import Image

for path in sys.argv[1:]:
    data = open(path, "rb").read()
    try:
        with Image.open(path) as im:
            desc = f"{im.format} {im.size[0]}x{im.size[1]} {im.mode}"
    except Exception as e:
        desc = f"UNREADABLE {type(e).__name__}"
    print(f"{os.path.basename(path)} {desc} {len(data)} {hashlib.sha256(data).hexdigest()}")
