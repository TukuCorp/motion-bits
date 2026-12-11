import pathlib
import cv2, numpy as np
from PIL import Image
lane = pathlib.Path(__file__).resolve().parent
for name in ["b11_start_new1.png","b11_start_new2.png","b11_start_new3.png"]:
    p = lane/name
    im = cv2.cvtColor(cv2.imdecode(np.fromfile(str(p),dtype=np.uint8),cv2.IMREAD_COLOR),cv2.COLOR_BGR2RGB).astype(float)
    luma = float((0.299*im[:,:,0]+0.587*im[:,:,1]+0.114*im[:,:,2]).mean())
    print(name, "luma", round(luma,2))
# crops: right half full height, and Linh area, from new3
im = Image.open(lane/"b11_start_new3.png").convert("RGB")
im.crop((1050,0,1920,900)).save(lane/"crop_new3_right.png")
im.crop((180,380,420,700)).resize((480,640)).save(lane/"crop_new3_linh.png")
print("crops saved", im.size)
