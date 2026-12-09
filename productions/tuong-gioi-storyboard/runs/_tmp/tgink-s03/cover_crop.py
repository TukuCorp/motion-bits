"""Cover-crop a letterboxed ink panel to 16:9 so no black bar can show.

build_shot.py only stretches the panel to 1920x1080, which would keep the
baked-in black bars of b09a in frame. This helper strips the near-black
border, then centre-crops the surviving art to a 16:9 window (cover, not
letterbox) and writes the result as a PNG the shot config can point at.

Usage: python -X utf8 cover_crop.py <in.png> <out.png> [thresh]
"""
import sys

import cv2
import numpy as np


def main(src, dst, thresh=14):
    im = cv2.imread(src, cv2.IMREAD_COLOR)
    if im is None:
        raise SystemExit("not found: " + src)
    g = cv2.cvtColor(im, cv2.COLOR_BGR2GRAY)
    rows = np.where(g.max(axis=1) > thresh)[0]
    cols = np.where(g.max(axis=0) > thresh)[0]
    y0, y1 = int(rows.min()), int(rows.max()) + 1
    x0, x1 = int(cols.min()), int(cols.max()) + 1
    art = im[y0:y1, x0:x1]
    h, w = art.shape[:2]
    target = 16.0 / 9.0
    if w / h > target:            # too wide: trim left/right
        cw = int(round(h * target))
        cx = (w - cw) // 2
        art = art[:, cx:cx + cw]
    else:                          # too tall: trim top/bottom
        ch = int(round(w / target))
        cy = (h - ch) // 2
        art = art[cy:cy + ch, :]
    cv2.imwrite(dst, art)
    print("cropped %s -> %s  border=%d,%d,%d,%d  out=%dx%d aspect=%.4f"
          % (src, dst, x0, y0, x1, y1, art.shape[1], art.shape[0],
             art.shape[1] / art.shape[0]))


if __name__ == "__main__":
    main(sys.argv[1], sys.argv[2],
         int(sys.argv[3]) if len(sys.argv) > 3 else 14)
