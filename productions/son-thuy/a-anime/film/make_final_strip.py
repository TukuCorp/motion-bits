#!/usr/bin/env python3
"""Build film/final-strip.jpg: 6 fps labelled contact strip of the whole final film (1920 px wide)."""
from __future__ import annotations

import argparse
import subprocess
from pathlib import Path

from PIL import Image, ImageDraw, ImageFont

FILM = Path(__file__).resolve().parent


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("video", nargs="?", default=str(FILM / "final.mp4"))
    ap.add_argument("out", nargs="?", default=str(FILM / "final-strip.jpg"))
    ap.add_argument("--fps", type=float, default=6.0)
    ap.add_argument("--cols", type=int, default=12)
    ap.add_argument("--tile-w", type=int, default=160)
    ap.add_argument("--start", type=float, default=0.0)
    ap.add_argument("--end", type=float, default=None)
    a = ap.parse_args()
    vf = f"fps={a.fps}"
    if a.start:
        vf = f"trim=start={a.start}," + vf
    if a.end is not None:
        vf += f",trim=end={a.end - a.start}"
    vf += ",setpts=PTS-STARTPTS"
    p = subprocess.run(["ffmpeg", "-v", "error", "-i", a.video, "-vf", vf, "-f", "rawvideo", "-pix_fmt", "rgb24", "-"],
                       capture_output=True)
    if p.returncode != 0:
        raise SystemExit(p.stderr.decode("utf-8", "replace")[-800:])
    pr = subprocess.run(["ffprobe", "-v", "error", "-select_streams", "v:0", "-show_entries", "stream=width,height",
                         "-of", "csv=p=0", a.video], capture_output=True, text=True)
    sw, sh = [int(x) for x in pr.stdout.strip().split(",")[:2]]
    tw = a.tile_w
    th = round(tw * sh / sw)
    fb = sw * sh * 3
    n = len(p.stdout) // fb
    if n == 0:
        raise SystemExit("no frames decoded")
    cols = a.cols
    rows = (n + cols - 1) // cols
    sheet = Image.new("RGB", (cols * tw, rows * th), (10, 12, 14))
    fs = max(10, tw // 22)
    try:
        fnt = ImageFont.truetype("C:/Windows/Fonts/segoeuib.ttf", fs)
    except Exception:
        fnt = ImageFont.load_default()
    for i in range(n):
        raw = p.stdout[i * fb:(i + 1) * fb]
        im = Image.frombytes("RGB", (sw, sh), raw).resize((tw, th), Image.LANCZOS)
        d = ImageDraw.Draw(im)
        t = a.start + i / a.fps
        lab = f"{t:.2f}s"
        lw = int(d.textlength(lab, font=fnt)) + 6
        d.rectangle((3, th - fs - 10, 3 + lw, th - 3), fill=(0, 0, 0))
        d.text((6, th - fs - 8), lab, font=fnt, fill=(255, 228, 150))
        sheet.paste(im, ((i % cols) * tw, (i // cols) * th))
    out = Path(a.out)
    out.parent.mkdir(parents=True, exist_ok=True)
    sheet.save(out, quality=90, optimize=True)
    print(f"Wrote {out}: {n} frames @ {a.fps:g} fps, {sheet.size[0]}x{sheet.size[1]}, {out.stat().st_size} bytes")


if __name__ == "__main__":
    main()
