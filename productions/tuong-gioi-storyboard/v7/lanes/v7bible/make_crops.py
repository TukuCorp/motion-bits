import cv2
from pathlib import Path
LANE = Path(__file__).resolve().parent
im = cv2.imread(str(LANE / "linh_sheet.png"))
h, w = im.shape[:2]
print("sheet", w, h)
# front full-body view (leftmost figure) and large face close-up (right)
crops = {
    "linh_front.png": (int(w * 0.045), int(h * 0.055), int(w * 0.225), int(h * 0.965)),
    "linh_face.png": (int(w * 0.635), int(h * 0.060), int(w * 0.985), int(h * 0.985)),
    "linh_threequarter.png": (int(w * 0.245), int(h * 0.070), int(w * 0.415), int(h * 0.965)),
}
for name, (x0, y0, x1, y1) in crops.items():
    c = im[y0:y1, x0:x1]
    cv2.imwrite(str(LANE / name), c)
    print(name, c.shape)
