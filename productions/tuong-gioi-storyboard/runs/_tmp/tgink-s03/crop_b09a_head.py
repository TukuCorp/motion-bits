import cv2
SB="C:/Users/tukum/Downloads/motion-bits/productions/tuong-gioi-storyboard"
im=cv2.imread(f"{SB}/panels/ink/b09a.png"); h,w=im.shape[:2]
for name,(x,y) in {"demon_head":(0.40,0.21),"hero_face":(0.60,0.32)}.items():
    cx,cy=int(x*w),int(y*h); s=110
    crop=im[max(0,cy-s):cy+s,max(0,cx-s):cx+s]
    crop=cv2.resize(crop,None,fx=3,fy=3,interpolation=cv2.INTER_NEAREST)
    cv2.imwrite(f"{SB}/runs/_tmp/tgink-s03/{name}.png",crop)
    print(name, crop.shape)
