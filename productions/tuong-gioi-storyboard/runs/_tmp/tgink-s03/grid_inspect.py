import cv2, numpy as np, os, json
SB="C:/Users/tukum/Downloads/motion-bits/productions/tuong-gioi-storyboard"
outdir=os.path.join(SB,"runs/_tmp/tgink-s03")
for beat in ["b08","b09a","b09b"]:
    path=os.path.join(SB,f"panels/ink/{beat}.png")
    im=cv2.imread(path); h,w=im.shape[:2]
    print(f"== {beat} {w}x{h} ar={w/h:.3f}")
    # black rows: mean <5
    gray=cv2.cvtColor(im,cv2.COLOR_BGR2GRAY)
    rowmean=gray.mean(axis=1)
    black=np.where(rowmean<8)[0]
    if len(black):
        # runs
        runs=[]; s=black[0]; p=black[0]
        for y in black[1:]:
            if y>p+1: runs.append((int(s),int(p))); s=y
            p=y
        runs.append((int(s),int(p)))
        print(" black row runs (y_px, frac):", [(a,b,round(a/h,3),round(b/h,3)) for a,b in runs if b-a>3])
    else:
        print(" no black rows")
    # grid
    out=im.copy()
    for i in range(21):
        x=int(i*w/20); cv2.line(out,(x,0),(x,h),(0,0,255),1)
        cv2.putText(out,str(i*5),(x+2,18),cv2.FONT_HERSHEY_SIMPLEX,0.45,(0,0,255),1)
    for j in range(11):
        y=int(j*h/10); cv2.line(out,(0,y),(w,y),(255,0,0),1)
        cv2.putText(out,str(j*10),(2,y+14),cv2.FONT_HERSHEY_SIMPLEX,0.45,(255,0,0),1)
    cv2.imwrite(os.path.join(outdir,f"{beat}_grid.png"),out)
    # green clusters (teal)
    b,g,r=[c.astype(int) for c in cv2.split(im)]
    mask=((g>r+25)&(g>b+10)&(g>90)).astype(np.uint8)*255
    n,lab,stats,cents=cv2.connectedComponentsWithStats(mask,8)
    clusters=[]
    for i in range(1,n):
        if stats[i,4]>=20:
            clusters.append((round(float(cents[i][0]/w),3),round(float(cents[i][1]/h),3),int(stats[i,4]),round(float(cents[i][0]/w),3)))
    clusters.sort(key=lambda c:-c[2])
    print(" green clusters top:", clusters[:15])
    # red clusters
    maskr=((r>g+30)&(r>b+20)&(r>100)).astype(np.uint8)*255
    n,lab,stats,cents=cv2.connectedComponentsWithStats(maskr,8)
    rc=[]
    for i in range(1,n):
        if stats[i,4]>=50:
            rc.append((round(float(cents[i][0]/w),3),round(float(cents[i][1]/h),3),int(stats[i,4])))
    rc.sort(key=lambda c:-c[2])
    print(" red clusters top:", rc[:10])
    # overall mean colours per quadrant maybe
    print(" mean BGR", im.mean(axis=(0,1)).round(1))
print("done")
