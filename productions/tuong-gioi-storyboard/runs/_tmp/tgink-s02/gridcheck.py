import cv2, numpy as np, os
os.makedirs("runs/_tmp/tgink-s02", exist_ok=True)
for beat in ["b04","b05","b07"]:
    im = cv2.imread(f"panels/ink/{beat}.png"); h,w = im.shape[:2]; out = im.copy()
    for i in range(21):
        x=int(i*w/20); cv2.line(out,(x,0),(x,h),(0,0,255),1)
        cv2.putText(out,str(i*5),(x+2,18),cv2.FONT_HERSHEY_SIMPLEX,0.45,(0,0,255),1)
    for j in range(11):
        y=int(j*h/10); cv2.line(out,(0,y),(w,y),(255,0,0),1)
        cv2.putText(out,str(j*10),(2,y+14),cv2.FONT_HERSHEY_SIMPLEX,0.45,(255,0,0),1)
    cv2.imwrite(f"runs/_tmp/tgink-s02/{beat}_grid.png", out)
    b,g,r=[c.astype(int) for c in cv2.split(im)]
    mask=((g>r+25)&(g>b+10)&(g>90)).astype(np.uint8)*255
    n,lab,stats,cents=cv2.connectedComponentsWithStats(mask,8)
    print(beat, im.shape)
    rows=[]
    for i in range(1,n):
        if stats[i,4]>=20:
            rows.append((int(stats[i,4]), round(float(cents[i][0]/w),3), round(float(cents[i][1]/h),3), [int(v) for v in stats[i][:4]]))
    rows.sort(reverse=True)
    for row in rows[:14]: print(" teal", row)
print("done")
