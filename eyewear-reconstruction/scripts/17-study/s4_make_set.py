"""Study 17, S4: build a frame-set folder of the frames KEPT by the look step, for the mirror sandbox.

Usage: python s4_make_set.py SET SHOP LOOK.json [SHOP LOOK.json ...]
  -> work/17-study/sets/<SET>/<shop>/<frame>/ (copies of data/study-200/<shop>/<frame>/ for every id in LOOK["kept"])
Copies only (never links: a link could let a clean-up delete the real data). Writes only under work/17-study/sets/<SET>/.
"""
import json
import os
import shutil
import sys

ER = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))


def main():
    name, pairs = sys.argv[1], sys.argv[2:]
    dst_root = os.path.join(ER, "work", "17-study", "sets", name)
    if os.path.exists(dst_root):
        shutil.rmtree(dst_root)                      # only ever the set folder built above
    n = 0
    for shop, look in zip(pairs[::2], pairs[1::2]):
        kept = set(json.load(open(look, encoding="utf-8"))["kept"])
        src = os.path.join(ER, "data", "study-200", shop)
        for fr in sorted(os.listdir(src)):
            if fr.split("-")[-1] in kept and os.path.exists(os.path.join(src, fr, "sizes.json")):
                shutil.copytree(os.path.join(src, fr), os.path.join(dst_root, shop, fr)); n += 1
    print("set", name, "frames copied", n)


if __name__ == "__main__":
    main()
