"""Tile PNG stills into one labelled review sheet (labels drawn in code)."""
import sys
from pathlib import Path

from PIL import Image, ImageDraw, ImageFont

files = [Path(p) for p in sys.argv[2:]]
cols = 3 if len(files) <= 9 else 4
tw = 1920 // cols
th = round(tw * 9 / 16)
rows = (len(files) + cols - 1) // cols
sheet = Image.new("RGB", (cols * tw, rows * (th + 26)), (16, 18, 24))
d = ImageDraw.Draw(sheet)
try:
    f = ImageFont.truetype("C:/Windows/Fonts/segoeuib.ttf", 18)
except OSError:
    f = ImageFont.load_default()
for i, p in enumerate(files):
    im = Image.open(p).convert("RGB").resize((tw, th), Image.Resampling.LANCZOS)
    x, y = (i % cols) * tw, (i // cols) * (th + 26)
    sheet.paste(im, (x, y))
    d.text((x + 6, y + th + 2), p.stem, font=f, fill=(240, 200, 120))
sheet.save(sys.argv[1], quality=90)
print(sys.argv[1], sheet.size, len(files))
