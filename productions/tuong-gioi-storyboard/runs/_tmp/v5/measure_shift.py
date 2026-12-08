import cv2, numpy as np
from pathlib import Path
SB = Path("C:/Users/tukum/Downloads/motion-bits/productions/tuong-gioi-storyboard")

def load(p):
    im = cv2.imread(str(p))
    return cv2.resize(im, (1920, 1080), interpolation=cv2.INTER_LANCZOS4) if im.shape[:2] != (1080, 1920) else im

panel = load(SB / "panels/ink/b07.png")
print("panel native loaded shape ok")
regions = {
    "towers_bg": (0, 0, 500, 500),
    "cart_wheel": (480, 400, 900, 1000),
    "cart_top": (500, 80, 1300, 450),
    "guards_right": (1400, 350, 1920, 900),
    "linh": (250, 450, 650, 1050),
    "full": (0, 0, 1920, 1080),
}
ga = cv2.cvtColor(panel, cv2.COLOR_BGR2GRAY).astype(np.float32)
win = cv2.createHanningWindow((900, 600), cv2.CV_32F)
for name in ["b07_p1.png", "b07_p2.png", "b07_p3.png"]:
    pose = load(SB / f"panels/ink/poses/{name}")
    gb = cv2.cvtColor(pose, cv2.COLOR_BGR2GRAY).astype(np.float32)
    print(name)
    for rname, (x0, y0, x1, y1) in regions.items():
        a = ga[y0:y1, x0:x1]; b = gb[y0:y1, x0:x1]
        h, w = a.shape
        winr = cv2.createHanningWindow((w, h), cv2.CV_32F)
        (dx, dy), resp = cv2.phaseCorrelate(a, b, winr)
        print(f"  {rname:14s} shift dx={dx:+.1f} dy={dy:+.1f} resp={resp:.2f}")
# also hub location via Hough? print native shapes
for p in ["panels/ink/b07.png", "panels/ink/poses/b07_p1.png", "panels/ink/poses/b07_p2.png"]:
    im = cv2.imread(str(SB / p)); print(p, im.shape)
