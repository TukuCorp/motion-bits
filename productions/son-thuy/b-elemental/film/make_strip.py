"""Contact strip from a rendered video, labelled with timestamps, 1600 px wide.

Run (from productions/son-thuy/b-elemental):
  python -X utf8 film/make_strip.py film/final.mp4 --fps 2 --out film/final-strip.jpg
  python -X utf8 film/make_strip.py film/final.mp4 --fps 6 --out film/_test/final-strip-6fps.jpg
  python -X utf8 film/make_strip.py film/takes/t07-summit-throw.mp4 --times 0,2,4,6,7.5 --out film/camtest.jpg
"""
import argparse
import shutil
import subprocess
import tempfile
from pathlib import Path

from PIL import Image, ImageDraw, ImageFont

W = 1600
PAD = 10
GAP = 6
COLS = 8
BG = (18, 21, 22)
INK = (238, 228, 208)
ACCENT = (201, 143, 74)
SUB = (176, 186, 178)


def font(size, bold=False):
    for name in (("segoeuib.ttf" if bold else "segoeui.ttf"),
                 ("arialbd.ttf" if bold else "arial.ttf")):
        try:
            return ImageFont.truetype(name, size)
        except OSError:
            continue
    return ImageFont.load_default()


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("video")
    ap.add_argument("--fps", type=float, default=2.0)
    ap.add_argument("--times", default=None, help="comma list of exact times in seconds (overrides --fps)")
    ap.add_argument("--out", required=True)
    ap.add_argument("--cols", type=int, default=None)
    ap.add_argument("--width", type=int, default=W)
    ap.add_argument("--title", default=None)
    args = ap.parse_args()

    video = Path(args.video).resolve()
    out = Path(args.out).resolve()
    out.parent.mkdir(parents=True, exist_ok=True)
    times = None
    if args.times:
        times = [float(x) for x in args.times.split(",")]
        cols = args.cols or len(times)
    else:
        cols = args.cols or COLS
    tile_w = (args.width - 2 * PAD - (cols - 1) * GAP) // cols
    tile_h = round(tile_w * 9 / 16)

    tmp = Path(tempfile.mkdtemp(prefix="strip_", dir=str(out.parent)))
    try:
        if times is not None:
            labels = []
            for i, t in enumerate(times):
                dst = tmp / f"f_{i:05d}.png"
                r = subprocess.run(["ffmpeg", "-nostdin", "-y", "-v", "error", "-ss", f"{t:.3f}", "-i", str(video),
                                    "-frames:v", "1", "-vf", f"scale={tile_w}:{tile_h}:flags=lanczos", str(dst)],
                                   capture_output=True, text=True)
                if r.returncode != 0 or not dst.exists():
                    raise SystemExit(f"ffmpeg failed at {t}s: {r.stderr[-500:]}")
                labels.append(f"{t:g} s")
            frames = sorted(tmp.glob("f_*.png"))
        else:
            r = subprocess.run(
                ["ffmpeg", "-nostdin", "-y", "-v", "error", "-i", str(video),
                 "-vf", f"fps={args.fps},scale={tile_w}:{tile_h}:flags=lanczos", "-q:v", "2",
                 str(tmp / "f_%05d.jpg")],
                capture_output=True, text=True)
            if r.returncode != 0:
                raise SystemExit("ffmpeg failed: " + r.stderr[-800:])
            frames = sorted(tmp.glob("f_*.jpg"))
            labels = [f"{i / args.fps:.2f} s" for i in range(len(frames))]
        if not frames:
            raise SystemExit("no frames extracted")
        rows = (len(frames) + cols - 1) // cols
        lab_h = 22
        head_h = 40 if args.title else 0
        H = head_h + PAD + rows * (tile_h + lab_h + GAP) + PAD
        img = Image.new("RGB", (args.width, H), BG)
        d = ImageDraw.Draw(img)
        if args.title:
            d.text((PAD, 10), args.title, font=font(18, True), fill=INK)
        for i, f in enumerate(frames):
            r_, c_ = divmod(i, cols)
            x = PAD + c_ * (tile_w + GAP)
            y = head_h + PAD + r_ * (tile_h + lab_h + GAP)
            img.paste(Image.open(f).convert("RGB"), (x, y))
            d.text((x + 2, y + tile_h + 4), labels[i], font=font(16, True), fill=ACCENT)
        img.save(out, quality=90, optimize=True)
        print(f"wrote {out}  {img.width}x{img.height}  {len(frames)} frames from {video.name}")
    finally:
        shutil.rmtree(tmp, ignore_errors=True)


if __name__ == "__main__":
    main()
