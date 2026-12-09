import cv2, numpy as np, sys
for v in sys.argv[1:]:
    cap=cv2.VideoCapture(v); prev=None; diffs=[]
    while True:
        ok,f=cap.read()
        if not ok: break
        h=int(480*f.shape[0]/f.shape[1])
        g=cv2.cvtColor(cv2.resize(f,(480,h)),cv2.COLOR_BGR2GRAY)
        if prev is not None: diffs.append(float(np.abs(g.astype(int)-prev).mean()))
        prev=g
    cap.release()
    d=np.array(diffs)
    idx=np.argsort(d)[-8:][::-1]
    print(v, "median", round(float(np.median(d)),3))
    for i in idx: print(" step frame", int(i), "->", int(i+1), round(float(d[i]),3))
