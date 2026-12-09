import cv2, numpy as np, sys
sys.path.insert(0,"runs/ink/tools")
from build_anim import tween_subject_mask, _motion_blur_kernel
from build_shot import smoothstep
def load(p,w=960,h=540):
    return cv2.resize(cv2.imread(p),(w,h),interpolation=cv2.INTER_LANCZOS4)
def far_smooth(a,b):
    ga=cv2.cvtColor(a,cv2.COLOR_BGR2GRAY); gb=cv2.cvtColor(b,cv2.COLOR_BGR2GRAY)
    f=cv2.calcOpticalFlowFarneback(ga,gb,None,0.5,4,21,5,7,1.5,0)
    return cv2.GaussianBlur(f,(0,0),6)
def morph(a,b,w,mask,fab):
    hh,ww=a.shape[:2]
    xx,yy=np.meshgrid(np.arange(ww,dtype=np.float32),np.arange(hh,dtype=np.float32))
    aw=cv2.remap(a,(xx-w*fab[:,:,0]).astype(np.float32),(yy-w*fab[:,:,1]).astype(np.float32),cv2.INTER_LINEAR,borderMode=cv2.BORDER_REPLICATE)
    bw=cv2.remap(b,(xx+(1-w)*fab[:,:,0]).astype(np.float32),(yy+(1-w)*fab[:,:,1]).astype(np.float32),cv2.INTER_LINEAR,borderMode=cv2.BORDER_REPLICATE)
    if w<0.44: warped=aw
    elif w>0.56: warped=bw
    else:
        al=smoothstep(0.44,0.56,w)
        warped=np.clip(aw.astype(np.float32)*(1-al)+bw.astype(np.float32)*al,0,255)
    base=a.astype(np.float32)*(1-w)+b.astype(np.float32)*w
    out=base*(1-mask[:,:,None])+warped.astype(np.float32)*mask[:,:,None]
    if 0.44<=w<=0.56:
        kern=_motion_blur_kernel(fab,mask,half=10)
        s=float(np.sin(np.pi*(w-0.44)/0.12))
        if kern is not None:
            blurred=cv2.filter2D(out,-1,kern)
            aa=(mask*s)[:,:,None]
            out=blurred.astype(np.float32)*aa+out*(1-aa)
    return np.clip(out,0,255).astype(np.uint8)
for label,pa,pb,cropbox in [
 ("point","panels/ink/poses/b03_p1.png","panels/ink/poses/b03_p2.png",(.18,.03,.55,.72)),
 ("rise","panels/ink/b03.png","panels/ink/poses/b03_p1.png",(.18,.03,.48,.72))]:
    a=load(pa); b=load(pb); m=tween_subject_mask(a,b); f=far_smooth(a,b)
    frames=[morph(a,b,w,m,f) for w in (0.4,0.47,0.5,0.53,0.6)]
    x0,y0,x1,y1=int(cropbox[0]*960),int(cropbox[1]*540),int(cropbox[2]*960),int(cropbox[3]*540)
    cv2.imwrite(f"runs/_tmp/v5/proto9_{label}.png",np.hstack([cv2.resize(im[y0:y1,x0:x1],(480,620)) for im in (a,*frames,b)]))
    print(label,"done")
