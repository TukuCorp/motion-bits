from PIL import Image, ImageDraw, ImageFont
import pathlib

root = pathlib.Path("C:/Users/tukum/Downloads/motion-bits/productions/tuong-gioi-storyboard")
frames = root / "v9/pilot/frames"
lane = root / "v9/pilot/lanes/v9pnb3"
linh = root / "v7/lanes/v7bible/linh_sheet.png"

GREY = (128, 128, 128)


def on_grey(p):
    im = Image.open(p)
    if im.mode in ("RGBA", "LA", "P"):
        im = im.convert("RGBA")
        bg = Image.new("RGBA", im.size, GREY + (255,))
        return Image.alpha_composite(bg, im).convert("RGB")
    return im.convert("RGB")


# (label, path, crop-box fractions or None)
mains = [
    ("linh_sheet (canon ref)", linh, None),
    ("b05_start", frames / "b05_start.png", None),
    ("b05_end", frames / "b05_end.png", None),
    ("b10_start", frames / "b10_start.png", None),
    ("b10_end", frames / "b10_end.png", None),
    ("b01_bg", frames / "b01_bg.png", None),
    ("b01_linh RGBA on grey", frames / "b01_linh.png", None),
    ("b01_linh_edge200", frames / "b01_linh_edge200.png", None),
    ("b01 composite preview (lane only)", lane / "b01_composite_preview.png", None),
]
TW, TH, LH = 480, 270, 34
cols = 3
rows = 3
W, H = cols * TW, rows * (TH + LH)
sheet = Image.new("RGB", (W, H), (243, 239, 230))
d = ImageDraw.Draw(sheet)
try:
    font = ImageFont.truetype("C:/Windows/Fonts/arial.ttf", 20)
    fontb = ImageFont.truetype("C:/Windows/Fonts/arialbd.ttf", 20)
except Exception:
    font = ImageFont.load_default(); fontb = font


def tile(idx, label, im):
    c, r = idx % cols, idx // cols
    x, y = c * TW, r * (TH + LH)
    im2 = im.copy()
    im2.thumbnail((TW, TH))
    canvas = Image.new("RGB", (TW, TH), (26, 26, 26))
    canvas.paste(im2, ((TW - im2.width) // 2, (TH - im2.height) // 2))
    sheet.paste(canvas, (x, y))
    d.rectangle([x, y + TH, x + TW, y + TH + LH], fill=(26, 26, 26))
    d.text((x + 8, y + TH + 5), label, fill=(243, 239, 230), font=fontb)


for i, (lab, p, _crop) in enumerate(mains):
    tile(i, lab, on_grey(p))
out = lane / "sheet.png"
sheet.save(out)
print(out, sheet.size)
