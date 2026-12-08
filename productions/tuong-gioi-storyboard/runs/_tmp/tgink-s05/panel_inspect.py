import cv2, os, json
import numpy as np
os.makedirs("runs/_tmp/tgink-s05", exist_ok=True)
for beat in ["b11","b12"]:
    im = cv2.imread(f"panels/ink/{beat}.png")
    h,w = im.shape[:2]
    print(beat, w, h, "aspect", round(w/h,3))
    # black rows top/bottom: mean per row
    gray = cv2.cvtColor(im, cv2.COLOR_BGR2GRAY)
    rowmean = gray.mean(axis=1)
    # find first/last row with mean > 12
    idx = np.where(rowmean > 12)[0]
    if len(idx):
        print(" content rows", int(idx[0]), int(idx[-1]), "top_frac", round(float(idx[0]/h),3), "bottom_frac", round(float(idx[-1]/h),3), "content_h", int(idx[-1]-idx[0]+1))
    colmean = gray.mean(axis=0)
    idxc = np.where(colmean > 12)[0]
    if len(idxc):
        print(" content cols", int(idxc[0]), int(idxc[-1]))
    # grid overlay
    out = im.copy()
    for i in range(21):
        x=int(i*w/20); cv2.line(out,(x,0),(x,h),(0,0,255),1)
        cv2.putText(out,str(i*5),(x+2,18),cv2.FONT_HERSHEY_SIMPLEX,0.45,(0,0,255),1)
    for j in range(11):
        y=int(j*h/10); cv2.line(out,(0,y),(w,y),(255,0,0),1)
        cv2.putText(out,str(j*10),(2,y+14),cv2.FONT_HERSHEY_SIMPLEX,0.45,(255,0,0),1)
    cv2.imwrite(f"runs/_tmp/tgink-s05/{beat}_grid.png", out)
    # teal clusters
    b,g,r = [c.astype(int) for c in cv2.split(im)]
    mask = ((g>r+25)&(g>b+10)&(g>90)).astype(np.uint8)*255
    n,lab,stats,cents = cv2.connectedComponentsWithStats(mask,8)
    print(" teal clusters >=20px:")
    for i in range(1,n):
        if stats[i,4]>=20:
            print("  ", round(float(cents[i][0]/w),3), round(float(cents[i][1]/h),3), int(stats[i,4]), "bbox", stats[i,:4].tolist())
    # mean color sampling grid 10x5 brightness
    small = cv2.resize(gray,(10,5))
    print(" brightness 10x5:\n", small)
print("done")
