import cv2, numpy as np
im = np.full((100,200,3), 128, np.uint8)
mask = np.zeros((100,200), np.uint8)
dil = cv2.dilate(mask, np.ones((45,45), np.uint8))
print("dilated sum", int(dil.sum()))
try:
    out = cv2.inpaint(im, dil, 12, cv2.INPAINT_TELEA)
    print("inpaint ok", out.shape, int(out[50,100,0]))
except Exception as e:
    print("inpaint fail", e)
import datetime
print(datetime.datetime.now().astimezone().isoformat())
