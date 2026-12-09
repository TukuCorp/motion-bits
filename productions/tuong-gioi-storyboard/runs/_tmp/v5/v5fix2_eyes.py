import cv2, numpy as np, os
base = r"C:\Users\tukum\Downloads\motion-bits\productions\tuong-gioi-storyboard"
for name in ("panels/ink/poses/b06_p1.png", "panels/ink/poses/b06_p1b.png", "panels/ink/b06.png"):
    im = cv2.imread(os.path.join(base, name))
    h, w = im.shape[:2]
    b, g, r = cv2.split(im.astype(int))
    teal = ((g > 120) & (g - r > 40) & (g - b > 10)).astype(np.uint8) * 255
    n, lab, stats, cent = cv2.connectedComponentsWithStats(teal, 8)
    comps = []
    for i in range(1, n):
        if stats[i, cv2.CC_STAT_AREA] >= 30:
            comps.append((stats[i, cv2.CC_STAT_AREA], round(float(cent[i][0]/w),3), round(float(cent[i][1]/h),3), stats[i].tolist()))
    comps.sort(reverse=True)
    print(name, "size", w, h)
    for c in comps[:10]:
        print("  area", c[0], "centroid", c[1], c[2], "bbox", c[3])
# clip last frame
cap = cv2.VideoCapture(os.path.join(base, "runs/ink/flow/f35_t1.mp4"))
cap.set(cv2.CAP_PROP_POS_FRAMES, 90)
ok, fr = cap.read(); cap.release()
if ok:
    cv2.imwrite(os.path.join(base, "runs/_tmp/v5/f35_frame90.png"), fr)
    h, w = fr.shape[:2]
    b, g, r = cv2.split(fr.astype(int))
    teal = ((g > 120) & (g - r > 40)).astype(np.uint8) * 255
    n, lab, stats, cent = cv2.connectedComponentsWithStats(teal, 8)
    comps = [(stats[i, cv2.CC_STAT_AREA], round(float(cent[i][0]/w),3), round(float(cent[i][1]/h),3)) for i in range(1,n) if stats[i, cv2.CC_STAT_AREA] >= 15]
    print("f35 frame90", sorted(comps, reverse=True)[:10])
