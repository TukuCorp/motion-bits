import pathlib, sys
import cv2, numpy as np
lane = pathlib.Path(__file__).resolve().parent
frames = lane.parents[1] / "frames"
def mean_luma(p):
    img = cv2.imdecode(np.fromfile(str(p), dtype=np.uint8), cv2.IMREAD_COLOR)
    if img is None:
        print("unreadable", p); return None
    lab = cv2.cvtColor(img, cv2.COLOR_BGR2LAB)  # L 0-255 scaled
    # use Rec601 luma on RGB
    rgb = cv2.cvtColor(img, cv2.COLOR_BGR2RGB).astype(np.float64)
    luma = 0.299*rgb[:,:,0] + 0.587*rgb[:,:,1] + 0.114*rgb[:,:,2]
    return float(luma.mean()), float(lab[:,:,0].astype(np.float64).mean()*255/255)
for label, p in [
    ("v0_start", lane/"b11_start_v0.png"),
    ("v0_end", lane/"b11_end_v0.png"),
    ("new_start", frames/"b11_start.png"),
    ("new_end", frames/"b11_end.png"),
]:
    if p.exists():
        print(label, p, mean_luma(p))
    else:
        print(label, "MISSING", p)
