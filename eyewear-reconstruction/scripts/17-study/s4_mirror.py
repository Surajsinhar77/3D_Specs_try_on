"""Study 17, S4: MIRROR SANDBOX (research/17-study.md 5a C3).

Runs EXISTING measuring scripts unchanged on any frame set, without touching the real data/ or results/.
Usage: python s4_mirror.py SET SRC_DATA_DIR [SRC_DATA_DIR ...]
  SET           name of the sandbox: work/17-study/mirror/<SET>/
  SRC_DATA_DIR  frame folders root(s) (each holds <shop>/<frame>/sizes.json); copied into
                mirror/<SET>/data/shop-frames-<basename> so the scripts' glob "shop-frames*" finds them.
Steps: (1) byte-identical copies of SCRIPTS into mirror/<SET>/scripts/..., SHA-256 checked against the
originals (stop on any difference); (2) copy the data (never link: a link could let a clean-up delete
the real data); (3) run the scripts in dependency order with the mirror as their root (each finds its
root as parents[2] of its own file); stdout of each saved in mirror/<SET>/logs/<script>.txt.
Writes only under work/17-study/mirror/<SET>/.
"""
import hashlib
import os
import shutil
import subprocess
import sys

ER = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
SCRIPTS = ["scripts/15-temple/bend_iso.py",          # side view: band, bend, l1/l2, view status
           "scripts/16-temple-tip/q3_medial.py",     # three-quarter: near temple medial axis
           "scripts/16-temple-tip/taper.py",         # isolation checks + taper ratio
           "scripts/16-temple-tip/shadow_check.py",  # light share in the tip window (print only)
           "scripts/16-temple-tip/endcap_check.py"]  # end collapse check (print only)
PY = r"C:\Python313\python.exe"


def sha(p):
    return hashlib.sha256(open(p, "rb").read()).hexdigest()


def main():
    name, srcs = sys.argv[1], sys.argv[2:]
    M = os.path.join(ER, "work", "17-study", "mirror", name)
    os.makedirs(os.path.join(M, "logs"), exist_ok=True)
    for s in SCRIPTS:
        dst = os.path.join(M, s)
        os.makedirs(os.path.dirname(dst), exist_ok=True)
        shutil.copyfile(os.path.join(ER, s), dst)
        if sha(dst) != sha(os.path.join(ER, s)):
            sys.exit(f"STOP: copy of {s} differs")
    print("scripts copied, SHA-256 equal:", len(SCRIPTS))
    for src in srcs:
        dst = os.path.join(M, "data", "shop-frames-" + os.path.basename(os.path.normpath(src)))
        if os.path.exists(dst):
            shutil.rmtree(dst)                  # only ever inside mirror/<SET>/data (path built above)
        shutil.copytree(src, dst)
        print("data copied:", src, "->", os.path.relpath(dst, ER))
    env = dict(os.environ)
    tmp = os.path.join(ER, "work", "17-study", "tmp")
    os.makedirs(tmp, exist_ok=True)
    env["TEMP"] = env["TMP"] = tmp
    for s in SCRIPTS:
        r = subprocess.run([PY, os.path.join(M, s)], cwd=M, env=env, capture_output=True, text=True,
                           encoding="utf-8", errors="replace")
        open(os.path.join(M, "logs", os.path.basename(s) + ".txt"), "w", encoding="utf-8").write(
            r.stdout + ("\n--- stderr ---\n" + r.stderr if r.stderr else ""))
        print(f"{s}: exit {r.returncode}, {len(r.stdout.splitlines())} lines")
        if r.returncode != 0:
            print(r.stderr[-1500:])
            sys.exit("STOP: script failed")


if __name__ == "__main__":
    main()
