"""Draw numbered cross-hairs and a pixel grid on an image, to check or pick points by eye.

Usage (needs opencv, so run without -I):
    C:\\Python313\\python.exe mark_points.py IMAGE OUT [x,y ...] [--crop x0,y0,x1,y1] [--scale K] [--grid N]

Cross-hairs are drawn at each x,y (in IMAGE pixels); grid lines every N pixels (default 50)
are labelled with their pixel value; the crop is then enlarged K times (default 2).
"""
import sys

import cv2


def main():
    arguments = sys.argv[1:]
    if len(arguments) < 2:
        print(__doc__)
        return 2
    source, out = arguments[0], arguments[1]
    crop = None
    scale = 2.0
    grid = 50
    points = []
    i = 2
    while i < len(arguments):
        item = arguments[i]
        if item == "--crop":
            crop = [int(v) for v in arguments[i + 1].split(",")]
            i += 2
        elif item == "--scale":
            scale = float(arguments[i + 1])
            i += 2
        elif item == "--grid":
            grid = int(arguments[i + 1])
            i += 2
        else:
            points.append([float(v) for v in item.split(",")])
            i += 1
    image = cv2.imread(source)
    h, w = image.shape[:2]
    x0, y0, x1, y1 = crop if crop else (0, 0, w, h)
    part = image[y0:y1, x0:x1]
    part = cv2.resize(part, None, fx=scale, fy=scale, interpolation=cv2.INTER_CUBIC)
    for gx in range((x0 // grid + 1) * grid, x1, grid):
        X = int((gx - x0) * scale)
        cv2.line(part, (X, 0), (X, part.shape[0]), (255, 255, 255), 1)
        cv2.putText(part, str(gx), (X + 2, 14), cv2.FONT_HERSHEY_SIMPLEX, 0.4, (255, 255, 255), 1)
    for gy in range((y0 // grid + 1) * grid, y1, grid):
        Y = int((gy - y0) * scale)
        cv2.line(part, (0, Y), (part.shape[1], Y), (255, 255, 255), 1)
        cv2.putText(part, str(gy), (2, Y - 2), cv2.FONT_HERSHEY_SIMPLEX, 0.4, (255, 255, 255), 1)
    for number, (px, py) in enumerate(points, start=1):
        X, Y = int((px - x0) * scale), int((py - y0) * scale)
        cv2.line(part, (X - 12, Y), (X + 12, Y), (0, 255, 0), 1)
        cv2.line(part, (X, Y - 12), (X, Y + 12), (0, 255, 0), 1)
        cv2.putText(part, str(number), (X + 5, Y - 5), cv2.FONT_HERSHEY_SIMPLEX, 0.5, (0, 255, 255), 1)
    cv2.imwrite(out, part)
    print(f"written {out} ({part.shape[1]}x{part.shape[0]})")
    return 0


if __name__ == "__main__":
    sys.exit(main())
