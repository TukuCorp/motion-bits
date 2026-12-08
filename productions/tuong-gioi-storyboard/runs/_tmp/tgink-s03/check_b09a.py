import cv2
SB="C:/Users/tukum/Downloads/motion-bits/productions/tuong-gioi-storyboard"
for k in ["k2","k5"]:
    im=cv2.imread(f"{SB}/runs/ink/shots/b09a_{k}.png"); h,w=im.shape[:2]
    for name,(x,y) in {"demon":(0.32,0.18),"hero":(0.58,0.28)}.items():
        cx,cy=int(x*w),int(y*h); s=130
        crop=im[max(0,cy-s):cy+s,max(0,cx-s):cx+s]
        cv2.imwrite(f"{SB}/runs/_tmp/tgink-s03/b09a_{k}_{name}.png",crop)
        print(k,name,crop.shape)
