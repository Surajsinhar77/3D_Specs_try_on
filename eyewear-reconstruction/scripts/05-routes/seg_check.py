"""Item 5 (A6): one small check of EfficientSAM-Ti (Apache-2.0, ONNX, CPU) on real photos.
Images: 3 LeRobot frames (work/05-tmp/lerobot/, made by extract_lerobot_frames.ps1) and 3 of the
owner's photos (read only from try-ON/results/frame-capture/sorted/, never copied).
Prompts per image:
  auto = one box = the whole image minus a 2% margin (no input set by eye);
  eye  = one box around the glasses that I placed by eye after looking at the image (an input set by
         eye; item 1 wants zero, so this does not meet item 1). Boxes are written below.
EfficientSAM point labels: 2 = box top-left, 3 = box bottom-right (its repo's convention).
Outputs: results/05-routes/seg/<name>_<prompt>.png = a CROP of the eye box (+20 px) only, mask in red
over the image (crops keep people out of the pictures as far as possible), seg_results.json.

Usage: python seg_check.py
"""
import json
import os
import sys
import time

import cv2
import numpy as np
import onnxruntime as ort

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import common as C  # noqa: E402

MD = os.path.join(C.ROOT, "models", "efficientsam")
OUT = os.path.join(C.RES, "seg")
SORTED = os.path.join(C.TRYON, "results", "frame-capture", "sorted")
IMAGES = [
    ("lerobot_t3", os.path.join(C.ROOT, "work", "05-tmp", "lerobot", "lerobot_t3.png"), [125, 368, 325, 450]),
    ("lerobot_t10", os.path.join(C.ROOT, "work", "05-tmp", "lerobot", "lerobot_t10.png"), [165, 220, 380, 412]),
    ("lerobot_t20", os.path.join(C.ROOT, "work", "05-tmp", "lerobot", "lerobot_t20.png"), [238, 200, 460, 452]),
    ("owner_002_front", os.path.join(SORTED, "2-front", "20261213-001931_002_front.jpg"), [360, 180, 750, 455]),
    ("owner_005_threequarter", os.path.join(SORTED, "5-three-quarter", "20261213-001931_005_side-left.jpg"), [375, 140, 930, 460]),
    ("owner_011_back", os.path.join(SORTED, "3-back-inside", "20261213-001931_011_back.jpg"), [340, 215, 1040, 690]),
]


def main():
    os.makedirs(OUT, exist_ok=True)
    so = ort.SessionOptions()
    t0 = time.time()
    enc = ort.InferenceSession(os.path.join(MD, "efficientsam_ti_encoder.onnx"), so, providers=["CPUExecutionProvider"])
    dec = ort.InferenceSession(os.path.join(MD, "efficientsam_ti_decoder.onnx"), so, providers=["CPUExecutionProvider"])
    t_load = time.time() - t0
    res = {"model": "EfficientSAM-Ti ONNX (encoder 24,799,761 + decoder 16,565,728 bytes)", "threads": "onnxruntime default",
           "seconds_load": t_load, "images": []}
    for name, path, box in IMAGES:
        bgr = cv2.imread(path, cv2.IMREAD_COLOR)
        h, w = bgr.shape[:2]
        x = (cv2.cvtColor(bgr, cv2.COLOR_BGR2RGB).astype(np.float32) / 255.0).transpose(2, 0, 1)[None]
        t1 = time.time()
        emb = enc.run(None, {"batched_images": x})[0]
        t_enc = time.time() - t1
        item = {"name": name, "size": [w, h], "eye_box": box, "seconds_encoder": t_enc, "prompts": {}}
        mg = 0.02
        prompts = {"auto": [mg * w, mg * h, (1 - mg) * w, (1 - mg) * h], "eye": box}
        x0, y0, x1, y1 = box
        cx0, cy0, cx1, cy1 = max(x0 - 20, 0), max(y0 - 20, 0), min(x1 + 20, w), min(y1 + 20, h)
        for pn, b in prompts.items():
            pts = np.array([[[[b[0], b[1]], [b[2], b[3]]]]], np.float32)
            lab = np.array([[[2, 3]]], np.float32)
            t2 = time.time()
            logits, iou, _ = dec.run(None, {"image_embeddings": emb, "batched_point_coords": pts, "batched_point_labels": lab,
                                            "orig_im_size": np.array([h, w], np.int64)})
            t_dec = time.time() - t2
            k = int(np.argmax(iou[0, 0]))
            m = logits[0, 0, k] >= 0
            inbox = m[y0:y1, x0:x1]
            item["prompts"][pn] = {"seconds_decoder": t_dec, "pred_iou": float(iou[0, 0, k]), "mask_pixels": int(m.sum()),
                                   "share_of_image": float(m.mean()), "share_of_eye_box": float(inbox.mean()),
                                   "share_of_mask_inside_eye_box": float(inbox.sum() / max(m.sum(), 1))}
            vis = bgr.copy()
            vis[m] = (0.45 * vis[m] + 0.55 * np.array([0, 0, 255])).astype(np.uint8)
            cv2.rectangle(vis, (int(x0), int(y0)), (int(x1), int(y1)), (255, 0, 0), 1)
            crop = vis[cy0:cy1, cx0:cx1]
            if crop.shape[1] < 600:
                f = 600 / crop.shape[1]
                crop = cv2.resize(crop, None, fx=f, fy=f, interpolation=cv2.INTER_NEAREST)
            cv2.imwrite(os.path.join(OUT, f"{name}_{pn}.png"), crop)
        res["images"].append(item)
        print(name, json.dumps(item, default=float))
    res["peak_memory"] = C.peak_mem_mb()
    with open(os.path.join(OUT, "seg_results.json"), "w", encoding="utf-8") as f:
        json.dump(res, f, indent=1, default=float)
    print(res["peak_memory"], "load", t_load)


if __name__ == "__main__":
    main()
