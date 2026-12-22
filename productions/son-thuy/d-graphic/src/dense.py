"""python dense.py out.jpg clip:start:end ... -> every frame, labelled, 8 across."""
import subprocess, sys, math
from PIL import Image, ImageDraw
F = []
for a in sys.argv[2:]:
    c, s, e = a.rsplit(":", 2); s, e = float(s), float(e)
    raw = subprocess.run(["ffmpeg", "-loglevel", "error", "-ss", str(s), "-t", str(e - s), "-i", c, "-vf", "fps=24,scale=320:180", "-f", "rawvideo", "-pix_fmt", "rgb24", "-"], capture_output=True, check=True).stdout
    for i in range(len(raw) // 172800):
        im = Image.frombytes("RGB", (320, 180), raw[i * 172800:(i + 1) * 172800]); ImageDraw.Draw(im).text((4, 3), f"{c[-6:-4]} {s + i / 24:.2f}", fill="#000"); F.append(im)
s = Image.new("RGB", (8 * 320, math.ceil(len(F) / 8) * 180))
for i, im in enumerate(F): s.paste(im, (i % 8 * 320, i // 8 * 180))
s.save(sys.argv[1], quality=86); print(len(F))
