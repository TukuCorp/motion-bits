import cv2, numpy as np, sys, time
sys.path.insert(0,"runs/ink/tools")
from build_anim import register_pose
from build_shot import feather

def load(p,w=960,h=540):
    return cv2.resize(cv2.imread(p),(w,h),interpolation=cv2.INTER_LANCZOS4)

def subject_mask(a,b):
    diff=np.abs(a.astype(int)-b.astype(int)).max(axis=2)
    m=(diff>32).astype(np.uint8)*255
    m=cv2.morphologyEx(m,cv2.MORPH_OPEN,np.ones((5,5),np.uint8))
    m=cv2.morphologyEx(m,cv2.MORPH_CLOSE,np.ones((15,15),np.uint8))
    n,lab,stats,_=cv2.connectedComponentsWithStats(m,8)
    keep=np.zeros_like(m)
    for i in range(1,n):
        if stats[i,cv2.CC_STAT_AREA]>=600:
            keep[lab==i]=255
    print("components kept", int((keep>0).sum()), "raw>32", int((diff>32).sum()))
    dil=cv2.dilate(keep,cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(41,41)))
    return feather(dil,18), keep

def flow(a,b,kind):
    ga=cv2.cvtColor(a,cv2.COLOR_BGR2GRAY); gb=cv2.cvtColor(b,cv2.COLOR_BGR2GRAY)
    if kind=="dis":
        dis=cv2.DISOpticalFlow_create(cv2.DISOPTICAL_FLOW_PRESET_MEDIUM)
        try:
            dis.setFinestScale(2); dis.setUseVariationalRefinement(True)
        except Exception as e: print(e)
        return dis.calc(ga,gb,None)
    return cv2.calcOpticalFlowFarneback(ga,gb,None,0.5,4,21,5,7,1.5,0)

def morph(a,b,w,mask,kind):
    fab=flow(a,b,kind); fba=flow(b,a,kind)
    hh,ww=a.shape[:2]
    xx,yy=np.meshgrid(np.arange(ww,dtype=np.float32),np.arange(hh,dtype=np.float32))
    aw=cv2.remap(a,(xx-w*fab[:,:,0]).astype(np.float32),(yy-w*fab[:,:,1]).astype(np.float32),cv2.INTER_LINEAR,borderMode=cv2.BORDER_REPLICATE)
    bw=cv2.remap(b,(xx+(1-w)*fba[:,:,0]).astype(np.float32),(yy+(1-w)*fba[:,:,1]).astype(np.float32),cv2.INTER_LINEAR,borderMode=cv2.BORDER_REPLICATE)
    blended=aw.astype(np.float32)*(1-w)+bw.astype(np.float32)*w
    out=a.astype(np.float32)*(1-mask[:,:,None])+blended*mask[:,:,None]
    return np.clip(out,0,255).astype(np.uint8)

panel=load("panels/ink/b03.png"); p1raw=load("panels/ink/poses/b03_p1.png")
p1,_=register_pose(panel,p1raw,label="proto2")
mask,keep=subject_mask(panel,p1)
print("mask mean",float(mask.mean()))
cv2.imwrite("runs/_tmp/v5/tween_proto2_mask.png",keep)
outs={}
for kind in ("dis","farneback"):
    t=time.time(); outs[kind]=morph(panel,p1,0.5,mask,kind); print(kind, round(time.time()-t,1),"s")
cf=np.clip(panel.astype(np.float32)*.5+p1.astype(np.float32)*.5,0,255).astype(np.uint8)
# full strip + linh crop enlargements
full=np.hstack([panel,outs["dis"],outs["farneback"],cf,p1])
cv2.imwrite("runs/_tmp/v5/tween_proto2_full.png",full)
x0,y0,x1,y1=int(.18*960),int(.03*540),int(.48*960),int(.72*540)
crop=np.hstack([cv2.resize(im[y0:y1,x0:x1],(576,744),interpolation=cv2.INTER_NEAREST) for im in (panel,outs["dis"],outs["farneback"],cf,p1)])
cv2.imwrite("runs/_tmp/v5/tween_proto2_crop.png",crop)
print("wrote")
