"""Tile the 5 b12 keyframes into one strip for inspection."""
import os

import cv2
import numpy as np

SB = r"C:/Users/tukum/Downloads/motion-bits/productions/tuong-gioi-storyboard"
OUT = os.path.join(SB, "runs/_tmp/assemble/b12_strip.png")
tiles = []
for i in range(1, 6):
    p = os.path.join(SB, "runs/ink/shots/b12_k%d.png" % i)
    img = cv2.imread(p)
    h, w = img.shape[:2]
    tiles.append(cv2.resize(img, (640, int(640 * h / w))))
th = tiles[0].shape[0]
sheet = np.full((th + 30, 640 * len(tiles), 3), 18, np.uint8)
for i, t in enumerate(tiles):
    sheet[0:th, i * 640:(i + 1) * 640] = t
    cv2.putText(sheet, "k%d" % (i + 1), (i * 640 + 10, th + 24),
                cv2.FONT_HERSHEY_SIMPLEX, 0.8, (255, 255, 255), 2, cv2.LINE_AA)
cv2.imwrite(OUT, sheet)
print("wrote", OUT, sheet.shape)
