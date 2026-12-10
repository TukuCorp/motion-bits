from PIL import Image, ImageDraw, ImageFont
import pathlib
root = pathlib.Path("C:/Users/tukum/Downloads/motion-bits/productions/tuong-gioi-storyboard")
frames = root / "v8/prod/frames"
lane = root / "v8/prod/lanes/v8nb3"
linh = root / "v7/lanes/v7bible/linh_sheet.png"
mains = [("linh_sheet (canon)", linh),
         ("s01_start", frames/"s01_start.png"), ("s01_end", frames/"s01_end.png"),
         ("s04_start", frames/"s04_start.png"), ("s04_end", frames/"s04_end.png"),
         ("s06_start", frames/"s06_start.png"), ("s06_end", frames/"s06_end.png"),
         ("s07_start", frames/"s07_start.png"), ("s07_end", frames/"s07_end.png"),
         ("s08_start", frames/"s08_start.png"), ("s08_end", frames/"s08_end.png"),
         ("s09a_start", frames/"s09a_start.png"), ("s09a_end", frames/"s09a_end.png"),
         ("s09b_start", frames/"s09b_start.png"), ("s09b_end", frames/"s09b_end.png"),
         ("s10_start POSTER", frames/"s10_start.png")]
# face crop boxes (x0,y0,x1,y1 fractions) estimated from visual inspection, 2x zoom in tile
crops = [("s01 face 2x", frames/"s01_start.png", (0.27,0.32,0.45,0.59)),
         ("s06 face 2x", frames/"s06_start.png", (0.44,0.26,0.63,0.56)),
         ("s09a face 2x", frames/"s09a_start.png", (0.24,0.30,0.45,0.61)),
         ("s09b face 2x", frames/"s09b_start.png", (0.29,0.20,0.55,0.70)),
         ("s10 face 2x", frames/"s10_start.png", (0.43,0.51,0.58,0.73))]
TW, TH, LH = 480, 270, 34
cols = 4
rows = 6  # 16 mains (4 rows) + crops row + note row
W, H = cols*TW, rows*(TH+LH)
sheet = Image.new("RGB", (W,H), (243,239,230))
d = ImageDraw.Draw(sheet)
try:
    font = ImageFont.truetype("C:/Windows/Fonts/arial.ttf", 22)
    fontb = ImageFont.truetype("C:/Windows/Fonts/arialbd.ttf", 22)
except Exception:
    font = ImageFont.load_default(); fontb = font
def tile(idx, label, im, crop=None):
    c, r = idx % cols, idx // cols
    x, y = c*TW, r*(TH+LH)
    if crop:
        w,h = im.size
        box = (int(crop[0]*w), int(crop[1]*h), int(crop[2]*w), int(crop[3]*h))
        im2 = im.crop(box)
        # fill tile preserving aspect: resize to cover
        im2 = im2.resize((TW, TH))
    else:
        im2 = im.resize((TW, TH))
    sheet.paste(im2, (x,y))
    d.rectangle([x,y+TH,x+TW,y+TH+LH], fill=(26,26,26))
    d.text((x+8,y+TH+5), label, fill=(243,239,230), font=fontb)
for i,(lab,p) in enumerate(mains):
    tile(i, lab, Image.open(p).convert("RGB"))
base = 16
for j,(lab,p,box) in enumerate(crops):
    tile(base+j, lab, Image.open(p).convert("RGB"), crop=box)
# last cell note
idx = base+len(crops); c,r = idx%cols, idx//cols; x,y=c*TW, r*(TH+LH)
d.rectangle([x,y,x+TW,y+TH+LH], fill=(47,191,165))
d.text((x+8,y+8), "v8nb3 identity sheet", fill=(26,26,26), font=fontb)
d.text((x+8,y+TH+5), "s10 center blank/text-free", fill=(243,239,230), font=font)
out = lane/"identity_sheet.png"
sheet.save(out)
print(out, sheet.size)
