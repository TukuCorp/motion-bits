import cv2, numpy as np
def frames(v, idxs):
    cap=cv2.VideoCapture(v); out={}; i=0
    while True:
        ok,f=cap.read()
        if not ok: break
        if i in idxs: out[i]=f
        i+=1
    cap.release(); return out
b03=frames("runs/ink/shots/b03.v5.mp4", {17,18,19,20,21,42,43,44,45})
def crop(im,x0,y0,x1,y1,w=480,h=620):
    return cv2.resize(im[int(y0*1080):int(y1*1080), int(x0*1920):int(x1*1920)],(w,h))
strip=np.hstack([crop(b03[k],.18,.03,.48,.72) for k in (17,18,19,20,21)])
cv2.imwrite("runs/_tmp/v5/check_b03_switch1.png",strip)
strip2=np.hstack([crop(b03[k],.18,.03,.55,.72) for k in (42,43,44,45)])
cv2.imwrite("runs/_tmp/v5/check_b03_switch2.png",strip2)
b07=frames("runs/ink/shots/b07.v5.mp4", {10,40,80,110})
strip3=np.hstack([cv2.resize(b07[k][int(.35*1080):int(.95*1080), int(.18*1920):int(.48*1920)],(480,640)) for k in (10,40,80,110)])
cv2.imwrite("runs/_tmp/v5/check_b07_wheel.png",strip3)
print("done")
