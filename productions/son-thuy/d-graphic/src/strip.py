"""python strip.py clip.mp4 [fps] -> clip.strip.jpg, timed frames, 6 across."""
import subprocess, sys, io, math
from PIL import Image, ImageDraw
src, fps = sys.argv[1], float(sys.argv[2]) if len(sys.argv) > 2 else 4
raw = subprocess.run(["ffmpeg", "-loglevel", "error", "-i", src, "-vf", f"fps={fps},scale=320:180", "-f", "rawvideo", "-pix_fmt", "rgb24", "-"], capture_output=True, check=True).stdout
n = len(raw) // (320 * 180 * 3); cols = 6
s = Image.new("RGB", (cols * 320, math.ceil(n / cols) * 180))
for i in range(n):
    im = Image.frombytes("RGB", (320, 180), raw[i * 172800:(i + 1) * 172800]); ImageDraw.Draw(im).text((5, 4), f"{i / fps:.2f}", fill="#000")
    s.paste(im, (i % cols * 320, i // cols * 180))
s.save(src.rsplit(".", 1)[0] + ".strip.jpg", quality=88); print(n)
