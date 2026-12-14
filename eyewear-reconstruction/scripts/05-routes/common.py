"""Item 5 shared helpers: paths, the 16 official cameras of glasses_002, masks, projection,
truth loading. Every route reads its inputs only through here.

Camera convention used here (OpenCV): x_cam = R @ X_world + t, u = fx*x/z + cx, v = fy*y/z + cy.
transforms.json holds Blender camera-to-world matrices (OpenGL camera: looks down -Z, +Y up).
"""
import json
import os
import sys

import cv2
import numpy as np

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))   # eyewear-reconstruction
TRYON = os.path.dirname(ROOT)
DATA = os.path.join(ROOT, "data", "omniobject3d-glasses", "glasses_002")
RENDERS = os.path.join(DATA, "renders")
RES = os.path.join(ROOT, "results", "05-routes")
FRAME3D = os.path.join(TRYON, "scripts", "frame3d")
sys.path.insert(0, FRAME3D)
from glb_io import read_glb, write_glb  # noqa: E402,F401  (r21's own reader/writer, reused)

# FIXED before any run (brief, 20:39): every 4th view held out
HELD_OUT = [3, 7, 11, 15]
BUILD = [i for i in range(16) if i not in HELD_OUT]

META = json.load(open(os.path.join(DATA, "metadata.json"), encoding="utf-8"))
SCALE = META["raw_to_render_alignment"]["scale"]        # render units per raw unit
MM_PER_RENDER_UNIT = 1.0 / SCALE                        # raw units assumed mm (JUDGEMENT, see doc)

# candidate GLB(glTF Y-up) -> Blender world (Z-up) axis maps, decided by projection test
AXIS_CANDIDATES = {
    "identity": np.eye(3),
    "gltf_to_blender": np.array([[1, 0, 0], [0, 0, -1], [0, 1, 0]], float),    # (x,y,z)->(x,-z,y)
    "blender_to_gltf": np.array([[1, 0, 0], [0, 0, 1], [0, -1, 0]], float),
}


def cameras():
    tj = json.load(open(os.path.join(RENDERS, "transforms.json"), encoding="utf-8"))
    out = []
    for i, fr in enumerate(tj["frames"]):
        c2w = np.array(fr["transform_matrix"], float)
        w, h = fr["image_width"], fr["image_height"]
        f = 0.5 * w / np.tan(0.5 * fr["camera_angle_x"])
        K = np.array([[f, 0, (w - 1) / 2.0], [0, f, (h - 1) / 2.0], [0, 0, 1]])
        Rc2w = c2w[:3, :3] @ np.diag([1, -1, -1])      # OpenGL camera -> OpenCV camera
        R = Rc2w.T
        center = c2w[:3, 3]
        t = -R @ center
        out.append({"i": i, "file": fr["file_path"], "K": K, "R": R, "t": t, "center": center, "w": w, "h": h})
    return out


def mask(i, thr=127):
    img = cv2.imread(os.path.join(RENDERS, f"{i:03d}.png"), cv2.IMREAD_UNCHANGED)
    return img[:, :, 3] > thr


def rgba(i):
    return cv2.imread(os.path.join(RENDERS, f"{i:03d}.png"), cv2.IMREAD_UNCHANGED)


def project(X, cam):
    pc = X @ cam["R"].T + cam["t"]
    z = pc[:, 2]
    u = cam["K"][0, 0] * pc[:, 0] / z + cam["K"][0, 2]
    v = cam["K"][1, 1] * pc[:, 1] / z + cam["K"][1, 2]
    return np.c_[u, v], z


def render_points_mask(V, cam, shape, T=None):
    """Silhouette of a mesh (V world, T triangles) or of points when T is None."""
    uv, z = project(V, cam)
    img = np.zeros(shape, np.uint8)
    if T is None:
        T = getattr(render_points_mask, "_T", None)
    if T is None:
        ui = np.round(uv).astype(int)
        ok = (ui[:, 0] >= 0) & (ui[:, 0] < shape[1]) & (ui[:, 1] >= 0) & (ui[:, 1] < shape[0])
        img[ui[ok, 1], ui[ok, 0]] = 1
        return img > 0
    shift = 4
    P = np.round(uv * (1 << shift)).astype(np.int32)
    tri = P[T]
    for tr in tri:
        cv2.fillConvexPoly(img, tr, 1, lineType=cv2.LINE_8, shift=shift)
    return img > 0


def silhouette(V, T, cam, shape=(512, 512)):
    return render_points_mask(V, cam, shape, T=T)


def load_truth_render_units():
    g = read_glb(os.path.join(DATA, "model.glb"))
    Vs, Ts, off = [], [], 0
    for p in g["parts"]:
        Vs.append(p["positions"])
        Ts.append(p["triangles"] + off)
        off += len(p["positions"])
    V = np.vstack(Vs)
    T = np.vstack(Ts)
    render_points_mask._T = T
    return V, T


def iou(a, b):
    u = np.logical_or(a, b).sum()
    return float(np.logical_and(a, b).sum() / u) if u else 0.0


def peak_mem_mb():
    """Peak working set and peak private (commit) bytes of this process, in MB (Windows psapi)."""
    import ctypes
    from ctypes import wintypes

    class PMC(ctypes.Structure):
        _fields_ = [("cb", wintypes.DWORD), ("PageFaultCount", wintypes.DWORD),
                    ("PeakWorkingSetSize", ctypes.c_size_t), ("WorkingSetSize", ctypes.c_size_t),
                    ("QuotaPeakPagedPoolUsage", ctypes.c_size_t), ("QuotaPagedPoolUsage", ctypes.c_size_t),
                    ("QuotaPeakNonPagedPoolUsage", ctypes.c_size_t), ("QuotaNonPagedPoolUsage", ctypes.c_size_t),
                    ("PagefileUsage", ctypes.c_size_t), ("PeakPagefileUsage", ctypes.c_size_t)]
    c = PMC()
    c.cb = ctypes.sizeof(PMC)
    k32 = ctypes.windll.kernel32
    k32.GetCurrentProcess.restype = wintypes.HANDLE
    k32.K32GetProcessMemoryInfo.argtypes = [wintypes.HANDLE, ctypes.POINTER(PMC), wintypes.DWORD]
    ok = k32.K32GetProcessMemoryInfo(k32.GetCurrentProcess(), ctypes.byref(c), c.cb)
    if not ok:
        return {"error": "K32GetProcessMemoryInfo failed"}
    return {"peak_working_set_mb": c.PeakWorkingSetSize / 2**20, "peak_commit_mb": c.PeakPagefileUsage / 2**20}


def alignment():
    return json.load(open(os.path.join(RES, "truth_alignment.json"), encoding="utf-8"))


def render_to_project_m(X_render):
    a = alignment()
    A = np.array(a["A_render_to_project"])
    return (X_render - np.array(a["center_render"])) @ A.T * a["mm_per_render_unit_renders"] / 1000.0


def project_m_to_render(Vp_m):
    a = alignment()
    A = np.array(a["A_render_to_project"])
    return (Vp_m * 1000.0 / a["mm_per_render_unit_renders"]) @ A + np.array(a["center_render"])


def log(path, msg):
    import time
    line = f"{time.strftime('%H:%M:%S')} {msg}"
    print(line, flush=True)
    with open(path, "a", encoding="utf-8") as f:
        f.write(line + "\n")
