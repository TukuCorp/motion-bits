import pathlib, cv2, numpy as np
root = pathlib.Path("C:/Users/tukum/Downloads/motion-bits")
frames = root / "productions/tuong-gioi-storyboard/v10/pilot/frames"
for name in ("b04_turtles.png", "b04_fog.png", "b04_linh.png"):
    im = cv2.imdecode(np.fromfile(str(frames / name), dtype=np.uint8), cv2.IMREAD_UNCHANGED)
    a = im[:, :, 3]
    print(name, im.shape, "alpha min/max", int(a.min()), int(a.max()),
          "transparent<10 frac", round(float((a < 10).mean()), 3),
          "border max top/bottom/left/right",
          int(a[0].max()), int(a[-1].max()), int(a[:, 0].max()), int(a[:, -1].max()),
          "border mean", round(float(a[0].mean()),1), round(float(a[-1].mean()),1),
          round(float(a[:,0].mean()),1), round(float(a[:,-1].mean()),1))
    mask = (a > 10).astype(np.uint8)
    n, lab, stats, _ = cv2.connectedComponentsWithStats(mask, 8)
    order = np.argsort(-stats[1:, cv2.CC_STAT_AREA]) + 1
    for i in order[:4]:
        print("  comp area", int(stats[i, cv2.CC_STAT_AREA]), "bbox x,y,w,h", [int(stats[i,k]) for k in range(4)])
