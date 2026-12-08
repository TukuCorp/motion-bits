import cv2, pathlib
root = pathlib.Path("C:/Users/tukum/Downloads/motion-bits/productions/tuong-gioi-storyboard")
for src, box, name in [
    ("runs/ink/shots/b09c_k5.png", (0.08, 0.36, 0.24, 0.60), "b09c_k5_turtlehead.png"),
    ("runs/ink/shots/b09c_k5.png", (0.50, 0.65, 0.59, 0.82), "b09c_k5_shell.png"),
    ("runs/ink/shots/b09c_k1.png", (0.50, 0.65, 0.59, 0.82), "b09c_k1_shell.png"),
]:
    im = cv2.imread(str(root / src))
    h, w = im.shape[:2]
    x0, y0, x1, y1 = int(box[0]*w), int(box[1]*h), int(box[2]*w), int(box[3]*h)
    crop = im[y0:y1, x0:x1]
    crop = cv2.resize(crop, (crop.shape[1]*2, crop.shape[0]*2), interpolation=cv2.INTER_CUBIC)
    cv2.imwrite(str(root / f"runs/_tmp/tgink-s04/{name}"), crop)
    print("wrote", name, crop.shape, "box", box)
