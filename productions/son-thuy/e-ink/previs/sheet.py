"""Contact sheet: python sheet.py OUT.jpg COLS s01 s02 ... -> COLS evenly spaced frames per shot, one shot per row."""
import subprocess, sys, io
from pathlib import Path
from PIL import Image, ImageDraw
H = Path(__file__).resolve().parent / "out"; out, cols, ids = sys.argv[1], int(sys.argv[2]), sys.argv[3:]
w, h = 384, 216; sheet = Image.new("RGB", (cols * w, len(ids) * h))
for r, s in enumerate(ids):
    f = H / f"{s}.mp4"; d = float(subprocess.check_output(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", str(f)]))
    for c in range(cols):
        t = d * (c + 0.5) / cols
        im = Image.open(io.BytesIO(subprocess.check_output(["ffmpeg", "-v", "error", "-ss", f"{t:.3f}", "-i", str(f), "-frames:v", "1", "-s", f"{w}x{h}", "-f", "image2pipe", "-c:v", "png", "-"])))
        ImageDraw.Draw(im).text((5, 4), f"{s} {t:.1f}", fill="#fff"); sheet.paste(im, (c * w, r * h))
sheet.save(out, quality=86)
