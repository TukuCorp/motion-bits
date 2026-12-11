import pathlib
from PIL import Image, ImageDraw, ImageFont

lane = pathlib.Path(__file__).resolve().parent
frames = lane.parents[1] / "frames"
beats = ["b01", "b02", "b03", "b04", "b05", "b06", "b07", "b08", "b09", "b10", "b11", "b11r", "b12"]
TW, TH, LH = 720, 405, 32
rows = len(beats) + 1  # + b13 plate row (single wide cell spanning both cols visually via two copies? use one wide thumb)
W = TW * 2
H = rows * (TH + LH)
sheet = Image.new("RGB", (W, H), (243, 239, 230))
d = ImageDraw.Draw(sheet)
fontb = ImageFont.truetype("C:/Windows/Fonts/arialbd.ttf", 20)

def paste_thumb(p, x, y, w=TW, h=TH):
    im2 = Image.open(p).convert("RGB")
    t = im2.copy()
    t.thumbnail((w, h))
    canvas = Image.new("RGB", (w, h), (26, 26, 26))
    canvas.paste(t, ((w - t.width) // 2, (h - t.height) // 2))
    sheet.paste(canvas, (x, y))

for ri, b in enumerate(beats):
    y = ri * (TH + LH)
    paste_thumb(frames / f"{b}_start.png", 0, y)
    paste_thumb(frames / f"{b}_end.png", TW, y)
    d.rectangle([0, y + TH, W, y + TH + LH], fill=(26, 26, 26))
    d.text((10, y + TH + 6), f"{b}  start (left)  |  end (right)  --  look B keyframes v11keys", fill=(243, 239, 230), font=fontb)
    print(b, "ok")

y = len(beats) * (TH + LH)
paste_thumb(frames / "b13_plate.png", 0, y, w=W, h=TH)
d.rectangle([0, y + TH, W, y + TH + LH], fill=(26, 26, 26))
d.text((10, y + TH + 6), "b13  verse-card background plate (wide)", fill=(243, 239, 230), font=fontb)
print("b13_plate ok")

out = lane / "contact.png"
sheet.convert("P", palette=Image.ADAPTIVE, colors=256).save(out, optimize=True)
print("contact", out, sheet.size, out.stat().st_size)
# temp halves for inspection
half = sheet.height // 2
sheet.crop((0, 0, sheet.width, half)).save("C:/Users/tukum/AppData/Local/Temp/v11keys_contact_top.png")
sheet.crop((0, half, sheet.width, sheet.height)).save("C:/Users/tukum/AppData/Local/Temp/v11keys_contact_bottom.png")
print("halves done")
