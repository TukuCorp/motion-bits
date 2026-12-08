import cv2, numpy as np, os
os.makedirs("runs/_tmp/tgink-s01", exist_ok=True)
for b in ["b01","b02","b03"]:
    im = cv2.imread(f"panels/ink/{b}.png"); h,w = im.shape[:2]; out = im.copy()
    for i in range(21):
        x=int(i*w/20); cv2.line(out,(x,0),(x,h),(0,0,255),1); cv2.putText(out,str(i*5),(x+2,18),cv2.FONT_HERSHEY_SIMPLEX,0.45,(0,0,255),1)
    for j in range(11):
        y=int(j*h/10); cv2.line(out,(0,y),(w,y),(255,0,0),1); cv2.putText(out,str(j*10),(2,y+14),cv2.FONT_HERSHEY_SIMPLEX,0.45,(255,0,0),1)
    cv2.imwrite(f"runs/_tmp/tgink-s01/{b}_grid.png", out)
    # green-dominant clusters
    bb,gg,rr = [c.astype(int) for c in cv2.split(im)]
    mask = ((gg>rr+25)&(gg>bb+10)&(gg>90)).astype(np.uint8)*255
    n,lab,stats,cents = cv2.connectedComponentsWithStats(mask,8)
    print(b, "green clusters >=8px:")
    for i in range(1,n):
        if stats[i,4]>=8:
            print(f"  {cents[i][0]/w:.3f} {cents[i][1]/h:.3f} size={int(stats[i,4])} bbox={list(stats[i,:4])}")
    # purple clusters for b01 (r and b high, g low)
    mask2 = ((rr>gg+20)&(bb>gg+10)&(rr>70)).astype(np.uint8)*255
    n,lab,stats,cents = cv2.connectedComponentsWithStats(mask2,8)
    print(b, "purple-ish clusters >=200px top:")
    items=[]
    for i in range(1,n):
        if stats[i,4]>=200: items.append((int(stats[i,4]), round(float(cents[i][0]/w),3), round(float(cents[i][1]/h),3), list(stats[i,:4])))
    for it in sorted(items, reverse=True)[:15]: print(" ",it)
    # black border check: rows/cols mean near 0
    gray=cv2.cvtColor(im,cv2.COLOR_BGR2GRAY)
    print(b, "top row mean", round(float(gray[0].mean()),1), "bottom", round(float(gray[-1].mean()),1), "left", round(float(gray[:,0].mean()),1), "right", round(float(gray[:,-1].mean()),1))
print("done")
