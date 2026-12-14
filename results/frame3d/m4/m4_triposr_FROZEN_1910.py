"""Method M4 of r21: one photo -> 3D with TripoSR (MIT licence; weights models/triposr/model.ckpt,
code work/downloads/triposr-code/, both from VAST-AI-Research / stabilityai). CPU only.
Reads only through capture_io: the ring photo r10_030, its plate, its camera data.

Usage: python m4_triposr.py ID CONDITION OUT_DIR
Writes OUT_DIR/ID.glb and OUT_DIR/ID_m4.json.

What is ours, not TripoSR's: (a) background removal by the clean plate instead of rembg; (b) the
surface is extracted with scikit-image marching cubes on TripoSR's own density field (TripoSR uses
torchmcubes, which needs a C++ build; same field, same threshold 25); (c) the result is turned into
our axes with the input camera's known direction, and sized with the camera data (distance and
focal length): TripoSR's renderer assumes a camera 1.9 units away with a 40 degree view, so one
TripoSR unit is (256 / tan 20 deg / 1.9) pixels of the 512-pixel input, which we turn into mm with
the crop factor and the real camera (6,696 px focal length, 1.25 m). The printed size is NOT used
for scale (see the research file).
"""
import json
import math
import os
import sys
import time
import types

PROJECT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
os.environ["HF_HOME"] = os.path.join(PROJECT, "work", "hf-cache")          # keep the HF cache inside the project
os.environ["HF_HUB_DISABLE_TELEMETRY"] = "1"
sys.path.insert(0, os.path.join(PROJECT, "work", "pylib"))                 # omegaconf, einops (installed for r21)
sys.path.insert(0, os.path.join(PROJECT, "work", "downloads", "triposr-code"))
for name in ("trimesh", "rembg", "torchmcubes"):                           # imported by TripoSR files, not used here
    m = types.ModuleType(name)
    m.marching_cubes = None
    m.Trimesh = None
    sys.modules[name] = m

import cv2  # noqa: E402
import numpy as np  # noqa: E402
import torch  # noqa: E402
from skimage.measure import marching_cubes  # noqa: E402

# transformers 5.14.1, safetensors 0.8.0 and tokenizers are used where they already are (another project's
# venv, read only). numpy, cv2 and torch 2.11 above come from C:\Python313 and stay loaded; only then is
# the venv put first, so transformers gets its own safetensors / tokenizers but our torch.
sys.path.insert(0, r"E:\personal_project_2.o\baby_ai\.venv\Lib\site-packages")
import safetensors  # noqa: E402,F401
import transformers  # noqa: E402,F401

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import capture_io as cio  # noqa: E402
import meshkit as mk  # noqa: E402
from glb_io import write_glb  # noqa: E402

VIEW = "r10_030"
P = {"T_SIL": 14.0, "FG_RATIO": 0.85, "MC_RES": 256, "THRESH": 25.0, "CHUNK": 65536, "PRINTED_SCALE": False}   # FROZEN 19:10: camera-based size (T1: Chamfer 3.29 mm vs 7.31 mm with the printed-size scale)
P.update(json.loads(os.environ.get("M4_PARAMS", "{}")))


def _mem(stage):
    try:
        import psutil
        r = psutil.Process().memory_info()
        print(f"[m4] {stage}: rss {r.rss / 2**30:.2f} GB, private {getattr(r, 'private', 0) / 2**30:.2f} GB", file=sys.stderr, flush=True)
    except Exception:
        pass


