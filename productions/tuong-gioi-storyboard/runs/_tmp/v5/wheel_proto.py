import cv2, numpy as np, sys, json
sys.path.insert(0,"runs/ink/tools")
from build_shot import feather, poly_mask
def load(p,w=960,h=540):
    return cv2.resize(cv2.imread(p),(w,h),interpolation=cv2.INTER_LANCZOS4)
cfg=json.load(open("runs/ink/shots/b07.v5.config.json",encoding="utf-8"))
warp=cfg["warps"][1]  # inner ellipse mask, pivot hub
panel=load("panels/ink/b07.png")
h,w=panel.shape[:2]
mask=feather(poly_mask((h,w),[warp["mask"]]),12)
# exclude hand sector near hub-left
excl=[[0.285,0.585],[0.345,0.585],[0.345,0.72],[0.285,0.72]]
ex=feather(poly_mask((h,w),[excl]),12)
mask=mask*(1-ex)
cx,cy=warp["pivot"][0]*w, warp["pivot"][1]*h
pts=np.array(warp["mask"])*[w,h]
rx=float(np.abs(pts[:,0]-cx).max()); ry=float(np.abs(pts[:,1]-cy).max())
print("pivot",cx,cy,"radii",rx,ry)
xx,yy=np.meshgrid(np.arange(w,dtype=np.float32),np.arange(h,dtype=np.float32))
def spin(img,t,deg_per_sec):
    th=np.deg2rad(deg_per_sec*t); c,s=np.cos(th),np.sin(th)
    u=(xx-cx)/rx; v=(yy-cy)/ry
    su=c*u+s*v; sv=-s*u+c*v
    sx=cx+su*rx; sy=cy+sv*ry
    a=mask[:,:,None].astype(np.float32)
    warped=cv2.remap(img,sx.astype(np.float32),sy.astype(np.float32),cv2.INTER_LINEAR,borderMode=cv2.BORDER_REPLICATE)
    return np.clip(img.astype(np.float32)*(1-a)+warped.astype(np.float32)*a,0,255).astype(np.uint8)
frames=[panel,spin(panel,1.0,45),spin(panel,2.0,45),spin(panel,3.0,45)]
x0,y0,x1,y1=int(.18*w),int(.35*h),int(.48*w),int(.95*h)
strip=np.hstack([cv2.resize(f[y0:y1,x0:x1],(480,640)) for f in frames])
cv2.imwrite("runs/_tmp/v5/wheel_proto.png",strip)
cv2.imwrite("runs/_tmp/v5/wheel_proto_full.png",np.hstack(frames))
print("done")
