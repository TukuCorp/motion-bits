"""Downscale HyperFrames snapshots to ~400px wide (phone width) for
legibility review. Reads the snapshot dir given on argv, writes
phone-<time>.png into runs/_tmp/subfix/phone/."""
import os
import sys

import cv2

SB = r"C:/Users/tukum/Downloads/motion-bits/productions/tuong-gioi-storyboard"
SRC_DIR = sys.argv[1]
OUT = os.path.join(SB, "runs/_tmp/subfix/phone")
os.makedirs(OUT, exist_ok=True)

names = [
    ("frame-00-at-15s.png", "s3-15s"),
    ("frame-01-at-19s.png", "s4-19s"),
    ("frame-02-at-23s.png", "s5-23s"),
    ("frame-03-at-6.5s.png", "s2-6.5s"),
    ("frame-04-at-31s.png", "s6-31s"),
    ("frame-05-at-48s.png", "s7-48s"),
    ("frame-06-at-2s.png", "s1-2s"),
    ("frame-07-at-53s.png", "s8-53s"),
]
for fn, label in names:
    src = os.path.join(SRC_DIR, fn)
    img = cv2.imread(src)
    if img is None:
        raise SystemExit("missing " + src)
    small = cv2.resize(img, (400, 225), interpolation=cv2.INTER_AREA)
    dst = os.path.join(OUT, "phone-" + label + ".png")
    cv2.imwrite(dst, small)
    print(dst, small.shape)
