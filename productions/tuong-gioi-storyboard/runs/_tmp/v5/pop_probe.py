import cv2, numpy as np, sys
def diffs(v):
    cap=cv2.VideoCapture(v); prev=None; out=[]
    while True:
        ok,f=cap.read()
        if not ok: break
        h=int(480*f.shape[0]/f.shape[1])
        g=cv2.cvtColor(cv2.resize(f,(480,h)),cv2.COLOR_BGR2GRAY)
        if prev is not None:
            d=float(np.abs(g.astype(int)-prev).mean())
            if d<=40: out.append(round(d,4))
        prev=g
    cap.release(); return out
for v in sys.argv[1:]:
    d=np.array(diffs(v))
    med=float(np.median(d)); mx=float(d.max())
    print(v, "n",len(d),"median",round(med,4),"max",round(mx,4),"pop_max/med",round(mx/med,2) if med else "med0")
    print(" top10", sorted([round(x,3) for x in d], reverse=True)[:10])
    print(" p90",round(float(np.percentile(d,90)),4),"p75",round(float(np.percentile(d,75)),4))
