import pathlib
import cv2
import numpy as np

root = pathlib.Path("C:/Users/tukum/Downloads/motion-bits")
frames = root / "productions/tuong-gioi-storyboard/v9/pilot/frames"
lane = root / "productions/tuong-gioi-storyboard/v9/pilot/lanes/v9pnb3"

im = cv2.imdecode(np.fromfile(str(frames / "b01_linh.png"), dtype=np.uint8), cv2.IMREAD_UNCHANGED)
assert im.ndim == 3 and im.shape[2] == 4, im.shape
alpha = im[:, :, 3]
mask = (alpha > 10).astype(np.uint8)
n, lab, stats, _ = cv2.connectedComponentsWithStats(mask, 8)
big = 1 + int(np.argmax(stats[1:, cv2.CC_STAT_AREA]))
fig = (lab == big).astype(np.uint8)
eroded = cv2.erode(fig, np.ones((3, 3), np.uint8))
edge = np.argwhere((fig - eroded) > 0)  # (y, x) boundary pixels of the figure
# target: left hair edge of the head (head is near the top of the figure bbox)
ys, xs = np.where(fig > 0)
top = int(ys.min())
target = np.array([top + 120, int(xs.min()) + 60])  # (y, x) near upper-left hair edge
d = ((edge - target) ** 2).sum(axis=1)
cy, cx = edge[int(np.argmin(d))]
print(f"figure component area={int(stats[big, cv2.CC_STAT_AREA])} bbox x={stats[big,0]} y={stats[big,1]} w={stats[big,2]} h={stats[big,3]}")
print(f"edge point chosen: x={int(cx)} y={int(cy)} alpha there={int(alpha[cy, cx])}")
cw, ch = 480, 270
x0 = int(min(max(cx - cw // 2, 0), im.shape[1] - cw))
y0 = int(min(max(cy - ch // 2, 0), im.shape[0] - ch))
crop = im[y0:y0 + ch, x0:x0 + cw].astype(np.float32)
a = (crop[:, :, 3:4] / 255.0)
grey = np.full_like(crop[:, :, :3], 128.0)
comp = (crop[:, :, :3] * a + grey * (1 - a)).astype(np.uint8)
zoom = cv2.resize(comp, (cw * 2, ch * 2), interpolation=cv2.INTER_NEAREST)
out = frames / "b01_linh_edge200.png"
cv2.imwrite(str(out), zoom)
print("saved", out, zoom.shape, f"crop x0={x0} y0={y0}")

# composite preview (inspection only, lane-local): b01_linh over b01_bg at native positions
bg = cv2.imdecode(np.fromfile(str(frames / "b01_bg.png"), dtype=np.uint8), cv2.IMREAD_COLOR).astype(np.float32)
fg = im.astype(np.float32)
a = fg[:, :, 3:4] / 255.0
prev = (fg[:, :, :3] * a + bg * (1 - a)).astype(np.uint8)
cv2.imwrite(str(lane / "b01_composite_preview.png"), prev)
print("saved composite preview", lane / "b01_composite_preview.png", prev.shape)
