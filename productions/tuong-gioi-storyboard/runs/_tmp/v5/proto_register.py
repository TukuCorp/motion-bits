import cv2, numpy as np
from pathlib import Path
SB = Path("C:/Users/tukum/Downloads/motion-bits/productions/tuong-gioi-storyboard")

def load(p, w=1920, h=1080):
    im = cv2.imread(str(p))
    return cv2.resize(im, (w, h), interpolation=cv2.INTER_LANCZOS4) if im.shape[:2] != (h, w) else im

def bg_mask(panel, pose):
    diff = np.abs(panel.astype(int) - pose.astype(int)).max(axis=2)
    changed = (diff > 18).astype(np.uint8) * 255
    dil = cv2.dilate(changed, np.ones((11, 11), np.uint8))
    return dil == 0

def mad(panel, pose, mask):
    d = np.abs(panel.astype(float) - pose.astype(float)).mean(axis=2)
    return float(d[mask].mean())

for beat, pf in [("b07", "panels/ink/poses/b07_p1.png"), ("b07", "panels/ink/poses/b07_p2.png"),
                 ("b07", "panels/ink/poses/b07_p3.png"), ("b03", "panels/ink/poses/b03_p1.png")]:
    panel = load(SB / f"panels/ink/{beat}.png")
    pose = load(SB / pf)
    ga = cv2.cvtColor(panel, cv2.COLOR_BGR2GRAY)
    gb = cv2.cvtColor(pose, cv2.COLOR_BGR2GRAY)
    orb = cv2.ORB_create(nfeatures=6000)
    kpa, da = orb.detectAndCompute(ga, None)
    kpb, db = orb.detectAndCompute(gb, None)
    m = cv2.BFMatcher(cv2.NORM_HAMMING, crossCheck=True).match(db, da)
    m = sorted(m, key=lambda x: x.distance)[:900]
    m = [x for x in m if x.distance <= 72]
    src = np.float32([kpb[x.queryIdx].pt for x in m]).reshape(-1, 1, 2)  # pose
    dst = np.float32([kpa[x.trainIdx].pt for x in m]).reshape(-1, 1, 2)  # panel
    diff = np.abs(panel.astype(int) - pose.astype(int)).max(axis=2)
    changed = cv2.dilate(((diff > 18).astype(np.uint8) * 255), np.ones((9, 9), np.uint8)) > 0
    keep = np.array([not changed[int(round(p[0][1])), int(round(p[0][0]))] for p in dst])
    print(pf, "matches", len(m), "unchanged-filtered", int(keep.sum()))
    s, d = (src[keep], dst[keep]) if keep.sum() >= 30 else (src, dst)
    H, inl = cv2.findHomography(s, d, cv2.RANSAC, 3.0)
    if H is None:
        print("  H None"); continue
    inl = inl.ravel().astype(bool)
    proj = cv2.perspectiveTransform(s, H)
    res = float(np.linalg.norm((proj - d).reshape(-1, 2), axis=1)[inl].mean()) if inl.any() else -1
    corners = np.float32([[[0, 0]], [[1920, 0]], [[1920, 1080]], [[0, 1080]]])
    pc = cv2.perspectiveTransform(corners, H).reshape(-1, 2)
    oc = corners.reshape(-1, 2)
    maxdisp = float(np.linalg.norm(pc - oc, axis=1).max())
    print("  H=" , np.round(H / H[2, 2], 5).tolist(), "inliers", int(inl.sum()), "resid_px", round(res, 2), "max_corner_disp", round(maxdisp, 1))
    aligned = cv2.warpPerspective(pose, H, (1920, 1080), flags=cv2.INTER_LINEAR, borderMode=cv2.BORDER_REPLICATE)
    mask = bg_mask(panel, aligned)
    print("  bg_frac", round(float(mask.mean()), 3), "MAD before/after on aligned-bg:", round(mad(panel, pose, mask), 3), "->", round(mad(panel, aligned, mask), 3))
