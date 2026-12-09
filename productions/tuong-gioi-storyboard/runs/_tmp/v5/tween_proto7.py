import cv2, numpy as np, sys
sys.path.insert(0,"runs/ink/tools")
from build_anim import tween_subject_mask
from build_shot import smoothstep
def load(p,w=960,h=540):
    return cv2.resize(cv2.imread(p),(w,h),interpolation=cv2.INTER_LANCZOS4)
def far_smooth(a,b):
    ga=cv2.cvtColor(a,cv2.COLOR_BGR2GRAY); gb=cv2.cvtColor(b,cv2.COLOR_BGR2GRAY)
    f=cv2.calcOpticalFlowFarneback(ga,gb,None,0.5,4,21,5,7,1.5,0)
    return cv2.GaussianBlur(f,(0,0),6)
def morph_band(a,b,w,mask,fab):
    hh,ww=a.shape[:2]
    xx,yy=np.meshgrid(np.arange(ww,dtype=np.float32),np.arange(hh,dtype=np.float32))
    aw=cv2.remap(a,(xx-w*fab[:,:,0]).astype(np.float32),(yy-w*fab[:,:,1]).astype(np.float32),cv2.INTER_LINEAR,borderMode=cv2.BORDER_REPLICATE)
    bw=cv2.remap(b,(xx+(1-w)*fab[:,:,0]).astype(np.float32),(yy+(1-w)*fab[:,:,1]).astype(np.float32),cv2.INTER_LINEAR,borderMode=cv2.BORDER_REPLICATE)
    if w<0.42: warped=aw
    elif w>0.58: warped=bw
    else:
        al=smoothstep(0.42,0.58,w)
        warped=np.clip(aw.astype(np.float32)*(1-al)+bw.astype(np.float32)*al,0,255)
    base=a.astype(np.float32)*(1-w)+b.astype(np.float32)*w
    out=base*(1-mask[:,:,None])+warped.astype(np.float32)*mask[:,:,None]
    return np.clip(out,0,255).astype(np.uint8)
p1=load("panels/ink/poses/b03_p1.png"); p2=load("panels/ink/poses/b03_p2.png")
m=tween_subject_mask(p1,p2); f=far_smooth(p1,p2)
frames=[morph_band(p1,p2,w,m,f) for w in (0.38,0.44,0.5,0.56,0.62)]
x0,y0,x1,y1=int(.18*960),int(.03*540),int(.55*960),int(.72*540)
cv2.imwrite("runs/_tmp/v5/proto7_band.png",np.hstack([cv2.resize(im[y0:y1,x0:x1],(480,620)) for im in (p1,*frames,p2)]))
print("done")
