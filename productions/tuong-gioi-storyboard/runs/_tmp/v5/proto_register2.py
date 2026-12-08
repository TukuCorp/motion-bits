import cv2, numpy as np
from pathlib import Path
SB = Path("C:/Users/tukum/Downloads/motion-bits/productions/tuong-gioi-storyboard")

def load(p):
    im = cv2.imread(str(p))
    return cv2.resize(im, (1920, 1080), interpolation=cv2.INTER_LANCZOS4) if im.shape[:2] != (1080, 1920) else im

def bg_mask(panel, pose):
    diff = np.abs(panel.astype(int) - pose.astype(int)).max(axis=2)
    changed = (diff > 18).astype(np.uint8) * 255
    dil = cv2.dilate(changed, np.ones((11, 11), np.uint8))
    return dil == 0

def mad(panel, pose, mask):
    d = np.abs(panel.astype(float) - pose.astype(float)).mean(axis=2)
    return float(d[mask].mean())

panel = load(SB / "panels/ink/b07.png")
pose = load(SB / "panels/ink/poses/b07_p1.png")
ga = cv2.cvtColor(panel, cv2.COLOR_BGR2GRAY)
gb = cv2.cvtColor(pose, cv2.COLOR_BGR2GRAY)
orb = cv2.ORB_create(nfeatures=8000)
kpa, da = orb.detectAndCompute(ga, None)
kpb, db = orb.detectAndCompute(gb, None)
m = cv2.BFMatcher(cv2.NORM_HAMMING, crossCheck=True).match(db, da)
m = sorted(m, key=lambda x: x.distance)
m = [x for x in m if x.distance <= 72][:1200]
src = np.float32([kpb[x.queryIdx].pt for x in m]).reshape(-1, 1, 2)
dst = np.float32([kpa[x.trainIdx].pt for x in m]).reshape(-1, 1, 2)
diff = np.abs(panel.astype(int) - pose.astype(int)).max(axis=2)
for dil in (0, 3, 5):
    changed = (diff > 18).astype(np.uint8) * 255
    if dil:
        changed = cv2.dilate(changed, np.ones((dil, dil), np.uint8))
    keep = np.array([changed[int(round(p[0][1])), int(round(p[0][0]))] == 0 for p in dst])
    print(f"dilate={dil} kept={int(keep.sum())}/{len(m)}")
    if keep.sum() >= 20:
        H, inl = cv2.findHomography(src[keep], dst[keep], cv2.RANSAC, 3.0)
        if H is not None:
            print("  H", np.round(H / H[2, 2], 5).tolist(), "inliers", int(inl.sum()))

# ECC refinement from identity and from ORB-H(identity-ish), affine, on downscaled grays for speed
for scale, use_mask in [(0.25, False), (0.5, False)]:
    a = cv2.resize(ga, None, fx=scale, fy=scale).astype(np.float32) / 255.0
    b = cv2.resize(gb, None, fx=scale, fy=scale).astype(np.float32) / 255.0
    warp = np.eye(2, 3, dtype=np.float32)
    crit = (cv2.TERM_CRITERIA_EPS | cv2.TERM_CRITERIA_COUNT, 200, 1e-6)
    try:
        cc, warp = cv2.findTransformECC(a, b, warp, cv2.MOTION_AFFINE, crit, None, 5)
        print(f"ECC scale={scale} cc={cc:.4f} warp={np.round(warp,4).tolist()}")
    except Exception as e:
        print(f"ECC scale={scale} failed: {e}")
