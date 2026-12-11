import pathlib
from PIL import Image, ImageDraw, ImageFont
lane = pathlib.Path(__file__).resolve().parent
frames = lane.parents[1] / "frames"
design = lane.parents[2] / "design"
items = [
    ("b11_start - look B ink, flood wall towers above peaks", frames / "b11_start.png"),
    ("b11_end - mountain wall breaks wave, gods recoil", frames / "b11_end.png"),
    ("b07_start - Thach Sanh wind-up, Chan Tinh huge serpent", frames / "b07_start.png"),
    ("b07_end - axe strike, serpent thrown back sparking", frames / "b07_end.png"),
    ("sheet_thach_sanh - woodcutter character sheet, look B", design / "sheet_thach_sanh.png"),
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
    print(label, p.exists())
out = lane / "sheet.png"
sheet.save(out)
print("sheet", out, sheet.size)
