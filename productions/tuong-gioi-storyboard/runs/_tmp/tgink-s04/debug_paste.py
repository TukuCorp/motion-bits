import numpy as np, sys
sys.path.insert(0, "runs/_tmp/tgink-s04")
import build_intact as bi
import inspect
print(inspect.getsource(bi.paste_add))
c = np.zeros((1080, 1920, 3), dtype=np.uint8)
s = bi.radial_sprite(68, (1, 2, 3))
print("canvas", c.shape, "sprite", s.shape)
size = s.shape[0]; r = size // 2
cx, cy = 1026, 808
x0, y0 = int(cx - r), int(cy - r)
x1, y1 = x0 + size, y0 + size
h, w = c.shape[:2]
sx0, sy0 = max(0, -x0), max(0, -y0)
sx1, sy1 = size - max(0, x1 - w), size - max(0, y1 - h)
dx0, dy0 = max(0, x0), max(0, y0)
dx1, dy1 = dx0 + (sx1 - sx0), dy0 + (sy1 - sy0)
print(x0, y0, x1, y1, h, w)
print(sx0, sy0, sx1, sy1)
print(dx0, dy0, dx1, dy1)
print("slice", c[dy0:dy1, dx0:dx1].shape)
