import cv2, numpy as np, pathlib, json
root = pathlib.Path("C:/Users/tukum/Downloads/motion-bits/productions/tuong-gioi-storyboard")
outdir = root / "runs/_tmp/tgink-s04"
outdir.mkdir(parents=True, exist_ok=True)
for beat in ["b09c", "b10"]:
    p = root / f"panels/ink/{beat}.png"
    im = cv2.imread(str(p))
    h, w = im.shape[:2]
    print(beat, w, h, "ratio", round(w/h,4))
    # black bars check: row means
    gray = cv2.cvtColor(im, cv2.COLOR_BGR2GRAY)
    row_mean = gray.mean(axis=1)
    black_rows_top = int(np.sum(row_mean[:80] < 10))
    black_rows_bottom = int(np.sum(row_mean[-80:] < 10))
    print(" black-ish rows top80", black_rows_top, "bottom80", black_rows_bottom)
    print(" top5 rowmeans", [round(float(x),1) for x in row_mean[:5]], "bottom5", [round(float(x),1) for x in row_mean[-5:]])
    # grid
    out = im.copy()
    for i in range(21):
        x = int(i*w/20); cv2.line(out,(x,0),(x,h),(0,0,255),1)
        cv2.putText(out,str(i*5),(x+2,18),cv2.FONT_HERSHEY_SIMPLEX,0.45,(0,0,255),1)
    for j in range(11):
        y = int(j*h/10); cv2.line(out,(0,y),(w,y),(255,0,0),1)
        cv2.putText(out,str(j*10),(2,y+14),cv2.FONT_HERSHEY_SIMPLEX,0.45,(255,0,0),1)
    cv2.imwrite(str(outdir/f"{beat}_grid.png"), out)
    # teal/green clusters
    b,g,r = [c.astype(int) for c in cv2.split(im)]
    mask = ((g>r+25)&(g>b+10)&(g>90)).astype(np.uint8)*255
    n,lab,stats,cents = cv2.connectedComponentsWithStats(mask,8)
    print(" teal clusters >=20px:")
    items=[]
    for i in range(1,n):
        if stats[i,4] >= 20:
            items.append((int(stats[i,4]), round(float(cents[i][0]/w),3), round(float(cents[i][1]/h),3), int(stats[i,0]),int(stats[i,1]),int(stats[i,2]),int(stats[i,3])))
    for it in sorted(items, reverse=True)[:40]:
        print("  ", it)
    # bright warm clusters (gold/light) for b10 and b09c
    # warm: r>g>b and bright
    mask2 = ((r>g+20)&(g>b+5)&(r>140)).astype(np.uint8)*255
    n2,lab2,stats2,cents2 = cv2.connectedComponentsWithStats(mask2,8)
    print(" warm clusters >=50px (top):")
    items2=[]
    for i in range(1,n2):
        if stats2[i,4] >= 50:
            items2.append((int(stats2[i,4]), round(float(cents2[i][0]/w),3), round(float(cents2[i][1]/h),3), int(stats2[i,2]),int(stats2[i,3])))
    for it in sorted(items2, reverse=True)[:30]:
        print("  ", it)
    # overall channel means in quadrants for later
    print(" mean BGR", [round(float(x),1) for x in im.reshape(-1,3).mean(axis=0)])
print("done grids to", outdir)
