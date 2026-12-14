"""Item 10: the fixed split by frame (protocol P.1). Sorted folder names of all 19 frames,
random.Random(20261214).shuffle, first 6 = TUNING, other 13 = TEST.
Usage: python split.py OUT.json
"""
import json
import os
import random
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(os.path.dirname(HERE))
DATA = os.path.join(ROOT, "data", "shop-frames")


def frames():
    out = []
    for shop in ("eyebuydirect", "zenni"):
        for fid in os.listdir(os.path.join(DATA, shop)):
            if os.path.isdir(os.path.join(DATA, shop, fid)):
                out.append(fid)
    return sorted(out)


def main(out):
    names = frames()
    order = list(names)
    random.Random(20261214).shuffle(order)
    res = {"seed": 20261214, "sorted": names, "shuffled": order, "tuning": order[:6], "test": order[6:]}
    with open(out, "w", encoding="utf-8") as f:
        json.dump(res, f, indent=1)
    print(json.dumps(res, indent=1))


if __name__ == "__main__":
    main(sys.argv[1])
