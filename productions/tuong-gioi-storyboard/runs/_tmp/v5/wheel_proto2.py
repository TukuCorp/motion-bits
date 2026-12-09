import cv2, numpy as np, sys, json
sys.path.insert(0,"runs/ink/tools")
from build_shot import feather, poly_mask
def load(p,w=960,h=540):
    return cv2.resize(cv2.imread(p),(w,h),interpolation=cv2.INTER_LANCZOS4)
cfg=json.load(open("runs/ink/shots/b07.v5.config.json",encoding="utf-8"))
warp=cfg["warps"][1]
panel=load("panels/ink/b07.png")
h,w=panel.shape[:2]
pivot=warp["pivot"]
# shrink mask further toward hub (0.72 already applied in cfg; x0.86 more)
mask_pts=[[pivot[0]+(x-pivot[0])*0.86, pivot[1]+(y-pivot[1])*0.86] for x,y in warp["mask"]]
mask=feather(poly_mask((h,w),[mask_pts]),10)
mask=np.clip((mask-0.30)/0.70,0,1)  # kill feather tails outside polygon
# exclude Linh side: left half through hub, feathered
left=[[0.24,pivot[1]-0.24],[pivot[0],pivot[1]-0.24],[pivot[0],pivot[1]+0.24],[0.24,pivot[1]+0.24]]
ex=feather(poly_mask((h,w),[left]),14)
mask=mask*(1-np.clip((ex-0.25)/0.75,0,1))
cx,cy=pivot[0]*w,pivot[1]*h
pts=np.array(mask_pts)*[w,h]
rx=float(np.abs(pts[:,0]-cx).max()); ry=float(np.abs(pts[:,1]-cy).max())
xx,yy=np.meshgrid(np.arange(w,dtype=np.float32),np.arange(h,dtype=np.float32))
def spin(img,t,mode):
    if mode=="spin": th=np.deg2rad(45*t)
    else: th=np.deg2rad(14)*np.sin(2*np.pi*0.45*t)
    c,s=np.cos(th),np.sin(th)
    u=(xx-cx)/rx; v=(yy-cy)/ry
    su=c*u+s*v; sv=-s*u+c*v
    warped=cv2.remap(img,(cx+su*rx).astype(np.float32),(cy+sv*ry).astype(np.float32),cv2.INTER_LINEAR,borderMode=cv2.BORDER_REPLICATE)
    a=mask[:,:,None].astype(np.float32)
    return np.clip(img.astype(np.float32)*(1-a)+warped.astype(np.float32)*a,0,255).astype(np.uint8)
frames=[panel]+[spin(panel,t,"spin") for t in (1.0,2.0,3.0)]+[spin(panel,1.0,"osc")]
x0,y0,x1,y1=int(.18*w),int(.35*h),int(.48*w),int(.95*h)
strip=np.hstack([cv2.resize(f[y0:y1,x0:x1],(480,640)) for f in frames])
cv2.imwrite("runs/_tmp/v5/wheel_proto2.png",strip)
print("done radii",rx,ry)
