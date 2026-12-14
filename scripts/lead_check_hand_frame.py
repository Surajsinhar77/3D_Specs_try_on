# Usage: C:\Python313\python.exe lead_check_hand_frame.py VIDEO_DIR FRAME OUT_PNG
# Lead's spot check of a rig hand video: prints how much of the frame the hand mask covers (from
# the mask's alpha channel) and its bounding box, and writes the video frame (read from the .y4m,
# 640x480 4:2:0) with the mask outline drawn on it, so it can be looked at. Read-only on the video.
import os
import sys

import cv2
import numpy as np


def read_y4m_frame(path, index, width=640, height=480):
    frame_bytes = width * height * 3 // 2
    with open(path, 'rb') as f:
        header = f.readline()                      # stream header
        for _ in range(index):
            f.readline()                           # 'FRAME' line
            f.seek(frame_bytes, 1)
        f.readline()
        data = np.frombuffer(f.read(frame_bytes), dtype=np.uint8)
    yuv = data.reshape((height * 3 // 2, width))
    return cv2.cvtColor(yuv, cv2.COLOR_YUV2BGR_I420)


def main():
    video_dir, frame, out_png = sys.argv[1], int(sys.argv[2]), sys.argv[3]
    name = os.path.basename(os.path.normpath(video_dir))
    mask = cv2.imread(os.path.join(video_dir, 'masks', f'mask_{frame:05d}.png'), cv2.IMREAD_UNCHANGED)
    alpha = mask[:, :, 3] if mask.ndim == 3 and mask.shape[2] == 4 else mask
    hand = alpha > 127
    print(f'mask shape {mask.shape}; hand pixels {int(hand.sum())} = {100 * hand.mean():.1f}% of frame')
    ys, xs = np.nonzero(hand)
    if len(xs):
        print(f'hand box: x {xs.min()}..{xs.max()}, y {ys.min()}..{ys.max()}')
    image = read_y4m_frame(os.path.join(video_dir, f'{name}.y4m'), frame)
    contours, _ = cv2.findContours(hand.astype(np.uint8), cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_SIMPLE)
    cv2.drawContours(image, contours, -1, (0, 0, 255), 1)
    cv2.imwrite(out_png, image)
    print('wrote', out_png)


if __name__ == '__main__':
    main()
