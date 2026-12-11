import pathlib
from PIL import Image, ImageDraw, ImageFont
lane = pathlib.Path(__file__).resolve().parent
frames = lane.parents[1] / "frames"
items = [
    ("b11_start v0 (old)", lane / "b11_start_v0.png"),
    ("b11_start NEW (dark / huge serpent / Linh 3-4 front)", frames / "b11_start.png"),
    ("b11_end v0 (old)", lane / "b11_end_v0.png"),
    ("b11_end NEW (aftermath of fixed start)", frames / "b11_end.png"),
]
TW, TH, LH, cols = 960, 540, 40, 2
rows = (len(items) + cols - 1) // cols
sheet = Image.new("RGB", (cols * TW, rows * (TH + LH)), (243, 239, 230))
d = ImageDraw.Draw(sheet)
fontb = ImageFont.truetype("C:/Windows/Fonts/arialbd.ttf", 24)
for i, (label, p) in enumerate(items):
    c, r = i % cols, i // cols
    x, y = c * TW, r * (TH + LH)
    im2 = Image.open(p).convert("RGB")
    t = im2.copy(); t.thumbnail((TW, TH))
    canvas = Image.new("RGB", (TW, TH), (26, 26, 26))
    canvas.paste(t, ((TW - t.width) // 2, (TH - t.height) // 2))
    sheet.paste(canvas, (x, y))
    d.rectangle([x, y + TH, x + TW, y + TH + LH], fill=(26, 26, 26))
    d.text((x + 10, y + TH + 7), label, fill=(243, 239, 230), font=fontb)
out = lane / "compare.png"
sheet.save(out)
print("compare", out, sheet.size)
for label, p in items:
    print(label, p, p.exists())
