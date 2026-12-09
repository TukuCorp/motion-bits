import cv2, numpy as np, sys, time
sys.path.insert(0,"runs/ink/tools")
from build_anim import tween_subject_mask
def load(p,w=960,h=540):
    return cv2.resize(cv2.imread(p),(w,h),interpolation=cv2.INTER_LANCZOS4)
def far_smooth(a,b):
    ga=cv2.cvtColor(a,cv2.COLOR_BGR2GRAY); gb=cv2.cvtColor(b,cv2.COLOR_BGR2GRAY)
    f=cv2.calcOpticalFlowFarneback(ga,gb,None,0.5,4,21,5,7,1.5,0)
    return cv2.GaussianBlur(f,(0,0),6)
def splat_forward(a,fab,w):
    h,ww=a.shape[:2]
    xx,yy=np.meshgrid(np.arange(ww,dtype=np.float32),np.arange(hh:=h,dtype=np.float32))
    dx=(xx+w*fab[:,:,0]).ravel(); dy=(yy+w*fab[:,:,1]).ravel()
    x0=np.floor(dx).astype(int); y0=np.floor(dy).astype(int)
    fx=dx-x0; fy=dy-y0
    acc=np.zeros((h*ww,3),dtype=np.float32); wsum=np.zeros(h*ww,dtype=np.float32)
    src=a.reshape(-1,3).astype(np.float32)
    for ox,oy,wt in ((0,0,(1-fx)*(1-fy)),(1,0,fx*(1-fy)),(0,1,(1-fx)*fy),(1,1,fx*fy)):
        xi=np.clip(x0+ox,0,ww-1); yi=np.clip(y0+oy,0,h-1)
        idx=yi*ww+xi
        np.add.at(acc,idx,src*wt[:,None]); np.add.at(wsum,idx,wt)
    out=np.zeros_like(acc); m=wsum>1e-6
    out[m]=acc[m]/wsum[m,None]
    img=out.reshape(h,ww,3)
    hole=(wsum.reshape(h,ww)<=1e-6)
    # fallback backward warp fills holes
    bw=cv2.remap(a,(xx-w*fab[:,:,0]).astype(np.float32),(yy-w*fab[:,:,1]).astype(np.float32),cv2.INTER_LINEAR,borderMode=cv2.BORDER_REPLICATE)
    img[hole]=bw[hole].astype(np.float32)
    return np.clip(img,0,255).astype(np.uint8), float(hole.mean())
def morph(a,b,w,mask,fab):
    hh,ww=a.shape[:2]
    xx,yy=np.meshgrid(np.arange(ww,dtype=np.float32),np.arange(hh,dtype=np.float32))
    if w<0.5:
        warped,hole=splat_forward(a,fab,w); print(f" w={w} holefrac={hole:.3f}")
    else:
        warped=cv2.remap(b,(xx+(1-w)*fab[:,:,0]).astype(np.float32),(yy+(1-w)*fab[:,:,1]).astype(np.float32),cv2.INTER_LINEAR,borderMode=cv2.BORDER_REPLICATE)
    base=a.astype(np.float32)*(1-w)+b.astype(np.float32)*w
    out=base*(1-mask[:,:,None])+warped.astype(np.float32)*mask[:,:,None]
    return np.clip(out,0,255).astype(np.uint8)
p1=load("panels/ink/poses/b03_p1.png"); p2=load("panels/ink/poses/b03_p2.png")
m=tween_subject_mask(p1,p2); f=far_smooth(p1,p2)
t=time.time(); frames=[morph(p1,p2,w,m,f) for w in (0.25,0.38,0.44,0.5,0.56)]
print("elapsed",round(time.time()-t,1))
x0,y0,x1,y1=int(.18*960),int(.03*540),int(.55*960),int(.72*540)
cv2.imwrite("runs/_tmp/v5/proto8_splat.png",np.hstack([cv2.resize(im[y0:y1,x0:x1],(480,620)) for im in (p1,*frames,p2)]))
print("done")
