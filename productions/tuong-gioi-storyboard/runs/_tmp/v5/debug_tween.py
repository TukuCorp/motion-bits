import sys, numpy as np, cv2
sys.path.insert(0,"runs/ink/tools")
from build_anim import _dis_flow, tween_blend, _tween_pair
h,w=270,480
def block(x0):
    im=np.full((h,w,3),40,dtype=np.uint8); im[90:180,x0:x0+80]=220; return im
a,b=block(100),block(160)
fab,fba,mask=_tween_pair(a,b)
print("fab mean in block", fab[90:180,100:180,0].mean(), "fba mean in blockB", fba[90:180,160:240,0].mean())
print("mask mean", mask.mean(), "mask>0.5 frac", (mask>0.5).mean())
for name,im in [("a",a),("b",b)]:
    xs=np.where(im[:,:,0]>150)[1]; print(name, xs.min(), xs.max(), xs.mean())
mid=tween_blend(a,b,0.5)
for thr in (100,130,150,180):
    xs=np.where(mid[:,:,0]>thr)[1]
    print("mid thr",thr, len(xs), (xs.min(),xs.max(),round(float(xs.mean()),1)) if len(xs) else None)
cv2.imwrite("runs/_tmp/v5/debug_tween_mid.png",mid)
# check warp_a alone at 0.5
xx,yy=np.meshgrid(np.arange(w,dtype=np.float32),np.arange(h,dtype=np.float32))
aw=cv2.remap(a,xx-0.5*fab[:,:,0],yy-0.5*fab[:,:,1],cv2.INTER_LINEAR,borderMode=cv2.BORDER_REPLICATE)
bw=cv2.remap(b,xx+0.5*fba[:,:,0],yy+0.5*fba[:,:,1],cv2.INTER_LINEAR,borderMode=cv2.BORDER_REPLICATE)
for name,im in [("aw",aw),("bw",bw)]:
    xs=np.where(im[:,:,0]>150)[1]; print(name, len(xs), xs.min(), xs.max(), round(float(xs.mean()),1))