def run(fid, condition, out_dir):
    t0 = time.time()
    torch.set_num_threads(max(1, os.cpu_count() - 2))
    from tsr.system import TSR
    ph, pl = cio.photo(fid, VIEW, condition)
    cam = cio.camera(VIEW)
    d = np.abs(ph - pl).max(axis=2)
    alpha = (d > P["T_SIL"]).astype(np.float32)
    alpha = cv2.morphologyEx(alpha, cv2.MORPH_CLOSE, np.ones((3, 3), np.uint8))
    ys, xs = np.nonzero(alpha)
    y0, y1, x0, x1 = ys.min(), ys.max() + 1, xs.min(), xs.max() + 1
    side = max(y1 - y0, x1 - x0)
    S = int(math.ceil(side / P["FG_RATIO"]))
    cyc, cxc = (y0 + y1) / 2, (x0 + x1) / 2
    oy, ox = int(round(cyc - S / 2)), int(round(cxc - S / 2))
    rgb = cv2.cvtColor(ph, cv2.COLOR_BGR2RGB) / 255.0
    canvas = np.full((S, S, 3), 0.5, np.float32)
    acan = np.zeros((S, S), np.float32)
    sy0, sx0 = max(oy, 0), max(ox, 0)
    sy1, sx1 = min(oy + S, ph.shape[0]), min(ox + S, ph.shape[1])
    canvas[sy0 - oy:sy1 - oy, sx0 - ox:sx1 - ox] = rgb[sy0:sy1, sx0:sx1]
    acan[sy0 - oy:sy1 - oy, sx0 - ox:sx1 - ox] = alpha[sy0:sy1, sx0:sx1]
    img = canvas * acan[:, :, None] + 0.5 * (1 - acan[:, :, None])
    img512 = cv2.resize(img, (512, 512), interpolation=cv2.INTER_AREA)
    os.makedirs(out_dir, exist_ok=True)
    cv2.imwrite(os.path.join(out_dir, f"{fid}_m4_input.png"), (cv2.cvtColor(img512, cv2.COLOR_RGB2BGR) * 255).astype(np.uint8))
    t_prep = time.time() - t0
    mdir = os.path.join(PROJECT, "models", "triposr")
    # same steps as TSR.from_pretrained, plus a key rename: the checkpoint was saved with
    # transformers 4.x names for the DINO ViT layers; transformers 5.x (the one on this PC) renamed them
    import re
    from omegaconf import OmegaConf
    cfg = OmegaConf.load(os.path.join(mdir, "config.yaml"))
    OmegaConf.resolve(cfg)
    # built on the 'meta' device (no memory), then the loaded weights become the parameters (assign=True):
    # one copy of the 1.68 GB weights in memory instead of two (memory limit of this laptop)
    with torch.device("meta"):
        model = TSR(cfg)
    sd = torch.load(os.path.join(mdir, "model.ckpt"), map_location="cpu", weights_only=True)
    ren = [(r"encoder\.layer\.(\d+)\.attention\.attention\.query", r"layers.\1.attention.q_proj"),
           (r"encoder\.layer\.(\d+)\.attention\.attention\.key", r"layers.\1.attention.k_proj"),
           (r"encoder\.layer\.(\d+)\.attention\.attention\.value", r"layers.\1.attention.v_proj"),
           (r"encoder\.layer\.(\d+)\.attention\.output\.dense", r"layers.\1.attention.o_proj"),
           (r"encoder\.layer\.(\d+)\.intermediate\.dense", r"layers.\1.mlp.fc1"),
           (r"encoder\.layer\.(\d+)\.output\.dense", r"layers.\1.mlp.fc2"),
           (r"encoder\.layer\.(\d+)\.", r"layers.\1.")]
    want = set(model.state_dict().keys())
    sd2 = {}
    for k, v in sd.items():
        k2 = k
        if k2 not in want and k2.startswith("image_tokenizer.model."):
            for a, b in ren:
                k2 = re.sub(a, b, k2)
        sd2[k2] = v
    missing = sorted(want - set(sd2))
    unexpected = sorted(set(sd2) - want)
    if missing or unexpected:
        print("state dict mismatch after rename; missing:", missing[:8], "unexpected:", unexpected[:8], file=sys.stderr)
    model.load_state_dict(sd2, strict=True, assign=True)
    # buffers that are not in the checkpoint (non-persistent) are still on 'meta': set them
    for mod_name, mod in model.named_modules():
        for b_name, b in list(mod.named_buffers(recurse=False)):
            if b.is_meta:
                if b_name == "image_mean":
                    val = torch.as_tensor([0.485, 0.456, 0.406]).reshape(1, 1, 3, 1, 1)
                elif b_name == "image_std":
                    val = torch.as_tensor([0.229, 0.224, 0.225]).reshape(1, 1, 3, 1, 1)
                else:
                    raise RuntimeError(f"buffer {mod_name}.{b_name} has no value")
                mod.register_buffer(b_name, val, persistent=False)
    model.renderer.set_chunk_size(8192)
    model.eval()
    t_load = time.time() - t0 - t_prep
    del sd, sd2, k, v          # every tensor of the mmap'd file shares one storage: drop them all
    import gc
    gc.collect()
    _mem("model loaded")
    with torch.no_grad():
        codes = model([img512.astype(np.float32)], device="cpu")
    t_fwd = time.time() - t0 - t_prep - t_load
    _mem("forward done")
    rad = model.renderer.cfg.radius
    n = P["MC_RES"]
    lin = np.linspace(-rad, rad, n, dtype=np.float32)
    gx, gy, gz = np.meshgrid(lin, lin, lin, indexing="ij")
    pts = torch.from_numpy(np.stack([gx.ravel(), gy.ravel(), gz.ravel()], 1))
    del gx, gy, gz
    dens = np.empty(len(pts), np.float32)
    with torch.no_grad():
        for a in range(0, len(pts), P["CHUNK"]):
            dens[a:a + P["CHUNK"]] = model.renderer.query_triplane(model.decoder, pts[a:a + P["CHUNK"]], codes[0])["density_act"].numpy().ravel()
    vol = dens.reshape(n, n, n)
    _mem("density grid done")
    t_query = time.time() - t0 - t_prep - t_load - t_fwd
    if vol.max() < P["THRESH"]:
        raise RuntimeError(f"density never reaches the threshold (max {vol.max():.2f})")
    step = 2 * rad / (n - 1)
    verts, faces, _, _ = marching_cubes(vol, P["THRESH"], spacing=(step, step, step))
    Vt = verts - rad                                          # TripoSR axes: x toward the input camera, y image right, z up
    # vertex colours from the field (median used as the material colour)
    with torch.no_grad():
        col = model.renderer.query_triplane(model.decoder, torch.from_numpy(Vt.astype(np.float32)), codes[0])["color"].numpy()
    # scale: TripoSR unit -> pixels of the 512 input -> pixels of the real photo -> mm at the target distance
    px512_per_unit = 256.0 / math.tan(math.radians(20.0)) / 1.9
    px_orig_per_unit = px512_per_unit * S / 512.0
    f = cam["K"][0, 0]
    dist_mm = 1250.0
    mm_per_unit = px_orig_per_unit / f * dist_mm
    # axes: our world = [d_cam, x_img_right, y_img_up] * TripoSR axes
    Rm = cam["R"]                                             # world -> camera (OpenCV): rows x right, y down, z forward
    x_right = Rm[0]
    y_up = -Rm[1]
    d_cam = -Rm[2]                                            # from the object toward the camera
    M = np.stack([d_cam, x_right, y_up], axis=1)              # columns
    Vw = (Vt @ M.T) * mm_per_unit
    # centre: the crop centre's ray at the target distance (where the object was in the picture)
    K = cam["K"]
    ray = np.linalg.inv(K) @ np.array([ox + S / 2, oy + S / 2, 1.0])
    cam_pos = -Rm.T @ cam["t"]
    centre = cam_pos * 1000 + (Rm.T @ (ray / ray[2])) * dist_mm
    Vw = Vw + centre
    T = mk.fix_orientation(Vw, faces[:, ::-1].astype(np.int64), consistent=False)
    # size from the printed size (added after the first tuning run on T1, where the camera-based size
    # was 12% small): if the model has two lens openings seen from the front, scale it about its
    # centre so that the distance between the opening box centres equals the printed A + DBL
    scale_from = "camera"
    if P.get("PRINTED_SCALE", False):
        import measure as msr
        parts_ = [{"label": "triposr", "V": Vw, "T": T, "is_lens": False, "src": "triposr"}]
        zmax = Vw[:, 2].max()
        fr = msr.front_projection(parts_, zmax, frame_only=True)
        if fr is not None:
            ops, _ = msr.openings(*fr)
            L = [o for o in ops if o["cx"] > np.median(Vw[:, 0])]
            Rr = [o for o in ops if o["cx"] <= np.median(Vw[:, 0])]
            if L and Rr:
                bl = max(L, key=lambda o: o["area_mm2"])["box"]
                br = max(Rr, key=lambda o: o["area_mm2"])["box"]
                c_model = math.hypot((bl[0] + bl[2]) / 2 - (br[0] + br[2]) / 2, (bl[1] + bl[3]) / 2 - (br[1] + br[3]) / 2)
                A_p, DBL_p, _ = cio.PRODUCT[fid]["printed"]
                k = (A_p + DBL_p) / c_model
                cen = Vw.mean(0)
                Vw = cen + (Vw - cen) * k
                scale_from = f"printed size (factor {k:.4f})"
    c = np.clip(np.median(col, axis=0), 0, 1)
    lin_c = np.where(c <= 0.04045, c / 12.92, ((c + 0.055) / 1.055) ** 2.4)
    mat = {"name": "m4_triposr", "pbrMetallicRoughness": {"baseColorFactor": lin_c.tolist() + [1], "metallicFactor": 0.0, "roughnessFactor": 0.4}}
    path = os.path.join(out_dir, f"{fid}.glb")
    size = write_glb(path, [{"name": "triposr", "positions": Vw / 1000.0, "triangles": T, "material": 0}], [mat], asset_note="r21 M4 TripoSR")
    info = {"id": fid, "condition": condition, "view": VIEW, "params": P, "crop_px": S, "mm_per_unit": mm_per_unit, "scale_from": scale_from,
            "seconds": {"prepare": t_prep, "load_model": t_load, "forward": t_fwd, "density_grid": t_query, "total": time.time() - t0},
            "triangles": int(len(T)), "glb_bytes": size, "density_max": float(vol.max()), "torch": torch.__version__,
            "threads": torch.get_num_threads()}
    with open(os.path.join(out_dir, f"{fid}_m4.json"), "w", encoding="utf-8") as f_:
        json.dump(info, f_, indent=1)
    print(f"{fid} {condition}: {path} {size:,} bytes, {len(T)} triangles, {info['seconds']}")


if __name__ == "__main__":
    run(sys.argv[1], sys.argv[2], sys.argv[3])
