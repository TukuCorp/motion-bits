import cv2, numpy as np, sys
sys.path.insert(0,"runs/ink/tools")
from build_anim import register_pose
from build_shot import feather
exec(open("runs/_tmp/v5/tween_proto2.py",encoding="utf-8").read().split('panel=load')[0])

panel=load("panels/ink/b03.png"); p1raw=load("panels/ink/poses/b03_p1.png")
p1,_=register_pose(panel,p1raw,label="proto3")
mask,keep=subject_mask(panel,p1)
hh,ww=panel.shape[:2]
xx,yy=np.meshgrid(np.arange(ww,dtype=np.float32),np.arange(hh,dtype=np.float32))
def warps(a,b):
    fab=flow(a,b,"dis"); fba=flow(b,a,"dis")
    out={}
    for w in (0.5,):
        aw=cv2.remap(a,(xx-w*fab[:,:,0]).astype(np.float32),(yy-w*fab[:,:,1]).astype(np.float32),cv2.INTER_LINEAR,borderMode=cv2.BORDER_REPLICATE)
        bw=cv2.remap(b,(xx+(1-w)*fba[:,:,0]).astype(np.float32),(yy+(1-w)*fba[:,:,1]).astype(np.float32),cv2.INTER_LINEAR,borderMode=cv2.BORDER_REPLICATE)
        out["Aw"]=np.clip(a.astype(np.float32)*(1-mask[:,:,None])+aw.astype(np.float32)*mask[:,:,None],0,255).astype(np.uint8)
        out["Bw"]=np.clip(a.astype(np.float32)*(1-mask[:,:,None])+bw.astype(np.float32)*mask[:,:,None],0,255).astype(np.uint8)
        # sequential: Aw for w<.5, Bw after: at .5 use Aw
    return out
o=warps(panel,p1)
x0,y0,x1,y1=int(.18*960),int(.03*540),int(.48*960),int(.72*540)
crop=np.hstack([cv2.resize(im[y0:y1,x0:x1],(576,744),interpolation=cv2.INTER_NEAREST) for im in (panel,o["Aw"],o["Bw"],p1)])
cv2.imwrite("runs/_tmp/v5/tween_proto3_crop.png",crop)
cv2.imwrite("runs/_tmp/v5/tween_proto3_full.png",np.hstack([panel,o["Aw"],o["Bw"],p1]))
print("done")
