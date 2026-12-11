import pathlib, shutil, subprocess, sys, json
import cv2
import numpy as np
from PIL import Image, ImageDraw, ImageFont

root = pathlib.Path("C:/Users/tukum/Downloads/motion-bits")
frames = root / "productions/tuong-gioi-storyboard/v10/pilot/frames"
lane = root / "productions/tuong-gioi-storyboard/v10/pilot/lanes/v10pnb3"

# --- restore b11_end v1 as final; keep retry as lane v2 ---
cur = frames / "b11_end.png"
shutil.copy2(cur, lane / "b11_end_v2.png")
shutil.copy2(lane / "b11_end_v1.png", cur)
shutil.copy2(frames / "b04_linh.png", lane / "b04_linh_v2.png")
shutil.copy2(frames / "b06_end.png", lane / "b06_end_v2.png")
print("b11_end restored to v1; retries kept in lane")

# --- edge200 for b04_linh over mid-grey ---
im = cv2.imdecode(np.fromfile(str(frames / "b04_linh.png"), dtype=np.uint8), cv2.IMREAD_UNCHANGED)
assert im.ndim == 3 and im.shape[2] == 4, im.shape
alpha = im[:, :, 3]
mask = (alpha > 10).astype(np.uint8)
n, lab, stats, _ = cv2.connectedComponentsWithStats(mask, 8)
big = 1 + int(np.argmax(stats[1:, cv2.CC_STAT_AREA]))
fig = (lab == big).astype(np.uint8)
eroded = cv2.erode(fig, np.ones((3, 3), np.uint8))
edge = np.argwhere((fig - eroded) > 0)  # (y,x)
ys, xs = np.where(fig > 0)
top, bot, left = int(ys.min()), int(ys.max()), int(xs.min())
# pick leftmost edge point within the top third of the figure (hair/head side)
cand = edge[(edge[:, 0] >= top) & (edge[:, 0] <= top + (bot - top) // 3)]
cy, cx = cand[int(np.argmin(cand[:, 1]))]
print(f"linh figure bbox x={stats[big,0]} y={stats[big,1]} w={stats[big,2]} h={stats[big,3]} frac_h={stats[big,3]/im.shape[0]:.2f}")
print(f"edge point x={int(cx)} y={int(cy)} alpha={int(alpha[cy,cx])}")
cw, ch = 480, 270
x0 = int(min(max(cx - cw // 2, 0), im.shape[1] - cw))
y0 = int(min(max(cy - ch // 2, 0), im.shape[0] - ch))
crop = im[y0:y0 + ch, x0:x0 + cw].astype(np.float32)
a = crop[:, :, 3:4] / 255.0
grey = np.full_like(crop[:, :, :3], 128.0)
comp = (crop[:, :, :3] * a + grey * (1 - a)).astype(np.uint8)
zoom = cv2.resize(comp, (cw * 2, ch * 2), interpolation=cv2.INTER_NEAREST)
cv2.imwrite(str(frames / "b04_linh_edge200.png"), zoom)
print("saved edge200", zoom.shape, "crop", x0, y0)

# --- composite preview lane-only: bg + turtles + linh + fog ---
def load_rgba(p):
    x = cv2.imdecode(np.fromfile(str(p), dtype=np.uint8), cv2.IMREAD_UNCHANGED)
    return x
bg = cv2.imdecode(np.fromfile(str(frames / "b04_bg.png"), dtype=np.uint8), cv2.IMREAD_COLOR).astype(np.float32)
canvas = bg.copy()
for nm in ("b04_turtles.png", "b04_linh.png", "b04_fog.png"):
    fg = load_rgba(frames / nm).astype(np.float32)
    aa = fg[:, :, 3:4] / 255.0
    canvas = fg[:, :, :3] * aa + canvas * (1 - aa)
cv2.imwrite(str(lane / "b04_composite_preview.png"), canvas.astype(np.uint8))
print("saved composite preview")

# --- contact sheet with checkerboard for RGBA ---
def checker(w, h, s=16):
    c = Image.new("RGB", (w, h), (210, 210, 210))
    d = ImageDraw.Draw(c)
    for y in range(0, h, s):
        for x in range(0, w, s):
            if ((x // s) + (y // s)) % 2:
                d.rectangle([x, y, x + s - 1, y + s - 1], fill=(120, 120, 120))
    return c

def on_checker(p):
    im2 = Image.open(p)
    if im2.mode in ("RGBA", "LA", "P"):
        im2 = im2.convert("RGBA")
        bgc = checker(im2.width, im2.height).convert("RGBA")
        return Image.alpha_composite(bgc, im2).convert("RGB")
    return im2.convert("RGB")

linh_ref = root / "productions/tuong-gioi-storyboard/v7/lanes/v7bible/linh_sheet.png"
mains = [
    ("linh_sheet (canon ref)", linh_ref),
    ("b04_bg", frames / "b04_bg.png"),
    ("b04_turtles RGBA checker", frames / "b04_turtles.png"),
    ("b04_fog RGBA checker", frames / "b04_fog.png"),
    ("b04_linh RGBA checker", frames / "b04_linh.png"),
    ("b04_linh_edge200", frames / "b04_linh_edge200.png"),
    ("b06_start", frames / "b06_start.png"),
    ("b06_end (v2 final)", frames / "b06_end.png"),
    ("b11_start", frames / "b11_start.png"),
    ("b11_end (v1 final)", frames / "b11_end.png"),
    ("b04 composite preview (lane only)", lane / "b04_composite_preview.png"),
]
TW, TH, LH, cols = 480, 270, 34, 3
rows = (len(mains) + cols - 1) // cols
sheet = Image.new("RGB", (cols * TW, rows * (TH + LH)), (243, 239, 230))
d = ImageDraw.Draw(sheet)
try:
    font = ImageFont.truetype("C:/Windows/Fonts/arial.ttf", 20)
    fontb = ImageFont.truetype("C:/Windows/Fonts/arialbd.ttf", 20)
except Exception:
    font = ImageFont.load_default(); fontb = font

def tile(idx, label, im2):
    c, r = idx % cols, idx // cols
    x, y = c * TW, r * (TH + LH)
    t = im2.copy(); t.thumbnail((TW, TH))
    canvas2 = Image.new("RGB", (TW, TH), (26, 26, 26))
    canvas2.paste(t, ((TW - t.width) // 2, (TH - t.height) // 2))
    sheet.paste(canvas2, (x, y))
    d.rectangle([x, y + TH, x + TW, y + TH + LH], fill=(26, 26, 26))
    d.text((x + 8, y + TH + 5), label, fill=(243, 239, 230), font=fontb)

for i, (lab_, p) in enumerate(mains):
    tile(i, lab_, on_checker(p))
out = lane / "sheet.png"
sheet.save(out)
print("sheet", out, sheet.size)

# --- final check ---
print("\n== FINAL CHECK ==")
expect = ["b04_bg.png","b04_turtles.png","b04_fog.png","b04_linh.png","b06_start.png","b06_end.png","b11_start.png","b11_end.png"]
for nm in expect:
    p = frames / nm
    x = cv2.imdecode(np.fromfile(str(p), dtype=np.uint8), cv2.IMREAD_UNCHANGED)
    print(nm, x.shape, "exists", p.exists())
e = cv2.imdecode(np.fromfile(str(frames / "b04_linh_edge200.png"), dtype=np.uint8), cv2.IMREAD_UNCHANGED)
print("b04_linh_edge200.png", e.shape)
for a_, b_ in (("b06_start.png","b06_end.png"), ("b11_start.png","b11_end.png")):
    r = subprocess.run([sys.executable, "-X", "utf8", str(root / "productions/tuong-gioi-storyboard/runs/tools/pose_check.py"),
                        str(frames / a_), str(frames / b_)], capture_output=True, text=True, encoding="utf-8")
    print("POSE", r.stdout.strip(), "rc", r.returncode)
logs = [json.loads(l) for l in (lane / "run_log.jsonl").read_text(encoding="utf-8").splitlines() if l.strip()]
ok = [l for l in logs if l.get("outcome") == "ok"]
print("run_log lines", len(logs), "ok generations", len(ok), "names", [l["name"] for l in ok])
print("prepare_errors", sum(1 for l in logs if l.get("outcome") == "prepare_error"))
print("frames dir:", sorted(p.name for p in frames.glob("*.png")))
