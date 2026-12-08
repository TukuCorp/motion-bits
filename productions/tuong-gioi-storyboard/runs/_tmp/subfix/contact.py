"""Same contact sheet tg-assemble built (runs/_tmp/assemble/contact.py):
one frame per beat at beat midpoints from the final film, tiled
640x360 with beat-id + time label, into runs/ink/contact.png.
Tiles kept in this folder."""
import os
import subprocess

import cv2
import numpy as np

SB = r"C:/Users/tukum/Downloads/motion-bits/productions/tuong-gioi-storyboard"
SRC = os.path.join(SB, "runs/ink/tuong-gioi-ink-v4.mp4")
OUT = os.path.join(SB, "runs/ink/contact.png")
TMP = os.path.join(SB, "runs/_tmp/subfix/tiles")
os.makedirs(TMP, exist_ok=True)

BEATS = [
    ("b01", 2.0), ("b02", 6.5), ("b03", 11.0), ("b04", 15.0),
    ("b05", 19.0), ("b06", 23.0), ("b07", 27.0), ("b08", 31.0),
    ("b09a", 35.0), ("b09b", 39.0), ("b09c", 43.0), ("b10", 48.0),
    ("b11", 53.0), ("b12", 57.5),
]

tiles = []
for bid, t in BEATS:
    p = os.path.join(TMP, bid + ".png")
    subprocess.run(
        ["ffmpeg", "-y", "-v", "error", "-ss", str(t), "-i", SRC,
         "-frames:v", "1", "-vf", "scale=640:360", p], check=True)
    tiles.append(p)

cols, tw, th, lh = 4, 640, 360, 34
rows = (len(tiles) + cols - 1) // cols
sheet = np.full((rows * (th + lh), cols * tw, 3), 18, np.uint8)
for i, (bid, t) in enumerate(BEATS):
    r, c = divmod(i, cols)
    y0, x0 = r * (th + lh), c * tw
    img = cv2.imread(tiles[i])
    sheet[y0:y0 + th, x0:x0 + tw] = img
    cv2.putText(sheet, "%s  %.1fs" % (bid, t), (x0 + 10, y0 + th + 24),
                cv2.FONT_HERSHEY_SIMPLEX, 0.8, (255, 255, 255), 2,
                cv2.LINE_AA)
cv2.imwrite(OUT, sheet)
print("wrote", OUT, sheet.shape)
