import cv2, numpy as np
SB="C:/Users/tukum/Downloads/motion-bits/productions/tuong-gioi-storyboard"
im=cv2.imread(f"{SB}/panels/ink/b09b.png"); h,w=im.shape[:2]
b,g,r=[c.astype(int) for c in cv2.split(im)]
mask=((g>r+30)&(g>b+15)&(g>110)).astype(np.uint8)*255
n,lab,stats,cents=cv2.connectedComponentsWithStats(mask,8)
rows=[]
for i in range(1,n):
    if 8<=stats[i,4]<=400:
        rows.append((round(float(cents[i][0]/w),3),round(float(cents[i][1]/h),3),int(stats[i,4])))
rows.sort(key=lambda c:-c[2])
print(rows[:30])
# crops around suspected dragon eyes to check coordinates: save enlarged crops
for name,(x,y) in {"eye_topR":(0.825,0.125),"eye_midR":(0.885,0.355),"eye_wave":(0.66,0.72),"eye_botR":(0.85,0.715)}.items():
    cx,cy=int(x*w),int(y*h); s=90
    crop=im[max(0,cy-s):cy+s,max(0,cx-s):cx+s]
    crop=cv2.resize(crop,None,fx=3,fy=3,interpolation=cv2.INTER_NEAREST)
    cv2.imwrite(f"{SB}/runs/_tmp/tgink-s03/{name}.png",crop)
print("saved crops")
