import cv2, numpy as np, sys
sys.path.insert(0,"runs/ink/tools")
from build_anim import register_pose, tween_subject_mask, _dis_flow
from build_shot import feather

def load(p,w=960,h=540):
    return cv2.resize(cv2.imread(p),(w,h),interpolation=cv2.INTER_LANCZOS4)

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

p1=load("panels/ink/poses/b03_p1.png"); p2raw=load("panels/ink/poses/b03_p2.png")
# register p2 to p1 grid approx via panel not needed; use raw both (already aligned per logs)
p2=p2raw
mask=tween_subject_mask(p1,p2)
print("mask mean",float(mask.mean()))
fab_dis=_dis_flow(p1,p2)
fab_smooth=cv2.GaussianBlur(fab_dis,(0,0),6)
ga=cv2.cvtColor(p1,cv2.COLOR_BGR2GRAY); gb=cv2.cvtColor(p2,cv2.COLOR_BGR2GRAY)
fab_far=cv2.calcOpticalFlowFarneback(ga,gb,None,0.5,4,21,5,7,1.5,0)
fab_far_s=cv2.GaussianBlur(fab_far,(0,0),6)
variants={"dis":fab_dis,"dis_smooth":fab_smooth,"far":fab_far,"far_smooth":fab_far_s}
x0,y0,x1,y1=int(.18*960),int(.03*540),int(.55*960),int(.72*540)
for name,fab in variants.items():
    frames=[morph(p1,p2,w,mask,fab) for w in (0.44,0.5,0.56)]
    strip=np.hstack([cv2.resize(im[y0:y1,x0:x1],(480,620)) for im in (p1,*frames,p2)])
    cv2.imwrite(f"runs/_tmp/v5/proto5_{name}.png",strip)
    print(name,"done")
