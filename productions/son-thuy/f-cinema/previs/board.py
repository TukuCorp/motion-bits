"""Contact board: 5 frames of every pilot shot -> out/board.jpg; also joins them -> out/previs.mp4"""
import subprocess, sys
from pathlib import Path
from PIL import Image, ImageDraw
O = Path(__file__).resolve().parent / "out"; ids = sys.argv[1:]
W, H = 400, 225; sheet = Image.new("RGB", (W * 5, H * len(ids)))
for r, s in enumerate(ids):
    n = int(subprocess.check_output(["ffprobe", "-v", "error", "-select_streams", "v", "-count_packets", "-show_entries", "stream=nb_read_packets", "-of", "csv=p=0", str(O / f"{s}.mp4")]).strip().strip(b","))
    for c in range(5):
        i = round((n - 1) * c / 4); raw = subprocess.check_output(["ffmpeg", "-v", "error", "-i", str(O / f"{s}.mp4"), "-vf", f"select=eq(n\\,{i}),scale={W}:{H}", "-frames:v", "1", "-f", "rawvideo", "-pix_fmt", "rgb24", "-"])
        im = Image.frombytes("RGB", (W, H), raw); ImageDraw.Draw(im).text((5, 4), f"{s} {i/24:.2f}", fill="yellow"); sheet.paste(im, (c * W, r * H))
sheet.save(O / "board.jpg", quality=85)
(O / "list.txt").write_text("".join(f"file '{s}.mp4'\n" for s in ids)); subprocess.run(["ffmpeg", "-y", "-v", "error", "-f", "concat", "-i", str(O / "list.txt"), "-c", "copy", str(O / "previs.mp4")], check=True)
