import pathlib, subprocess, sys, json
import cv2
import numpy as np
from PIL import Image, ImageDraw, ImageFont

root = pathlib.Path("C:/Users/tukum/Downloads/motion-bits")
frames = root / "productions/tuong-gioi-storyboard/v11/pilot/frames"
lane = root / "productions/tuong-gioi-storyboard/v11/pilot/lanes/v11pnb3"

def load_rgb(p):
    x = cv2.imdecode(np.fromfile(str(p), dtype=np.uint8), cv2.IMREAD_COLOR)
    return cv2.cvtColor(x, cv2.COLOR_BGR2RGB)

# --- measurement aids: 90px grid (approx 5% of 1920 wide / read y) lane only ---
for nm in ("b11_start", "b11_end", "b07_start", "b07_end"):
    im = load_rgb(frames / f"{nm}.png")
    pil = Image.fromarray(im)
    d = ImageDraw.Draw(pil)
    try:
        fnt = ImageFont.truetype("C:/Windows/Fonts/arialbd.ttf", 22)
    except Exception:
        fnt = ImageFont.load_default()
    for yy in range(0, 1081, 54):  # 5% of 1080
        d.line([(0, yy), (1920, yy)], fill=(255, 60, 60), width=1)
        d.text((8, yy + 2), f"y{yy//54*5}%", fill=(255, 255, 0), font=fnt)
    for xx in range(0, 1921, 192):  # 10% of 1920
        d.line([(xx, 0), (xx, 1080)], fill=(60, 140, 255), width=1)
        d.text((xx + 4, 8), f"x{xx//192*10}%", fill=(255, 255, 0), font=fnt)
    pil.resize((960, 540)).save(lane / f"measure_{nm}.png")
    print("measure aid", nm)

# --- contact sheet: linh_sheet + 4 frames labelled ---
linh_ref = root / "productions/tuong-gioi-storyboard/v7/lanes/v7bible/linh_sheet.png"
mains = [
    ("linh_sheet (canon ref)", linh_ref),
    ("b11_start (v3 final)", frames / "b11_start.png"),
    ("b11_end (v2 final)", frames / "b11_end.png"),
    ("b07_start (v2 final)", frames / "b07_start.png"),
    ("b07_end (v1 final)", frames / "b07_end.png"),
]
TW, TH, LH, cols = 480, 270, 34, 3
rows = (len(mains) + cols - 1) // cols
sheet = Image.new("RGB", (cols * TW, rows * (TH + LH)), (243, 239, 230))
d = ImageDraw.Draw(sheet)
try:
    fontb = ImageFont.truetype("C:/Windows/Fonts/arialbd.ttf", 20)
except Exception:
    fontb = ImageFont.load_default()

def tile(idx, label, p):
    c, r = idx % cols, idx // cols
    x, y = c * TW, r * (TH + LH)
    im2 = Image.open(p).convert("RGB")
    t = im2.copy(); t.thumbnail((TW, TH))
    canvas2 = Image.new("RGB", (TW, TH), (26, 26, 26))
    canvas2.paste(t, ((TW - t.width) // 2, (TH - t.height) // 2))
    sheet.paste(canvas2, (x, y))
    d.rectangle([x, y + TH, x + TW, y + TH + LH], fill=(26, 26, 26))
    d.text((x + 8, y + TH + 5), label, fill=(243, 239, 230), font=fontb)

for i, (lab_, p) in enumerate(mains):
    tile(i, lab_, p)
out = lane / "sheet.png"
sheet.save(out)
print("sheet", out, sheet.size)

# --- final check ---
print("\n== FINAL CHECK ==")
for nm in ("b11_start.png", "b11_end.png", "b07_start.png", "b07_end.png"):
    p = frames / nm
    x = cv2.imdecode(np.fromfile(str(p), dtype=np.uint8), cv2.IMREAD_UNCHANGED)
    print(nm, x.shape, "exists", p.exists())
for a_, b_ in (("b11_start.png", "b11_end.png"), ("b07_start.png", "b07_end.png")):
    r = subprocess.run([sys.executable, "-X", "utf8", str(root / "productions/tuong-gioi-storyboard/runs/tools/pose_check.py"),
                        str(frames / a_), str(frames / b_)], capture_output=True, text=True, encoding="utf-8")
    print("POSE", r.stdout.strip(), "rc", r.returncode)
logs = [json.loads(l) for l in (lane / "run_log.jsonl").read_text(encoding="utf-8").splitlines() if l.strip()]
ok = [l for l in logs if l.get("outcome") == "ok"]
print("run_log lines", len(logs), "ok generations", len(ok), "names", [l["name"] for l in ok])
print("frames dir:", sorted(p.name for p in frames.glob("*.png")))
