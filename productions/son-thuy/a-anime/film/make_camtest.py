#!/usr/bin/env python3
"""Build film/camtest.jpg (1600 px wide): frames at 0, 2, 4, 6 and 7.5 s of the camera test take."""
from __future__ import annotations

import subprocess
import tempfile
from pathlib import Path

from PIL import Image, ImageDraw, ImageFont

FILM = Path(__file__).resolve().parent
VIDEO = FILM / "takes" / "camtest.mp4"
OUT = FILM / "camtest.jpg"
TIMES = [0.0, 2.0, 4.0, 6.0, 7.5]
W = 1600
M, GAP, HEAD = 20, 12, 74
CELL_W = (W - 2 * M - (len(TIMES) - 1) * GAP) // len(TIMES)
CELL_H = round(CELL_W * 9 / 16)
LABEL_H = 58


def font(name, size):
    try:
        return ImageFont.truetype(str(Path("C:/Windows/Fonts") / name), size)
    except Exception:
        return ImageFont.load_default()


def main():
    tmp = Path(tempfile.mkdtemp(prefix="camtest-"))
    frames = []
    for i, t in enumerate(TIMES):
        out = tmp / f"f{i}.png"
        subprocess.run(["ffmpeg", "-y", "-v", "error", "-ss", f"{t:.3f}", "-i", str(VIDEO),
                        "-frames:v", "1", "-vf", f"scale={CELL_W}:{CELL_H}:flags=lanczos", str(out)], check=True)
        frames.append(Image.open(out).convert("RGB"))
    H = HEAD + CELL_H + LABEL_H + 16
    sheet = Image.new("RGB", (W, H), (14, 18, 23))
    d = ImageDraw.Draw(sheet)
    f_title = font("segoeuib.ttf", 26)
    f_sub = font("segoeui.ttf", 14)
    f_time = font("segoeuib.ttf", 18)
    f_note = font("segoeui.ttf", 13)
    d.rectangle((0, 0, W, 5), fill=(240, 161, 60))
    d.text((M, 16), "stfa camera test — t03 Barrel Rises: chase cam → rides the wave", font=f_title, fill=(240, 234, 220))
    d.text((M, 48), "frames at 0.0 s, 2.0 s, 4.0 s, 6.0 s and 7.5 s  ·  start + end frame  ·  1920x1080 @ 24 fps  ·  8.0 s take  ·  sheet 1600 px",
           font=f_sub, fill=(164, 176, 180))
    notes = [
        "low terraces, stilt house, rock cube in foreground; Sơn Tinh large left, Thủy Tinh small deep on wave",
        "chase passes the rising rock cubes; camera lifts toward barrel wave; Thủy Tinh on inner wall",
        "high inside the curling barrel; both fighters clash mid-air in spray, lightning behind",
        "camera drops/falls with them through the splash; wave face fills frame; lightning left",
        "end position: Thủy Tinh large in near right foreground from behind, Sơn Tinh small far left on rock",
    ]
    for i, (t, im) in enumerate(zip(TIMES, frames)):
        x = M + i * (CELL_W + GAP)
        y = HEAD
        sheet.paste(im, (x, y))
        d.rectangle((x, y, x + 68, y + 26), fill=(0, 0, 0))
        d.text((x + 7, y + 2), f"{t:.1f} s", font=f_time, fill=(255, 228, 150))
        # wrapped note (2 lines at 13 px)
        words, lines, cur = notes[i].split(), [], ""
        for w in words:
            trial = (cur + " " + w).strip()
            if d.textlength(trial, font=f_note) <= CELL_W - 4:
                cur = trial
            else:
                lines.append(cur)
                cur = w
        if cur:
            lines.append(cur)
        for j, ln in enumerate(lines[:3]):
            d.text((x, y + CELL_H + 8 + j * 16), ln, font=f_note, fill=(180, 196, 200))
    sheet.save(OUT, quality=92, optimize=True)
    print(f"Wrote {OUT} ({sheet.size[0]}x{sheet.size[1]}, {OUT.stat().st_size} bytes)")


if __name__ == "__main__":
    main()
