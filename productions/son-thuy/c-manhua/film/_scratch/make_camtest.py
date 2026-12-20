"""film/camtest.jpg: frames at 0, 2, 4, 6 and 7.5 s of the camera-test take in one strip, 1600 px wide."""
import subprocess
import sys
from pathlib import Path

from PIL import Image, ImageDraw, ImageFont

FILM = Path(__file__).resolve().parent.parent
SRC = FILM / "takes" / "T5.mp4"
OUT = FILM / "camtest.jpg"
TMP = Path(__file__).resolve().parent / "_scratch" / "camtest_pick"
TMP.mkdir(parents=True, exist_ok=True)
for f in TMP.glob("*.png"):
    f.unlink()
TIMES = [(0.0, 0), (2.0, 48), (4.0, 96), (6.0, 144), (7.5, 180)]
TW, TH, LB, HEAD = 320, 180, 30, 54
for t, n in TIMES:
    subprocess.run(["ffmpeg", "-y", "-v", "error", "-i", str(SRC), "-vf", f"select=eq(n\\,{n}),scale={TW}:{TH}:flags=lanczos",
                    "-frames:v", "1", str(TMP / f"{n:03d}.png")], check=True)
img = Image.new("RGB", (1600, HEAD + TH + LB), (16, 12, 10))
d = ImageDraw.Draw(img)
def font(sz, bold=True):
    for name in (("segoeuib.ttf", "arialbd.ttf") if bold else ("segoeui.ttf", "arial.ttf")):
        p = Path("C:/Windows/Fonts") / name
        if p.is_file():
            return ImageFont.truetype(str(p), sz)
    return ImageFont.load_default()
d.text((8, 6), "CAMTEST  lane C (stfc)  —  take T5 (x4 mid-air), move: half-orbit around the clash", font=font(20), fill=(244, 232, 210))
d.text((8, 31), "camera opens low behind Sơn Tinh's fist  →  rises around the contact  →  ends high behind Thủy Tinh's shoulder.  frames at 0 / 2 / 4 / 6 / 7.5 s", font=font(13, False), fill=(150, 200, 200))
for i, (t, n) in enumerate(TIMES):
    p = TMP / f"{n:03d}.png"
    if not p.is_file():
        continue
    img.paste(Image.open(p).convert("RGB"), (i * TW, HEAD))
    d.text((i * TW + 6, HEAD + TH + 6), f"t = {t:.1f} s  (frame {n})", font=font(15), fill=(244, 232, 210))
img.save(OUT, "JPEG", quality=90, optimize=True)
print("wrote", OUT.relative_to(FILM.parent), img.size, OUT.stat().st_size)
