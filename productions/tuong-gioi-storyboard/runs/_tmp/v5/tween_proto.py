import cv2, numpy as np, sys, os, time
sys.path.insert(0, "runs/ink/tools")
from build_anim import register_pose
from build_shot import feather

ROOT="."
def load(p, w=960,h=540):
    im=cv2.imread(p)
    return cv2.resize(im,(w,h),interpolation=cv2.INTER_LANCZOS4)

def flow(a,b):
    ga=cv2.cvtColor(a,cv2.COLOR_BGR2GRAY); gb=cv2.cvtColor(b,cv2.COLOR_BGR2GRAY)
    dis=cv2.DISOpticalFlow_create(cv2.DISOPTICAL_FLOW_PRESET_MEDIUM)
    return dis.calc(ga,gb,None)

def morph(a,b,w,mask):
    fab=flow(a,b); fba=flow(b,a)
    hh,ww=a.shape[:2]
    xx,yy=np.meshgrid(np.arange(ww,dtype=np.float32),np.arange(hh,dtype=np.float32))
    map_ax=(xx-w*fab[:,:,0]).astype(np.float32); map_ay=(yy-w*fab[:,:,1]).astype(np.float32)
    map_bx=(xx+(1-w)*fba[:,:,0]).astype(np.float32); map_by=(yy+(1-w)*fba[:,:,1]).astype(np.float32)
    aw=cv2.remap(a,map_ax,map_ay,cv2.INTER_LINEAR,borderMode=cv2.BORDER_REPLICATE)
    bw=cv2.remap(b,map_bx,map_by,cv2.INTER_LINEAR,borderMode=cv2.BORDER_REPLICATE)
    m=mask[:,:,None].astype(np.float32)
    blended=(aw.astype(np.float32)*(1-w)+bw.astype(np.float32)*w)
    out=a.astype(np.float32)*(1-m)+blended*m
    return np.clip(out,0,255).astype(np.uint8), float(np.abs(fab).max()), float(np.median(np.linalg.norm(fab,axis=2)))

t0=time.time()
panel=load("panels/ink/b03.png")
p1raw=load("panels/ink/poses/b03_p1.png")
p1,info=register_pose(panel,p1raw,label="proto b03_p1")
print("register",info.get("residual_px"),info.get("applied"),"t",round(time.time()-t0,1))
diff=np.abs(panel.astype(int)-p1.astype(int)).max(axis=2)
changed=(diff>18).astype(np.uint8)*255
dil=cv2.dilate(changed,cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(51,51)))
mask=feather(dil,24)
print("changed frac",float((diff>18).mean()),"mask mean",float(mask.mean()))
frames=[]
infos=[]
for w in (0.25,0.5,0.75):
    t=time.time(); m,mx,med=morph(panel,p1,w,mask); print(f"w={w} morph {time.time()-t:.1f}s flowmax={mx:.1f} flowmed={med:.3f}")
    frames.append(m); infos.append((w,mx,med))
# crossfade for comparison
cf=np.clip(panel.astype(np.float32)*0.5+p1.astype(np.float32)*0.5,0,255).astype(np.uint8)
strip=np.zeros((540*1,960*5,3),dtype=np.uint8)
imgs=[panel,frames[0],frames[1],frames[2],p1]
# actually 5 across: panel, .25,.5,.75, p1 ; crossfade separate second row
canvas=np.zeros((1080,960*5,3),dtype=np.uint8)
for i,im in enumerate(imgs): canvas[:540,i*960:(i+1)*960]=im
canvas[540:,:960]=cf
cv2.imwrite("runs/_tmp/v5/tween_proto_b03.png",canvas)
print("wrote runs/_tmp/v5/tween_proto_b03.png", infos)
