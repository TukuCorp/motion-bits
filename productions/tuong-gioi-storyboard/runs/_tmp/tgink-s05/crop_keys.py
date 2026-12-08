import cv2, sys
for beat in sys.argv[1:]:
    for k in [1,3,5]:
        im = cv2.imread(f"runs/ink/shots/{beat}_k{k}.png")
        h,w = im.shape[:2]
        # centre crop around iris/tear (b11) or shell (b12 generic centre-lower)
        x0,y0,x1,y1 = int(w*0.32), int(h*0.28), int(w*0.68), int(h*0.95)
        crop = im[y0:y1, x0:x1]
        cv2.imwrite(f"runs/_tmp/tgink-s05/{beat}_k{k}_crop.png", crop)
        print(beat,k,crop.shape)
