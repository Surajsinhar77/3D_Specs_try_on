"""r22: separate the thin dark frame from the white paper, the hands and the room in a paper photo.

Usage: python segment.py OUT_DIR PHOTO [PHOTO ...]

Per photo (all from the photo alone, the same settings for every photo; nothing tuned per photo):
 - paper region: bright (grey >= PAPER_MIN) and low colour (HSV saturation <= 60) pixels, closed
   with a 21 px disc so the thin wires lying on it do not cut it, the largest piece kept, holes
   filled;
 - hand region: skin-like pixels (saturation >= 45, hue 0..25 of 180, not bright) in blobs of at
   least 1500 px, widened by HAND_PAD px;
 - frame pixels: dark thin structures = black-hat of the grey picture with an 11 px disc (things
   thinner than about 10 px that are darker than their surroundings) above BH_T grey levels, small
   specks (< 25 px) removed;
 - compared region = paper region minus hand region; frame mask used for checking = frame pixels
   inside the compared region.
Writes OUT_DIR/<name>_masks.png (4 channels packed as grey levels: see save()), and
OUT_DIR/<name>_overlay.jpg for checking by eye: frame pixels red, compared region tinted green,
hands blue.
"""
import os
import sys

import cv2
import numpy as np
from scipy import ndimage

PAPER_MIN = 110
BH_T = 22
HAND_PAD = 6


def disc(r):
    return cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (2 * r + 1, 2 * r + 1))


def segment(img):
    grey = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)
    hsv = cv2.cvtColor(img, cv2.COLOR_BGR2HSV)
    S, V, Hh = hsv[:, :, 1], hsv[:, :, 2], hsv[:, :, 0]
    # plain light background: after removing thin dark lines (closing), light, colourless, smooth
    bg = cv2.morphologyEx(grey, cv2.MORPH_CLOSE, disc(9)).astype(np.float32)
    mu = cv2.blur(bg, (15, 15))
    sd = np.sqrt(np.maximum(cv2.blur(bg * bg, (15, 15)) - mu * mu, 0))
    Sc = cv2.morphologyEx(S, cv2.MORPH_OPEN, disc(6))     # colour of the background, wires removed
    bright = ((bg >= PAPER_MIN) & (Sc <= 50) & (sd <= 10)).astype(np.uint8)
    # textured walls (the window grille): bright only in thin bars between dark holes; a light area
    # that does not survive an opening with a 9 px disc on the lightly closed picture is texture
    solid = (cv2.morphologyEx(cv2.morphologyEx(grey, cv2.MORPH_CLOSE, disc(4)), cv2.MORPH_OPEN, disc(4)) >= PAPER_MIN)
    solid = cv2.morphologyEx(solid.astype(np.uint8), cv2.MORPH_CLOSE, disc(9))
    bright = (bright & solid).astype(np.uint8)
    paper = cv2.morphologyEx(bright, cv2.MORPH_OPEN, disc(3))
    paper = cv2.morphologyEx(paper, cv2.MORPH_CLOSE, disc(6))
    n, lab, st, _ = cv2.connectedComponentsWithStats(paper, connectivity=4)
    keep = np.zeros(n, bool)
    keep[1:] = st[1:, cv2.CC_STAT_AREA] >= 20000
    paper = keep[lab].astype(np.uint8)
    paper = cv2.erode(paper, disc(2))
    skin = ((S >= 45) & ((Hh <= 20) | (Hh >= 170)) & (V < 235)).astype(np.uint8)
    skin = cv2.morphologyEx(skin, cv2.MORPH_OPEN, disc(2))
    n, lab, st, _ = cv2.connectedComponentsWithStats(skin, connectivity=8)
    keep = np.zeros(n, bool)
    keep[1:] = st[1:, cv2.CC_STAT_AREA] >= 1500
    hand = keep[lab].astype(np.uint8)
    hand = cv2.dilate(cv2.morphologyEx(hand, cv2.MORPH_CLOSE, disc(5)), disc(HAND_PAD))
    g = cv2.GaussianBlur(grey, (3, 3), 0.8)
    bh = cv2.morphologyEx(g, cv2.MORPH_BLACKHAT, disc(5)).astype(np.int16)
    frame = (bh >= BH_T).astype(np.uint8)
    n, lab, st, _ = cv2.connectedComponentsWithStats(frame, connectivity=8)
    keep = np.zeros(n, bool)
    keep[1:] = st[1:, cv2.CC_STAT_AREA] >= 25
    frame = keep[lab].astype(np.uint8)
    region = ((paper > 0) & (hand == 0)).astype(np.uint8)
    frame_in = (frame & region).astype(np.uint8)
    return {"paper": paper, "hand": hand, "frame_all": frame, "region": region, "frame": frame_in, "blackhat": bh}


def save(out_dir, name, img, m):
    packed = (m["frame"] * 1 + m["region"] * 2 + m["hand"] * 4 + m["frame_all"] * 8).astype(np.uint8)
    cv2.imwrite(os.path.join(out_dir, f"{name}_masks.png"), packed)
    ov = img.copy()
    ov[m["region"] > 0] = (0.75 * ov[m["region"] > 0] + 0.25 * np.array([0, 255, 0])).astype(np.uint8)
    ov[m["hand"] > 0] = (0.6 * ov[m["hand"] > 0] + 0.4 * np.array([255, 0, 0])).astype(np.uint8)
    ov[m["frame_all"] > 0] = (0, 160, 255)
    ov[m["frame"] > 0] = (0, 0, 255)
    cv2.imwrite(os.path.join(out_dir, f"{name}_overlay.jpg"), ov, [cv2.IMWRITE_JPEG_QUALITY, 88])


def load_masks(path):
    p = cv2.imread(path, cv2.IMREAD_GRAYSCALE)
    return {"frame": (p & 1) > 0, "region": (p & 2) > 0, "hand": (p & 4) > 0, "frame_all": (p & 8) > 0}


if __name__ == "__main__":
    out = sys.argv[1]
    os.makedirs(out, exist_ok=True)
    for f in sys.argv[2:]:
        img = cv2.imread(f)
        m = segment(img)
        name = os.path.splitext(os.path.basename(f))[0]
        save(out, name, img, m)
        print(name, "frame px", int(m["frame"].sum()), "all frame px", int(m["frame_all"].sum()),
              "region px", int(m["region"].sum()), "hand px", int(m["hand"].sum()))
