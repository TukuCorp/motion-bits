import cv2, os
import numpy as np
os.makedirs("runs/_tmp/tgink-s05", exist_ok=True)

def cover_crop(im, cx_frac, cy_frac):
    """Crop largest 16:9 window centred at (cx,cy) fraction (crop-cover)."""
    h, w = im.shape[:2]
    if w / h > 16/9:
        cw = int(round(h * 16/9)); ch = h
    else:
        ch = int(round(w * 9/16)); cw = w
    x0 = int(round(cx_frac * w - cw/2)); y0 = int(round(cy_frac * h - ch/2))
    x0 = max(0, min(w - cw, x0)); y0 = max(0, min(h - ch, y0))
    return im[y0:y0+ch, x0:x0+cw], (x0, y0, cw, ch)

def conv(pt, box, W, H):
    x0, y0, cw, ch = box
    return (round((pt[0]*W - x0)/cw, 4), round((pt[1]*H - y0)/ch, 4))

# b11: content rows (non-black) 74..676; eye centre orig x=688/1376=0.50, content centre y=375/768=0.488
im = cv2.imread("panels/ink/b11.png"); h, w = im.shape[:2]
gray = cv2.cvtColor(im, cv2.COLOR_BGR2GRAY)
rows = np.where(gray.mean(axis=1) > 12)[0]
top, bot = int(rows[0]), int(rows[-1])
content = im[top:bot+1, :]
chh, cww = content.shape[:2]
cw = int(round(chh * 16/9))
cx = int(0.50 * w)
x0 = max(0, min(w - cw, cx - cw//2))
crop = im[top:bot+1, x0:x0+cw]
box = (x0, top, cw, bot+1-top)
cv2.imwrite("runs/_tmp/tgink-s05/b11_cover.png", crop)
print("b11 cover box x0,y0,w,h =", box, "crop", crop.shape,
      "rowmean min/max", float(cv2.cvtColor(crop, cv2.COLOR_BGR2GRAY).mean(axis=1).min()))
pts = {"iris_center": (0.505,0.515), "grandmother": (0.465,0.54), "altar": (0.545,0.545),
       "tear_centre": (0.510,0.715), "tear_start": (0.510,0.685), "tear_end": (0.513,0.84),
       "lower_lid_mid": (0.50,0.66)}
for k,v in pts.items(): print(" b11", k, v, "->", conv(v, box, w, h))

# b12: no black bars detected (all rows content); centre-crop to exact 16:9
im2 = cv2.imread("panels/ink/b12.png"); h2, w2 = im2.shape[:2]
crop2, box2 = cover_crop(im2, 0.5, 0.5)
cv2.imwrite("runs/_tmp/tgink-s05/b12_cover.png", crop2)
print("b12 cover box =", box2, "crop", crop2.shape)
pts2 = {"shell_centre": (0.635,0.77), "teal_sprout": (0.478,0.818), "tree_trunk": (0.85,0.42),
        "title_area_centre": (0.30,0.30)}
for k,v in pts2.items(): print(" b12", k, v, "->", conv(v, box2, w2, h2))
