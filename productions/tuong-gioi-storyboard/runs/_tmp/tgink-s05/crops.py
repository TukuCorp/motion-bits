import cv2
# b11 eye crop enlarged 2x with grid on crop coords annotated orig%
im = cv2.imread("panels/ink/b11.png"); h,w = im.shape[:2]
x0,y0,x1,y1 = int(0.25*w), int(0.18*h), int(0.75*w), int(0.85*h)
crop = im[y0:y1, x0:x1].copy()
ch,cw = crop.shape[:2]
for i in range(11):
    x=int(i*cw/10); cv2.line(crop,(x,0),(x,ch),(0,0,255),1)
    cv2.putText(crop, str(int(25+i*5)), (x+2,18), cv2.FONT_HERSHEY_SIMPLEX,0.5,(0,0,255),1)
for j in range(11):
    y=int(j*ch/10); cv2.line(crop,(0,y),(cw,y),(255,0,0),1)
    cv2.putText(crop, str(int(18+j*6.7)), (2,y+14), cv2.FONT_HERSHEY_SIMPLEX,0.5,(255,0,0),1)
crop = cv2.resize(crop,(cw*2,ch*2),interpolation=cv2.INTER_NEAREST)
cv2.imwrite("runs/_tmp/tgink-s05/b11_eye_crop.png", crop)
print("b11 crop orig x",x0/w,x1/w,"y",y0/h,y1/h)
# b12 lower right crop turtle/shell + tree
im2 = cv2.imread("panels/ink/b12.png"); h2,w2 = im2.shape[:2]
x0,y0,x1,y1 = int(0.40*w2), int(0.55*h2), int(0.82*w2), int(1.0*h2)
crop2 = im2[y0:y1, x0:x1].copy()
ch,cw = crop2.shape[:2]
for i in range(11):
    x=int(i*cw/10); cv2.line(crop2,(x,0),(x,ch),(0,0,255),1)
    cv2.putText(crop2, str(int(40+i*4.2)), (x+2,18), cv2.FONT_HERSHEY_SIMPLEX,0.45,(0,0,255),1)
for j in range(11):
    y=int(j*ch/10); cv2.line(crop2,(0,y),(cw,y),(255,0,0),1)
    cv2.putText(crop2, str(int(55+j*4.5)), (2,y+14), cv2.FONT_HERSHEY_SIMPLEX,0.45,(255,0,0),1)
cv2.imwrite("runs/_tmp/tgink-s05/b12_crop.png", crop2)
print("b12 crop orig x",x0/w2,x1/w2,"y",y0/h2,y1/h2)
# refs side by side small
for ref in ["bn-005","bn-017"]:
    r=cv2.imread(f"site/img/ref-{ref}.jpg")
    print(ref, r.shape)
