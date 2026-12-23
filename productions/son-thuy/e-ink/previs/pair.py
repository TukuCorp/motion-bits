"""Previs beside its painted take, as frames: python pair.py OUT.jpg PREVIS.mp4 TAKE.mp4"""
import subprocess, sys, io
from PIL import Image
w, h = 640, 360; ts = [0.3, 1.2, 2.0, 2.8, 3.7]; im = Image.new("RGB", (w * 2, h * len(ts)))
for r, t in enumerate(ts):
    for c, f in enumerate(sys.argv[2:4]):
        im.paste(Image.open(io.BytesIO(subprocess.check_output(["ffmpeg", "-v", "error", "-ss", str(t), "-i", f, "-frames:v", "1", "-s", f"{w}x{h}", "-f", "image2pipe", "-c:v", "png", "-"]))), (c * w, r * h))
im.save(sys.argv[1], quality=88)
