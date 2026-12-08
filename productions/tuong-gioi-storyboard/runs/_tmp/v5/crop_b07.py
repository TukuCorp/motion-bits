import cv2
for k in ("k1", "k2", "k3", "k4", "k5"):
    im = cv2.imread(f"runs/ink/shots/b07.v5_{k}.png")
    crop = im[380:760, 380:900]
    crop = cv2.resize(crop, (crop.shape[1] * 2, crop.shape[0] * 2), interpolation=cv2.INTER_NEAREST)
    cv2.imwrite(f"runs/_tmp/v5/b07_{k}_linhwheel.png", crop)
    print(k, crop.shape)
