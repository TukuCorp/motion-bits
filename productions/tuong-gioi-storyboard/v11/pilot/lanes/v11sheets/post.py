import pathlib, subprocess, sys, json
import cv2
import numpy as np
from PIL import Image, ImageDraw, ImageFont

root = pathlib.Path("C:/Users/tukum/Downloads/motion-bits")
base = root / "productions/tuong-gioi-storyboard"
lane = base / "v11/pilot/lanes/v11sheets"
frames = base / "v11/pilot/frames"
design = base / "v11/design"

def load_rgb(p):
    x = cv2.imdecode(np.fromfile(str(p), dtype=np.uint8), cv2.IMREAD_COLOR)
    return cv2.cvtColor(x, cv2.COLOR_BGR2RGB)

# measurement aids for final b11 pair (lane only)
font22 = ImageFont.truetype("C:/Windows/Fonts/arialbd.ttf", 22)
for nm in ("b11_start", "b11_end"):
    im = load_rgb(frames / f"{nm}.png")
    pil = Image.fromarray(im)
    d = ImageDraw.Draw(pil)
    for yy in range(0, 1081, 54):
        d.line([(0, yy), (1920, yy)], fill=(255, 60, 60), width=1)
        d.text((8, yy + 2), f"y{yy//54*5}%", fill=(255, 255, 0), font=font22)
    for xx in range(0, 1921, 192):
        d.line([(xx, 0), (xx, 1080)], fill=(60, 140, 255), width=1)
        d.text((xx + 4, 8), f"x{xx//192*10}%", fill=(255, 255, 0), font=font22)
    pil.resize((960, 540)).save(lane / f"measure_{nm}.png")
    print("measure aid", nm)

# contact sheet: 2 god sheets + old golem pair + new b11 pair, labelled
mains = [
    ("sheet_son_tinh", design / "sheet_son_tinh.png"),
    ("sheet_thuy_tinh", design / "sheet_thuy_tinh.png"),
    ("b11_start_golem (old)", lane / "b11_start_golem.png"),
    ("b11_end_golem (old)", lane / "b11_end_golem.png"),
    ("b11_start (new, serpent)", frames / "b11_start.png"),
    ("b11_end (new, serpent)", frames / "b11_end.png"),
]
TW, TH, LH, cols = 640, 360, 36, 3
rows = (len(mains) + cols - 1) // cols
sheet = Image.new("RGB", (cols * TW, rows * (TH + LH)), (243, 239, 230))
d = ImageDraw.Draw(sheet)
fontb = ImageFont.truetype("C:/Windows/Fonts/arialbd.ttf", 22)

def tile(idx, label, p):
    c, r = idx % cols, idx // cols
    x, y = c * TW, r * (TH + LH)
    im2 = Image.open(p).convert("RGB")
    t = im2.copy(); t.thumbnail((TW, TH))
    canvas2 = Image.new("RGB", (TW, TH), (26, 26, 26))
    canvas2.paste(t, ((TW - t.width) // 2, (TH - t.height) // 2))
    sheet.paste(canvas2, (x, y))
    d.rectangle([x, y + TH, x + TW, y + TH + LH], fill=(26, 26, 26))
    d.text((x + 10, y + TH + 6), label, fill=(243, 239, 230), font=fontb)

for i, (lab_, p) in enumerate(mains):
    tile(i, lab_, p)
out = lane / "sheet.png"
sheet.save(out)
print("sheet", out, sheet.size)

print("\n== FINAL CHECK ==")
for p in (design / "sheet_son_tinh.png", design / "sheet_thuy_tinh.png", frames / "b11_start.png", frames / "b11_end.png"):
    x = cv2.imdecode(np.fromfile(str(p), dtype=np.uint8), cv2.IMREAD_UNCHANGED)
    print(p.name, x.shape, "exists", p.exists())
r = subprocess.run([sys.executable, "-X", "utf8", str(base / "runs/tools/pose_check.py"),
                    str(frames / "b11_start.png"), str(frames / "b11_end.png")], capture_output=True, text=True, encoding="utf-8")
print("POSE", r.stdout.strip(), "rc", r.returncode)
logs = [json.loads(l) for l in (lane / "run_log.jsonl").read_text(encoding="utf-8").splitlines() if l.strip()]
ok = [l for l in logs if l.get("outcome") == "ok"]
print("run_log lines", len(logs), "ok generations", len(ok), "names", [l["name"] for l in ok])
print("balance_log:", (lane / "balance_log.jsonl").read_text(encoding="utf-8").strip().splitlines()[-1] if (lane / "balance_log.jsonl").exists() else "none")
print("frames dir:", sorted(p.name for p in frames.glob("*.png")))
print("design sheets:", sorted(p.name for p in design.glob("sheet_*.png")))
