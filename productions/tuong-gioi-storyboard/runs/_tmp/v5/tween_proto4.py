import cv2, numpy as np, sys
sys.path.insert(0,"runs/ink/tools")
from build_anim import register_pose, tween_blend
def load(p,w=960,h=540):
    return cv2.resize(cv2.imread(p),(w,h),interpolation=cv2.INTER_LANCZOS4)
panel=load("panels/ink/b03.png"); p1raw=load("panels/ink/poses/b03_p1.png")
p1,_=register_pose(panel,p1raw,label="proto4")
frames=[tween_blend(panel,p1,w) for w in (0.25,0.5,0.75)]
x0,y0,x1,y1=int(.18*960),int(.03*540),int(.48*960),int(.72*540)
crop=np.hstack([cv2.resize(im[y0:y1,x0:x1],(576,744),interpolation=cv2.INTER_NEAREST) for im in (panel,*frames,p1)])
cv2.imwrite("runs/_tmp/v5/tween_proto4_crop.png",crop)
cv2.imwrite("runs/_tmp/v5/tween_proto4_full.png",np.hstack([panel,*frames,p1]))
print("done")
