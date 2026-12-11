import pathlib, cv2, numpy as np
root = pathlib.Path("C:/Users/tukum/Downloads/motion-bits")
frames = root / "productions/tuong-gioi-storyboard/v11/pilot/frames"
lane = root / "productions/tuong-gioi-storyboard/v11/pilot/lanes/v11pnb3"
# Linh regions estimated from grid aids (x0,y0,x1,y1 px at 1920x1080)
regions = {
    "b11_start": (380, 600, 700, 1020),
    "b11_end": (520, 600, 850, 1020),
    "b07_start": (400, 400, 850, 1030),
    "b07_end": (320, 400, 700, 950),
}
for nm, (x0, y0, x1, y1) in regions.items():
    im = cv2.imdecode(np.fromfile(str(frames / f"{nm}.png"), dtype=np.uint8), cv2.IMREAD_COLOR)
    crop = im[y0:y1, x0:x1]
    crop = cv2.resize(crop, None, fx=2, fy=2, interpolation=cv2.INTER_NEAREST)
    cv2.imwrite(str(lane / f"crop_{nm}_linh.png"), crop)
    print(nm, crop.shape)
