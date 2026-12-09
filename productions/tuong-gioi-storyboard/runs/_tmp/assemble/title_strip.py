"""Tile the title write-on snapshots into one quick strip (640 wide)."""
import glob
import os

import cv2
import numpy as np

D = os.path.join(r"C:/Users/tukum/Downloads/motion-bits/productions/tuong-gioi-storyboard",
                 r"runs/ink/.hyperframes/artifacts/snapshots/94dc6878-b591-4438-aa09-fc6ca91de7a4")
OUT = os.path.join(r"C:/Users/tukum/Downloads/motion-bits/productions/tuong-gioi-storyboard",
                   r"runs/_tmp/assemble/title_strip.png")
files = sorted(glob.glob(os.path.join(D, "frame-*.png")))
tiles = []
for p in files:
    img = cv2.imread(p)
    tiles.append(cv2.resize(img, (640, 360)))
sheet = np.full((360 + 28, 640 * len(tiles), 3), 18, np.uint8)
for i, (p, t) in enumerate(zip(files, tiles)):
    sheet[0:360, i * 640:(i + 1) * 640] = t
    label = os.path.basename(p).replace("frame-00-at-", "").replace("frame-0", "").replace(".png", "")
    cv2.putText(sheet, label, (i * 640 + 8, 384), cv2.FONT_HERSHEY_SIMPLEX,
                0.6, (255, 255, 255), 1, cv2.LINE_AA)
cv2.imwrite(OUT, sheet)
print("wrote", OUT, sheet.shape)
