"""Self-checks of mtools before any measuring (run without -I):
1. project() must give the ground-truth eye, bridge and ear pixels of every frame (limit 0.05 px).
2. register() must find a known mapping on a synthetic screen made from a rig frame
   (scaled 2.2x, mirrored, cropped), within 0.3 px at the eye points.
3. decode_frame() must read the right frame number through that mapping.
4. find_glasses() must find two ring centres drawn at known places within 0.5 px.
Usage: C:\\Python313\\python.exe scripts\\rig\\measure\\check_tools.py [VIDEO]
"""
import math
import sys

import cv2
import numpy as np

import mtools as mt


def main():
    name = sys.argv[1] if len(sys.argv) > 1 else "head-v1-front"
    v = mt.Video(name)
    ok = True
    # 1. projection
    frames = np.arange(mt.NFRAMES)
    worst = 0.0
    for key in ("eye_r", "eye_l", "bridge", "ear_r", "ear_l"):
        p = mt.project(v, frames, v.landmarks[key])
        tx = np.array([r[f"{key}_px"] for r in v.rows])
        ty = np.array([r[f"{key}_py"] for r in v.rows])
        err = np.hypot(p[:, 0] - tx, p[:, 1] - ty).max()
        worst = max(worst, err)
    print(f"1. projection vs truth, worst of 5 points x 1050 frames: {worst:.4f} px (limit 0.05)")
    ok &= worst < 0.05

    # 2. registration on a synthetic screen: frame 400, scale 2.2, mirrored, top and bottom
    # cropped (as Fittingbox shows it), then sharpened with ECC on the frame itself
    n = 400
    src = v.frame(n)
    s = 2.2
    true = mt.Affine([[-s, 0, 640 * s - 3.0], [0, s, -260.0]])
    screen = cv2.warpAffine(src, true.cv_matrix(), (1400, 700), flags=cv2.INTER_LINEAR)
    screen = cv2.imdecode(cv2.imencode(".jpg", screen, [cv2.IMWRITE_JPEG_QUALITY, 80])[1], cv2.IMREAD_COLOR)
    aff, info = mt.register(screen, v)
    if aff is None:
        print("2. registration FAILED", info)
        return 1
    aff, cc = mt.refine(screen, src, aff)
    info["ecc"] = cc
    r = v.rows[n]
    errs = []
    for key in ("eye_r", "eye_l", "bridge"):
        a = np.array(aff(r[f"{key}_px"], r[f"{key}_py"]))
        b = np.array(true(r[f"{key}_px"], r[f"{key}_py"]))
        errs.append(float(np.hypot(*(a - b))))
    print(f"2. registration: {info}; error at eye/bridge points {max(errs):.3f} px on screen (limit 0.3)")
    ok &= max(errs) < 0.3

    # 3. decode through the found mapping
    gray = cv2.cvtColor(screen, cv2.COLOR_BGR2GRAY)
    got, copies = mt.decode_frame(gray, aff, v.layout)
    print(f"3. code read through the mapping: {got} (should be {n}); copies {copies}")
    ok &= got == n

    # 4. two rings at known places
    S = r["eye_dist_px"]
    drawn = screen.copy()
    centres = []
    for key in ("eye_r", "eye_l"):
        x, y = true(r[f"{key}_px"] + 3.0, r[f"{key}_py"] - 2.0)
        centres.append((x, y))
        cv2.ellipse(drawn, (int(round((x - 0.5) * 16)), int(round((y - 0.5) * 16))),
                    (int(0.34 * S * s * 16), int(0.28 * S * s * 16)), 0, 0, 360, (20, 20, 20),
                    max(2, int(0.06 * S * s)), cv2.LINE_AA, 4)
    g = mt.find_glasses(drawn, src, true, r)
    found = sorted(g["lenses"])
    want = sorted(centres)
    if len(found) != 2:
        print(f"4. glasses: FAILED, lenses found {found}")
        return 1
    e = max(math.hypot(a[0] - b[0], a[1] - b[1]) for a, b in zip(found, want))
    print(f"4. ring centres found within {e:.3f} px of where they were drawn (limit 0.5); present={g['present']} area={g['area']:.3f}")
    ok &= e < 0.5
    print("ALL PASSED" if ok else "SOME FAILED")
    return 0 if ok else 1


if __name__ == "__main__":
    sys.exit(main())
