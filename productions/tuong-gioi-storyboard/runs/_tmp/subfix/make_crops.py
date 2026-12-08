"""Full-res bottom-band crops (y 830..1080) of the worst three cues."""
import os

import cv2

SNAP = r"C:/Users/tukum/Downloads/motion-bits/productions/tuong-gioi-storyboard/runs/ink/.hyperframes/artifacts/snapshots/6281c6b3-695e-4b0f-a340-cde8f57ce9b8"
OUT = r"C:/Users/tukum/Downloads/motion-bits/productions/tuong-gioi-storyboard/runs/_tmp/subfix/phone"
for fn, label in [("frame-00-at-15s.png", "s3"), ("frame-01-at-19s.png", "s4"),
                  ("frame-02-at-23s.png", "s5")]:
    img = cv2.imread(os.path.join(SNAP, fn))
    crop = img[830:1080, :]
    dst = os.path.join(OUT, "crop-" + label + "-bottom.png")
    cv2.imwrite(dst, crop)
    print(dst, crop.shape)
