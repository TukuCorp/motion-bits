"""Residual (non-camera) motion per video: flow minus best-fit similarity transform.
Usage: python motion.py <video> [start] [dur]"""
import sys, cv2, numpy as np
v=sys.argv[1]; st=float(sys.argv[2]) if len(sys.argv)>2 else 0; du=float(sys.argv[3]) if len(sys.argv)>3 else 1e9
cap=cv2.VideoCapture(v); fps=cap.get(5); cap.set(cv2.CAP_PROP_POS_MSEC, st*1000)
step=max(1,round(fps/8)); prev=None; i=0; rows=[]
while True:
    ok,f=cap.read()
    if not ok: break
    t=st+i/fps; i+=1
    if t>st+du: break
    if (i-1)%step: continue
    g=cv2.cvtColor(cv2.resize(f,(480,int(480*f.shape[0]/f.shape[1]))),cv2.COLOR_BGR2GRAY)
    if prev is not None:
        if np.abs(g.astype(int)-prev).mean()>40: prev=g; continue   # hard cut
        fl=cv2.calcOpticalFlowFarneback(prev,g,None,0.5,3,15,3,5,1.2,0)
        h,w=g.shape; ys,xs=np.mgrid[8:h:16,8:w:16]
        p0=np.stack([xs.ravel(),ys.ravel()],1).astype(np.float32); d=fl[ys.ravel(),xs.ravel()]
        M,_=cv2.estimateAffinePartial2D(p0,p0+d,method=cv2.RANSAC,ransacReprojThreshold=1.0)
        cam=np.linalg.norm(d.mean(0)) if M is None else np.linalg.norm((p0@M[:,:2].T+M[:,2])-p0,axis=1).mean()
        res=d if M is None else (p0+d)-(p0@M[:,:2].T+M[:,2])
        r=np.linalg.norm(res,axis=1)
        rows.append((t,cam,(r>1.0).mean()))
    prev=g
a=np.array(rows)
for s in range(int(a[0,0]),int(a[-1,0])+1):
    m=a[(a[:,0]>=s)&(a[:,0]<s+1)]
    if len(m): print(f"{s:4d}s cam={m[:,1].mean():5.2f}px  moving={100*m[:,2].mean():5.1f}%")
print(f"OVERALL cam={a[:,1].mean():.2f}px/step  moving-pixels median={100*np.median(a[:,2]):.1f}%  p75={100*np.percentile(a[:,2],75):.1f}%")
