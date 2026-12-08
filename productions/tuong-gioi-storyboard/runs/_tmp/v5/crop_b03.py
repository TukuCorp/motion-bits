import cv2
for k in ("k1", "k2", "k5"):
    im = cv2.imread(f"runs/ink/shots/b03.v5_{k}.png")
    crop = im[120:420, 560:880]
    crop = cv2.resize(crop, (crop.shape[1] * 2, crop.shape[0] * 2), interpolation=cv2.INTER_NEAREST)
    cv2.imwrite(f"runs/_tmp/v5/b03_{k}_face.png", crop)
    print(k, crop.shape)
