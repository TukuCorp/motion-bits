import cv2, numpy as np, os, json
SB="C:/Users/tukum/Downloads/motion-bits/productions/tuong-gioi-storyboard"
for beat in ["b09a","b09b"]:
    im=cv2.imread(os.path.join(SB,f"panels/ink/{beat}.png")); h,w=im.shape[:2]
    print(f"== {beat} {w}x{h}")
    gray=cv2.cvtColor(im,cv2.COLOR_BGR2GRAY); rows=gray.mean(axis=1)
    content=np.where(rows>=8)[0]
    print(" content rows", int(content.min()), int(content.max())+1)
    b,g,r=[c.astype(int) for c in cv2.split(im)]
    mask=((g>r+25)&(g>b+10)&(g>90)).astype(np.uint8)*255
    n,lab,stats,cents=cv2.connectedComponentsWithStats(mask,8)
    cl=[]
    for i in range(1,n):
        if stats[i,4]>=8:
            cl.append((round(float(cents[i][0]/w),3),round(float(cents[i][1]/h),3),int(stats[i,4])))
    cl.sort(key=lambda c:-c[2])
    print(" teal clusters top20 (x,y,px):", cl[:20])
    maskr=((r>g+30)&(r>b+20)&(r>90)).astype(np.uint8)*255
    n,lab,stats,cents=cv2.connectedComponentsWithStats(maskr,8)
    rc=[]
    for i in range(1,n):
        if stats[i,4]>=30:
            rc.append((round(float(cents[i][0]/w),3),round(float(cents[i][1]/h),3),int(stats[i,4])))
    rc.sort(key=lambda c:-c[2])
    print(" red clusters top10:", rc[:10])
# crop geometry b09a
im=cv2.imread(os.path.join(SB,"panels/ink/b09a.png")); h,w=im.shape[:2]
rows=cv2.cvtColor(im,cv2.COLOR_BGR2GRAY).mean(axis=1); content=np.where(rows>=8)[0]
y0,y1=int(content.min()),int(content.max())+1; ch=y1-y0; cw=int(round(ch*16/9)); x0=(w-cw)//2
print(f"b09a crop x0={x0} x1={x0+cw} y0={y0} y1={y1} cw={cw} ch={ch}")
def tx(x): return round((x*w-x0)/cw,4)
def ty(y): return round((y*h-y0)/ch,4)
print(" demon head candidates transform tx/ty for (0.395,0.205)", tx(0.395), ty(0.205))
