#!/usr/bin/env python3
"""Make a labelled contact strip from a video at N fps (default 3) with ffmpeg + Pillow.

Usage: python -X utf8 film/make_strip.py <video> <out.png> [--fps 3] [--cols 6] [--tile-w 320] [--start S] [--end S]
"""
from __future__ import annotations

import argparse
import subprocess
from pathlib import Path

from PIL import Image, ImageDraw, ImageFont


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("video")
    ap.add_argument("out")
    ap.add_argument("--fps", type=float, default=3.0)
    ap.add_argument("--cols", type=int, default=6)
    ap.add_argument("--tile-w", type=int, default=320)
    ap.add_argument("--start", type=float, default=0.0)
    ap.add_argument("--end", type=float, default=None)
    a = ap.parse_args()

    vf = f"fps={a.fps}"
    if a.start:
        vf = f"trim=start={a.start}," + vf
    if a.end is not None:
        vf += f",trim=end={a.end - a.start}"
    vf += ",setpts=PTS-STARTPTS"
    cmd = ["ffmpeg", "-v", "error", "-i", a.video, "-vf", vf,
           "-f", "rawvideo", "-pix_fmt", "rgb24", "-"]
    p = subprocess.run(cmd, capture_output=True)
    if p.returncode != 0:
        raise SystemExit(p.stderr.decode("utf-8", "replace")[-800:])
    # probe source size via ffprobe
    pr = subprocess.run(["ffprobe", "-v", "error", "-select_streams", "v:0",
                         "-show_entries", "stream=width,height", "-of", "csv=p=0", a.video],
                        capture_output=True, text=True)
    sw, sh = [int(x) for x in pr.stdout.strip().split(",")[:2]]
    tw = a.tile_w
    th = round(tw * sh / sw)
    frame_bytes = sw * sh * 3
    n = len(p.stdout) // frame_bytes
    if n == 0:
        raise SystemExit("no frames decoded")
    cols = a.cols
    rows = (n + cols - 1) // cols
    sheet = Image.new("RGB", (cols * tw, rows * th), (10, 12, 14))
    try:
        fnt = ImageFont.truetype("C:/Windows/Fonts/segoeuib.ttf", max(11, tw // 26))
    except Exception:
        fnt = ImageFont.load_default()
    for i in range(n):
        raw = p.stdout[i * frame_bytes:(i + 1) * frame_bytes]
        im = Image.frombytes("RGB", (sw, sh), raw).resize((tw, th), Image.LANCZOS)
        d = ImageDraw.Draw(im)
        t = a.start + i / a.fps
        lab = f"{t:.2f}s"
        lw = int(d.textlength(lab, font=fnt)) + 8
        d.rectangle((4, th - (max(11, tw // 26) + 8) - 4, 4 + lw, th - 4), fill=(0, 0, 0))
        d.text((8, th - (max(11, tw // 26) + 8) - 2), lab, font=fnt, fill=(255, 228, 150))
        sheet.paste(im, ((i % cols) * tw, (i // cols) * th))
    Path(a.out).parent.mkdir(parents=True, exist_ok=True)
    sheet.save(a.out)
    print(f"Wrote {a.out}: {n} frames @ {a.fps:g} fps, {sheet.size[0]}x{sheet.size[1]}")


if __name__ == "__main__":
    main()
