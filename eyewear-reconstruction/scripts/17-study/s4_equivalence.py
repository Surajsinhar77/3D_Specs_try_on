"""Study 17, S4 equivalence test: the mirror run on the 29 must reproduce the real results exactly.

Usage: python s4_equivalence.py [SET]   (default eq29)
Compares mirror/<SET>/results/... with the real results/...:
  - bend_iso.json, e2/e2.json, taper.json: parsed JSON equal after one normalisation: the "photo" field
    holds an absolute path, compared as the frame folder + file name (the root differs by design).
  - overlay JPEGs: SHA-256 equal.
  - print-only scripts (shadow_check.py, endcap_check.py): the mirror's stdout equal to the stdout of the
    real script (the real ones only read and print: checked, no write call in either file).
Writes results/17-study/s4-equivalence.json.
"""
import glob
import hashlib
import json
import os
import subprocess
import sys

ER = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
SET = sys.argv[1] if len(sys.argv) > 1 else "eq29"
M = os.path.join(ER, "work", "17-study", "mirror", SET)


def norm(o):
    if isinstance(o, dict):
        return {k: (os.path.join(*os.path.normpath(v).split(os.sep)[-2:]) if k == "photo" else norm(v))
                for k, v in o.items()}
    if isinstance(o, list):
        return [norm(x) for x in o]
    return o


def sha(p):
    return hashlib.sha256(open(p, "rb").read()).hexdigest()


def main():
    rep = {"json": {}, "images": {}, "stdout": {}}
    for rel in ["results/15-temple/checks/bend_iso/bend_iso.json", "results/16-temple-tip/e2/e2.json",
                "results/16-temple-tip/taper.json"]:
        a = norm(json.load(open(os.path.join(ER, rel), encoding="utf-8")))
        b = norm(json.load(open(os.path.join(M, rel), encoding="utf-8")))
        rep["json"][rel] = "EQUAL" if a == b else "DIFFERENT"
    for d in ["results/15-temple/checks/bend_iso", "results/16-temple-tip/e2"]:
        mine = sorted(glob.glob(os.path.join(M, d, "*.jpg")))
        same = sum(sha(p) == sha(os.path.join(ER, d, os.path.basename(p))) for p in mine
                   if os.path.exists(os.path.join(ER, d, os.path.basename(p))))
        rep["images"][d] = f"{same} of {len(mine)} equal"
    tmp = os.path.join(ER, "work", "17-study", "tmp")
    env = dict(os.environ, TEMP=tmp, TMP=tmp)
    for s in ["scripts/16-temple-tip/shadow_check.py", "scripts/16-temple-tip/endcap_check.py"]:
        real = subprocess.run([r"C:\Python313\python.exe", os.path.join(ER, s)], cwd=ER, env=env,
                              capture_output=True, text=True, encoding="utf-8", errors="replace").stdout
        mirror = open(os.path.join(M, "logs", os.path.basename(s) + ".txt"), encoding="utf-8").read()
        mirror = mirror.split("\n--- stderr ---\n")[0]
        rep["stdout"][s] = "EQUAL" if real == mirror else "DIFFERENT"
    json.dump(rep, open(os.path.join(ER, "results", "17-study", f"s4-equivalence-{SET}.json"), "w",
                        encoding="utf-8"), indent=1)
    print(json.dumps(rep, indent=1))


if __name__ == "__main__":
    main()
