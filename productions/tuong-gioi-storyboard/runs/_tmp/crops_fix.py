import cv2
import numpy as np

ims = [cv2.imread("runs/ink/shots/b06_k%d.png" % i) for i in range(1, 6)]
small = [cv2.resize(im, (640, 360)) for im in ims]
sheet = np.vstack([np.hstack(small[:3]), np.hstack([small[3], small[4], np.ones_like(small[0]) * 255])])
cv2.imwrite("runs/_tmp/b06_fix_contact.png", sheet)

# right elder face from k5 (screen approx x 0.62-1.0, y 0.30-0.62)
r = ims[4][int(1080 * 0.28):int(1080 * 0.65), int(1920 * 0.60):1920]
cv2.imwrite("runs/_tmp/b06_fix_rightface.png", cv2.resize(r, (1152, 560)))
# hero shell left rim from k5 (x 0.22-0.48, y 0.05-0.45)
s = ims[4][int(1080 * 0.04):int(1080 * 0.46), int(1920 * 0.20):int(1920 * 0.50)]
cv2.imwrite("runs/_tmp/b06_fix_rim.png", cv2.resize(s, (864, 630)))
# hero eyes k1 vs k5 (x 0.30-0.62, y 0.18-0.48 screen-ish, use panel-relative crops per frame)
for tag, im in [("k1", ims[0]), ("k5", ims[4])]:
    e = im[int(1080 * 0.15):int(1080 * 0.50), int(1920 * 0.28):int(1920 * 0.64)]
    cv2.imwrite("runs/_tmp/b06_fix_eyes_%s.png" % tag, cv2.resize(e, (1037, 504)))
print("crops done")
