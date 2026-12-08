import cv2, numpy as np, pathlib
root = pathlib.Path("C:/Users/tukum/Downloads/motion-bits/productions/tuong-gioi-storyboard")
def sample(beat, pts):
    im = cv2.imread(str(root/f"panels/ink/{beat}.png"))
    h,w = im.shape[:2]
    print(beat)
    for name,x,y in pts:
        xi,yi=int(x*w),int(y*h)
        patch=im[max(0,yi-3):yi+4, max(0,xi-3):xi+4].reshape(-1,3)
        print(f" {name} ({x},{y}) BGR mean {[round(float(v),1) for v in patch.mean(axis=0)]}")
sample("b09c",[("linh_shell",0.535,0.76),("linh_shell2",0.525,0.75),("phoenix_body",0.51,0.16),("sky",0.5,0.35)])
sample("b10",[("portal_core",0.375,0.545),("portal_teal",0.34,0.48),("portal_teal2",0.40,0.60),("talisman1",0.67,0.32),("talisman2",0.785,0.365),("talisman3",0.827,0.432),("talisman4",0.71,0.447),("talisman5",0.77,0.512),("shell_held",0.345,0.395),("turtle_shell",0.75,0.40)])
# brightest cluster in b10 portal region x 0.26-0.46 y 0.3-0.72
im = cv2.imread(str(root/"panels/ink/b10.png")); h,w=im.shape[:2]
gray=cv2.cvtColor(im,cv2.COLOR_BGR2GRAY)
roi=np.zeros_like(gray); roi[int(0.3*h):int(0.72*h), int(0.26*w):int(0.46*w)]=255
mask=((gray>200)&(roi>0)).astype(np.uint8)*255
n,lab,stats,cents=cv2.connectedComponentsWithStats(mask,8)
for i in range(1,n):
    if stats[i,4]>=50:
        print("bright portal cluster", int(stats[i,4]), round(float(cents[i][0]/w),3), round(float(cents[i][1]/h),3), int(stats[i,2]),int(stats[i,3]))
# crops enlarged for checking
for beat,box,name in [("b10",(0.55,0.25,0.91,0.70),"b10_turtle_crop.png"),("b10",(0.18,0.32,0.47,0.75),"b10_portal_crop.png"),("b09c",(0.44,0.55,0.57,0.82),"b09c_linh_crop.png"),("b09c",(0.46,0.0,0.60,0.20),"b09c_phoenixhead_crop.png")]:
    x0,y0,x1,y1=[int(v*s) for v,s in zip(box,[w,h,w,h])]
    crop=im[y0:y1,x0:x1] if beat=="b10" else cv2.imread(str(root/f"panels/ink/{beat}.png"))[y0:y1,x0:x1]
    crop=cv2.resize(crop,(crop.shape[1]*3,crop.shape[0]*3),interpolation=cv2.INTER_CUBIC)
    cv2.imwrite(str(root/f"runs/_tmp/tgink-s04/{name}"),crop)
    print("wrote",name,crop.shape)
