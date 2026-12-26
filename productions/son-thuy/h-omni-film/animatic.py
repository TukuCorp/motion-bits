"""Timed animatic and one-look board for the short film plan. Free: stills, plus picture and sound from takes already paid for.

  python -X utf8 productions/son-thuy/h-omni-film/animatic.py   -> animatic.mp4 and board.jpg beside this file
"""
import subprocess, sys
from pathlib import Path
import numpy as np
from PIL import Image, ImageDraw, ImageFont

H = Path(__file__).resolve().parent
sys.path.insert(0, str(H.parents[2] / "scripts"))
import motion_check  # noqa: E402

TAKES, FPS, W, HT = H.parent / "g-omni-test/takes", 24, 1280, 720
# name, seconds in the cut, second at which the closing picture takes over, what happens, where the picture comes from
SHOTS = [
    ("1-flood", 5, None, "The flood climbs the posts of the house", "already paid"),
    ("2-thuy-calls", 7, 3.0, "Thủy Tinh lifts his arms, the water rises behind him", "new take"),
    ("3-strike", 4, 1.2, "One strike: the water breaks on Sơn Tinh's forearms", "new take"),
    ("4-pushed-back", 6, 2.5, "He is pushed back, slides, and stops", "new take"),
    ("5-rock-rises", 8, 2.0, "He stamps once, the rock lifts him out of the flood", "new take"),
    ("6-house-rises", 8, 2.5, "The hill lifts the house high above the water", "new take"),
]
# clip, from, seconds, at which second of the film, loudness
SOUND = [("flood", 0, 9.5, 0, 1.2), ("flood", 2, 7, 5.5, 1.8), ("clash", 1.22, 4, 12, 1.0), ("clash", 3.6, 4.4, 16, 0.8), ("chain", 2.45, 0.9, 20.9, 0.7),
         ("chain", 0.54, 7.4, 22, 1.0), ("chain", 2.9, 4.5, 31.8, 0.5), ("flood", 0, 5, 33, 0.8)]
FONT = "C:/Windows/Fonts/segoeui.ttf"


def picture(path):
    return Image.open(path).convert("RGB").resize((W, HT), Image.LANCZOS)


def label(im, k, t):
    """The strip under the picture is for reading the plan; it is not part of the film."""
    name, secs, _, text, source = SHOTS[k]
    out = Image.new("RGB", (W, HT + 72), "#14181c")
    out.paste(im, (0, 0))
    d = ImageDraw.Draw(out)
    d.text((24, HT + 16), f"{k + 1}  {text}", fill="#ffffff", font=ImageFont.truetype(FONT, 28))
    d.text((W - 24, HT + 18), f"{t:.1f} / {secs} s   {source}", fill="#a9b4bd", font=ImageFont.truetype(FONT, 22), anchor="ra")
    d.rectangle((0, HT, round(W * t / secs), HT + 4), fill="#58b7b0")
    return out


def frames():
    flood = motion_check.frames(TAKES / "flood.mp4", W, HT)
    for k, (name, secs, turn, *_) in enumerate(SHOTS):
        if turn is not None:
            a, b = picture(H / f"{name}.png"), picture(H / f"ends/{name}.png")
        for i in range(secs * FPS):
            t = i / FPS
            im = Image.fromarray(flood[i]) if turn is None else a if t < turn else b if t > turn + 0.25 else Image.blend(a, b, (t - turn) / 0.25)
            yield label(im, k, t)


def film(out):
    total = sum(s[1] for s in SHOTS)
    cmd = ["ffmpeg", "-y", "-loglevel", "error", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{HT + 72}", "-r", str(FPS), "-i", "-"]
    for clip, *_ in SOUND:
        cmd += ["-i", str(TAKES / f"{clip}.mp4")]
    g = [f"[{n + 1}:a]atrim={at0}:{at0 + d},asetpts=PTS-STARTPTS,afade=t=in:d=0.15,afade=t=out:st={d - 0.4}:d=0.4,volume={v},adelay={round(at * 1000)}:all=1[s{n}]" for n, (_, at0, d, at, v) in enumerate(SOUND)]
    g.append("".join(f"[s{n}]" for n in range(len(SOUND))) + f"amix=inputs={len(SOUND)}:normalize=0:duration=longest,apad,atrim=0:{total},alimiter=limit=0.8:level=disabled[a]")
    p = subprocess.Popen(cmd + ["-filter_complex", ";".join(g), "-map", "0:v", "-map", "[a]", "-c:v", "libx264", "-crf", "18", "-pix_fmt", "yuv420p", "-c:a", "aac", "-movflags", "+faststart", str(out)], stdin=subprocess.PIPE)
    for f in frames():
        p.stdin.write(np.asarray(f).tobytes())
    p.stdin.close()
    if p.wait():
        raise SystemExit("ffmpeg failed")


def board(out):
    """Six rows: number and action, first picture, last picture."""
    tw, th, pad, left = 560, 315, 14, 420
    s = Image.new("RGB", (left + 2 * (tw + pad) + pad, 6 * (th + pad) + pad), "#14181c")
    d, big, small = ImageDraw.Draw(s), ImageFont.truetype(FONT, 30), ImageFont.truetype(FONT, 24)
    flood = motion_check.frames(TAKES / "flood.mp4", W, HT)
    at = 0
    for k, (name, secs, turn, text, source) in enumerate(SHOTS):
        y = pad + k * (th + pad)
        d.text((pad + 6, y), f"{k + 1}", fill="#58b7b0", font=ImageFont.truetype(FONT, 56))
        line, row = "", 0
        for word in [*text.split(), None]:
            if word is None or d.textlength(f"{line} {word}", font=big) > left - 40:
                d.text((pad + 6, y + 78 + row * 38), line, fill="#ffffff", font=big)
                line, row = word or "", row + 1
            else:
                line = f"{line} {word}".strip()
        d.text((pad + 6, y + th - 66), f"{at}-{at + secs} s\n{source}{'' if turn is None else ', 30 credits'}", fill="#a9b4bd", font=small)
        pair = [Image.fromarray(flood[0]), Image.fromarray(flood[secs * FPS - 1])] if turn is None else [picture(H / f"{name}.png"), picture(H / f"ends/{name}.png")]
        for c, im in enumerate(pair):
            s.paste(im.resize((tw, th), Image.LANCZOS), (left + c * (tw + pad), y))
        at += secs
    s.save(out, quality=88)


if __name__ == "__main__":
    board(H / "board.jpg")
    film(H / "animatic.mp4")
    print(H / "animatic.mp4", H / "board.jpg")
