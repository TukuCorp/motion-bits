import cv2, sys, os
SB = "C:/Users/tukum/Downloads/motion-bits/productions/tuong-gioi-storyboard"
beat = sys.argv[1]
frames = []
for i in range(1, 6):
    im = cv2.imread(os.path.join(SB, f"runs/ink/shots/{beat}_k{i}.png"))
    im = cv2.resize(im, (640, 360))
    cv2.putText(im, f"k{i}", (10, 32), cv2.FONT_HERSHEY_SIMPLEX, 1.1, (0, 0, 255), 2)
    frames.append(im)
sheet = cv2.vconcat([cv2.hconcat(frames[:2] + [cv2.resize(frames[2], (640, 360))]),
                     cv2.hconcat(frames[3:] + [cv2.resize(frames[2], (640, 360))])]) if False else None
# 3 top, 2 bottom + panel ref
top = cv2.hconcat(frames[:3])
bot = cv2.hconcat(frames[3:])
pad = cv2.resize(frames[0], (640, 360)) * 0
bot = cv2.hconcat([bot, pad])
sheet = cv2.vconcat([top, bot])
out = os.path.join(SB, f"runs/_tmp/tgink-s03/{beat}_sheet.png")
cv2.imwrite(out, sheet)
print(out, sheet.shape)
# crops of interest on k2 and k5 at 100% (native px crops, upscaled x1 only)
def crop(src, name, x0, y0, x1, y1):
    im = cv2.imread(src)
    h, w = im.shape[:2]
    c = im[int(y0*h):int(y1*h), int(x0*w):int(x1*w)]
    cv2.imwrite(os.path.join(SB, f"runs/_tmp/tgink-s03/{beat}_{name}.png"), c)
    print(name, c.shape)
if beat == "b08":
    for k in (2, 5):
        src = os.path.join(SB, f"runs/ink/shots/b08_k{k}.png")
        crop(src, f"lantern_k{k}", 0.42, 0.40, 0.62, 0.75)
        crop(src, f"moon_k{k}", 0.55, 0.05, 0.95, 0.60)
elif beat == "b09a":
    for k in (2, 5):
        src = os.path.join(SB, f"runs/ink/shots/b09a_k{k}.png")
        crop(src, f"faces_k{k}", 0.25, 0.05, 0.75, 0.55)
elif beat == "b09b":
    for k in (2, 5):
        src = os.path.join(SB, f"runs/ink/shots/b09b_k{k}.png")
        crop(src, f"dragons_k{k}", 0.55, 0.0, 1.0, 0.50)
        crop(src, f"wave_k{k}", 0.50, 0.45, 1.0, 1.0)
