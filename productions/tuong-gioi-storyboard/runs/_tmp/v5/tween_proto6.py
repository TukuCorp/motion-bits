import cv2, numpy as np, sys
sys.path.insert(0,"runs/ink/tools")
from build_anim import tween_subject_mask
def load(p,w=960,h=540):
    return cv2.resize(cv2.imread(p),(w,h),interpolation=cv2.INTER_LANCZOS4)
def far_smooth(a,b):
    ga=cv2.cvtColor(a,cv2.COLOR_BGR2GRAY); gb=cv2.cvtColor(b,cv2.COLOR_BGR2GRAY)
    f=cv2.calcOpticalFlowFarneback(ga,gb,None,0.5,4,21,5,7,1.5,0)
    return cv2.GaussianBlur(f,(0,0),6)
def morph(a,b,w,mask,fab):
    hh,ww=a.shape[:2]
    xx,yy=np.meshgrid(np.arange(ww,dtype=np.float32),np.arange(hh,dtype=np.float32))
    if w<0.5:
        warped=cv2.remap(a,(xx-w*fab[:,:,0]).astype(np.float32),(yy-w*fab[:,:,1]).astype(np.float32),cv2.INTER_LINEAR,borderMode=cv2.BORDER_REPLICATE)
    else:
        warped=cv2.remap(b,(xx+(1-w)*fab[:,:,0]).astype(np.float32),(yy+(1-w)*fab[:,:,1]).astype(np.float32),cv2.INTER_LINEAR,borderMode=cv2.BORDER_REPLICATE)
    base=a.astype(np.float32)*(1-w)+b.astype(np.float32)*w
    out=base*(1-mask[:,:,None])+warped.astype(np.float32)*mask[:,:,None]
    return np.clip(out,0,255).astype(np.uint8)
# b03 panel->p1
panel=load("panels/ink/b03.png"); p1=load("panels/ink/poses/b03_p1.png")
m=tween_subject_mask(panel,p1); f=far_smooth(panel,p1)
frames=[morph(panel,p1,w,m,f) for w in (0.25,0.5,0.75)]
x0,y0,x1,y1=int(.18*960),int(.03*540),int(.48*960),int(.72*540)
cv2.imwrite("runs/_tmp/v5/proto6_b03rise.png",np.hstack([cv2.resize(im[y0:y1,x0:x1],(480,620)) for im in (panel,*frames,p1)]))
print("b03 rise done")
# b07 p2->p3 chain
p2=load("panels/ink/poses/b07_p2.png"); p3=load("panels/ink/poses/b07_p3.png")
m2=tween_subject_mask(p2,p3); f2=far_smooth(p2,p3); print("b07 mask",float(m2.mean()))
frames2=[morph(p2,p3,w,m2,f2) for w in (0.25,0.5,0.75)]
cv2.imwrite("runs/_tmp/v5/proto6_b07chain.png",np.hstack([p2,*frames2,p3]))
print("b07 done")
