"""r22: wall-clock time of the frame segmentation (segment.py, frozen settings) on given photos.
Usage: python time_segment.py OUT.json PHOTO [PHOTO ...]   (masks are computed, timed, not saved)"""
import json
import sys
import time

import cv2

sys.path.insert(0, __import__("os").path.dirname(__import__("os").path.abspath(__file__)))
from segment import segment  # noqa: E402

out = sys.argv[1]
res = []
for f in sys.argv[2:]:
    t0 = time.perf_counter()
    img = cv2.imread(f)
    segment(img)
    res.append({"photo": f, "seconds": time.perf_counter() - t0})
json.dump(res, open(out, "w", encoding="utf-8"), indent=1)
print(res)
