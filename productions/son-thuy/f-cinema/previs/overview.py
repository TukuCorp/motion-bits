"""Overview board: 4 frames of each shot, two shots a row. python overview.py out.jpg a1 a2 ..."""
import subprocess, sys
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path
from PIL import Image, ImageDraw
O = Path(__file__).resolve().parent / "out"; W, H, N = 240, 135, 4
def strip(s):
    raw = subprocess.run(["ffmpeg", "-v", "error", "-i", str(O / f"{s}.mp4"), "-vf", f"scale={W}:{H}", "-f", "rawvideo", "-pix_fmt", "rgb24", "-"], capture_output=True, check=True).stdout
    n = len(raw) // (W * H * 3); im = Image.new("RGB", (W * N, H))
    for c in range(N):
        i = round((n - 1) * c / (N - 1)); f = Image.frombytes("RGB", (W, H), raw[i * W * H * 3:(i + 1) * W * H * 3]); ImageDraw.Draw(f).text((4, 3), f"{s} {i / 24:.2f}", fill="yellow"); im.paste(f, (c * W, 0))
    return im
ids = sys.argv[2:]
with ThreadPoolExecutor(6) as x: rows = list(x.map(strip, ids))
b = Image.new("RGB", (W * N * 2 + 8, H * ((len(ids) + 1) // 2)))
for i, r in enumerate(rows): b.paste(r, (i % 2 * (W * N + 8), i // 2 * H))
b.save(sys.argv[1], quality=86)
