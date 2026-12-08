import cv2
SB="C:/Users/tukum/Downloads/motion-bits/productions/tuong-gioi-storyboard"
for k in ["k2","k5"]:
    im=cv2.imread(f"{SB}/runs/ink/shots/b09b_{k}.png"); h,w=im.shape[:2]
    for name,(x,y) in {"son":(0.26,0.50),"thuy":(0.75,0.27),"dragR":(0.84,0.72)}.items():
        cx,cy=int(x*w),int(y*h); s=130
        crop=im[max(0,cy-s):cy+s,max(0,cx-s):cx+s]
        cv2.imwrite(f"{SB}/runs/_tmp/tgink-s03/b09b_{k}_{name}.png",crop)
        print(k,name,crop.shape)
