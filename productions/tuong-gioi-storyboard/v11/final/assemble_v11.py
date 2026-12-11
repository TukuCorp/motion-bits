"""Assemble the 90.0 s Tuong Gioi v11 teaser (brief v11asm, 0 cr).

Pipeline (reusing v10 pilot / v8 patterns):
  takes (720p24) -> per-beat trims to usable ranges (v11veo + v11pveo NOTES)
  -> 1080p24 lanczos segments (+ vertical ink-blot name tags, T5)
  -> planned aftermath holds (b10/b11/b12 tails: last usable frame, slow push)
  -> b13 verse card on plate (PIL push + reveal, sparkle masked)
  -> nosubs concat (2160 frames) -> VI ASS burned 1080p + 1440p, loudnorm -14 LUFS mux.
Hard cuts only: no fades/dissolves/warps between picture segments.
"""
from __future__ import annotations

import argparse
import io
import json
import math
import random
import shutil
import subprocess
import sys
import zlib
from pathlib import Path

import numpy as np
from PIL import Image, ImageDraw, ImageFilter, ImageFont

REPO = Path("C:/Users/tukum/Downloads/motion-bits")
V = REPO / "productions/tuong-gioi-storyboard/v11"
FINAL = V / "final"
WORK = FINAL / "work"
SEG = WORK / "segments"
TAGS = WORK / "tags"
TAKES = V / "pilot/takes"
FRAMES = V / "pilot/frames"
SUBS_JSON = V / "subs/subs.json"
EN_SRT_SRC = V / "subs/subs-en.srt"
# CHANGE (t1m0, user): rejected V/audio/music-90.wav + lullaby stem. Final mix waits for
# v11music2 clean instrumental (+ SFX stem), summed then loudnormed in finals_stage.
MUSIC_WAV = V / "audio2/music-90.wav"
SFX2_WAV = V / "audio2/stem-sfx-90.wav"
SFX1_WAV = V / "audio/stem-sfx-90.wav"
V8_TOOLS = REPO / "productions/tuong-gioi-storyboard/v8/prod/tools"
TITLE_SVG = REPO / "productions/tuong-gioi-storyboard/v8/sketches/_title_paths.svg"

W, H, FPS = 1920, 1080, 24
DUR = 90.0
TOTAL_FRAMES = int(DUR * FPS)  # 2160
JADE = (47, 191, 165)

# ---------------------------------------------------------------------------
# Segment plan: beats-v11.json durations; source trims from v11veo NOTES
# (usable ranges) + v11pveo NOTES (b11). Frame-exact trims via start_frame.
# parts = [(start_s, end_s), ...] concatenated with hard cuts inside the beat.
# hold = (frame_time_s, hold_dur_s) planned aftermath hold (pushed still).
# ---------------------------------------------------------------------------
# beat, dur, parts, tag(text, x, y) | None, hold | None
PLAN = [
    ("b01", 6.0, [(1.0, 7.0)], None, None),                                   # beats [1,7]; veo usable 0-8
    ("b02", 7.0, [(0.5, 7.5)], None, None),                                   # beats [0.5,7.5]; t2 winner, no snap-back
    ("b03", 7.0, [(0.5, 7.5)], ("Cụ Rùa", 1610, 210), None),                  # beats [0.5,7.5]; usable 0-8
    ("b04", 4.0, [(2.0, 6.0)], None, None),                                   # beats [2,6]; usable 0-6, snap tail excluded
    ("b05", 5.0, [(1.3, 6.3)], None, None),                                   # usable approx 0-6.3; reset tableau from ~6.5 (beats [1.5,6.5] would end inside it)
    ("b06", 6.0, [(0.0, 4.0), (6.0, 8.0)], ("Chú Cuội", 95, 130), None),       # veo usable 0-4.0 + 6.0-8.0 (smoke blob 4-5.7 avoided); hard cut inside beat
    ("b07", 8.0, [(0.0, 8.0)], ("Thạch Sanh", 1055, 110), None),              # usable 0-8
    ("b08", 6.0, [(0.0, 6.0)], ("Chằn Tinh", 1700, 130), None),               # usable approx 0-6.5, best before ~6 (beats [1,7] ends in degraded tail)
    ("b09", 6.0, [(0.0, 6.0)], ("Sơn Tinh", 120, 90), None),                  # beats [0,6]; t2 usable 0-7.3
    ("b10", 8.0, [(0.0, 6.3)], ("Thủy Tinh", 1710, 100), (6.25, 1.7)),        # usable 0-6.3 (wave reforms ~6.7); 1.7 s pushed hold of broken-wave frame
    ("b11", 8.0, [(0.0, 4.5), (6.5, 8.0)], None, (7.95, 2.0)),                # BRIEF user-approved: 0-4.5 then cut to 6.5-8 hold (1.5 s) + 2.0 s pushed hold of end pose
    ("b11r", 4.0, [(0.0, 4.0)], None, None),                                  # beats [0,4]; usable 0-4
    ("b12", 8.0, [(0.0, 6.3)], ("Thần Kim Quy", 1720, 150), (6.25, 1.7)),     # usable 0-6.7, eye-open frame @6.3 (blob clears ~6.3, lid closes ~6.7); 1.7 s pushed hold
    # b13 rendered separately (plate card, 7.0 s)
]

ASS_HEADER = """[Script Info]
Title: Tuong Gioi v11 Subtitles
ScriptType: v4.00+
PlayResX: 1920
PlayResY: 1080
WrapStyle: 2
ScaledBorderAndShadow: yes

[V4+ Styles]
Format: Name, Fontname, Fontsize, PrimaryColour, SecondaryColour, OutlineColour, BackColour, Bold, Italic, Underline, StrikeOut, ScaleX, ScaleY, Spacing, Angle, BorderStyle, Outline, Shadow, Alignment, MarginL, MarginR, MarginV, Encoding
Style: Scrim,Noto Sans,62,&H46080A0C,&H00000000,&HFF000000,&HFF000000,0,0,0,0,100,100,0,0,1,0,0,7,0,0,0,1
Style: SubVI,Noto Sans,62,&H00FFFFFF,&H000000FF,&H00080A0C,&H78000000,-1,0,0,0,100,100,0.6,0,1,3.5,2.2,2,120,120,38,1

[Events]
Format: Layer, Start, End, Style, Name, MarginL, MarginR, MarginV, Effect, Text
"""


def run(cmd, cwd=None, capture=False):
    print("CMD:", " ".join(str(c) for c in cmd)[:300], flush=True)
    r = subprocess.run([str(c) for c in cmd], cwd=str(cwd) if cwd else None,
                       capture_output=capture, text=True, encoding="utf-8", errors="replace")
    if r.returncode != 0:
        raise RuntimeError(f"failed rc={r.returncode}: {' '.join(str(c) for c in cmd)[:300]}\n{(r.stderr or '')[-800:]}")
    return r


def ffprobe(path):
    out = run(["ffprobe", "-v", "error", "-show_entries",
               "format=duration,size:stream=codec_name,width,height,r_frame_rate,nb_frames",
               "-of", "json", path], capture=True).stdout
    return json.loads(out)


def frame_count(path):
    d = ffprobe(path)
    v = next(s for s in d["streams"] if s["codec_name"] == "h264")
    return int(v.get("nb_frames", 0)), float(d["format"]["duration"])


# ---------------------------------------------------------------------------
# Name tags (T5): vertical white type on a black ink blot.
# Brush fonts on this machine (BRUSHSCI/LCALLIG/Inkfree/Segoe Print) lack
# Vietnamese stacked glyphs (tofu verified by test renders), so tags use
# NotoSerif-BoldItalic; blot + vertical stacking carry the T5 read.
# ---------------------------------------------------------------------------
def make_tag(text, beat):
    syllables = text.split()
    font = ImageFont.truetype("C:/Windows/Fonts/NotoSerif-BoldItalic.ttf", 46)
    tmp = Image.new("RGBA", (400, 200), (0, 0, 0, 0))
    td = ImageDraw.Draw(tmp)
    maxw = 0
    for s in syllables:
        b = td.textbbox((0, 0), s, font=font)
        maxw = max(maxw, b[2] - b[0])
    line_h, pad_x, pad_y = 76, 30, 34
    cw = max(120, maxw + 2 * pad_x)
    ch = line_h * len(syllables) + 2 * pad_y
    rng = random.Random(zlib.crc32(text.encode("utf-8")))
    blot = Image.new("RGBA", (cw, ch), (0, 0, 0, 0))
    bd = ImageDraw.Draw(blot)
    for i in range(len(syllables)):
        cy = pad_y + line_h * i + line_h // 2
        cx = cw // 2 + rng.randint(-7, 7)
        rx, ry = cw // 2 - 4, int(line_h * 0.66)
        bd.ellipse((cx - rx, cy - ry, cx + rx, cy + ry), fill=(6, 8, 10, 218))
    for _ in range(14):
        cx, cy = rng.uniform(0, cw), rng.uniform(0, ch)
        rr = rng.uniform(5, 18)
        bd.ellipse((cx - rr, cy - rr * 0.7, cx + rr, cy + rr * 0.7), fill=(6, 8, 10, 150))
    blot = blot.filter(ImageFilter.GaussianBlur(4))
    d = ImageDraw.Draw(blot)
    for _ in range(46):  # ink speckles
        x, y = rng.uniform(4, cw - 4), rng.uniform(4, ch - 4)
        d.ellipse((x - 1.4, y - 1.4, x + 1.4, y + 1.4), fill=(10, 12, 14, 170))
    for i, s in enumerate(syllables):
        cy = pad_y + line_h * i + line_h // 2
        d.text((cw // 2 + 1, cy + 2), s, font=font, fill=(0, 0, 0, 190), anchor="mm")
        d.text((cw // 2, cy), s, font=font, fill=(246, 243, 234, 255), anchor="mm")
    out = TAGS / f"{beat}.png"
    blot.save(out)
    print(f"tag {beat}: {text!r} -> {out.name} {cw}x{ch}")
    return out


# ---------------------------------------------------------------------------
# Planned holds: pushed still (v9 held-beat recipe, R1: integrated frame +
# slow push). Rendered in PIL so the push is exact and warp-free.
# ---------------------------------------------------------------------------
def ease_in_out(u):
    u = max(0.0, min(1.0, u))
    return u * u * (3 - 2 * u)


def render_hold(take, at_s, dur_s, out_mp4, push=0.035):
    raw = WORK / f"_hold_{out_mp4.stem}.png"
    run(["ffmpeg", "-y", "-v", "error", "-ss", f"{at_s:.3f}", "-i", str(take),
         "-frames:v", "1", "-vf", f"scale={W}:{H}:flags=lanczos", str(raw)])
    base = Image.open(raw).convert("RGB")
    n = int(round(dur_s * FPS))
    cmd = ["ffmpeg", "-y", "-v", "error", "-f", "rawvideo", "-pix_fmt", "rgb24",
           "-s", f"{W}x{H}", "-r", str(FPS), "-i", "-",
           "-c:v", "libx264", "-preset", "medium", "-crf", "16", "-pix_fmt", "yuv420p", str(out_mp4)]
    proc = subprocess.Popen(cmd, stdin=subprocess.PIPE, stderr=subprocess.PIPE)
    assert proc.stdin is not None
    for i in range(n):
        z = 1.0 + push * ease_in_out(i / max(1, n - 1))
        if z > 1.0005:
            bw, bh = int(round(W * z)), int(round(H * z))
            big = base.resize((bw, bh), Image.Resampling.LANCZOS)
            x0, y0 = (bw - W) // 2, (bh - H) // 2
            fr = big.crop((x0, y0, x0 + W, y0 + H))
        else:
            fr = base
        proc.stdin.write(np.asarray(fr, dtype=np.uint8).tobytes())
    proc.stdin.close()
    err = (proc.stderr.read() or b"").decode("utf-8", errors="replace") if proc.stderr else ""
    rc = proc.wait()
    if rc != 0:
        raise RuntimeError(f"hold render failed rc={rc}: {err[-500:]}")
    raw.unlink(missing_ok=True)
    print(f"hold {out_mp4.name}: {n} frames from {take.name} @{at_s}s")
    return out_mp4


# ---------------------------------------------------------------------------
# b13 verse card on the plate (beats-v11: black verse card; motion_notes:
# embers drift, jade axis holds, verse + title revealed in post, no text in plate)
# ---------------------------------------------------------------------------
def render_b13(out_mp4, preview_png):
    sys.path.insert(0, str(V8_TOOLS))
    import render_s10  # v8 tools: extract_title_layers (SVG calligraphy paths)

    subs = json.loads(SUBS_JSON.read_text(encoding="utf-8"))
    verse = subs["verse_card_text"]["vi_lines"]  # 2 lines (couplet)
    title_vi = "TƯỜNG GIỚI – ĐỨA CON TRỞ VỀ"

    plate = Image.open(FRAMES / "b13_plate.png").convert("RGB")
    if plate.size != (W, H):
        plate = plate.resize((W, H), Image.Resampling.LANCZOS)
    # mask the generator sparkle (bottom-right): feathered composite of a heavily
    # blurred copy of the plate over an ellipse around the sparkle (patch-copy left seams)
    blur = plate.filter(ImageFilter.GaussianBlur(18))
    mask = Image.new("L", (W, H), 0)
    md = ImageDraw.Draw(mask)
    md.ellipse((1750 - 85, 895 - 70, 1750 + 85, 895 + 70), fill=255)
    mask = mask.filter(ImageFilter.GaussianBlur(16))
    plate = Image.composite(blur, plate, mask)

    # title calligraphy crops from the v8 SVG lockup
    layers = render_s10.extract_title_layers(TITLE_SVG)

    def crop_rgba(layer, target_h, recolor=None):
        a = np.asarray(layer).copy()
        if recolor is not None:  # SVG lockup is ink-dark for paper; plate is black -> warm white
            m = a[..., 3] > 8
            a[m, 0], a[m, 1], a[m, 2] = recolor
        ys, xs = np.where(a[..., 3] > 8)
        c = Image.fromarray(a[ys.min():ys.max() + 1, xs.min():xs.max() + 1], "RGBA")
        nw = max(1, int(round(c.width * target_h / c.height)))
        return c.resize((nw, target_h), Image.Resampling.LANCZOS)

    char1 = crop_rgba(layers["char1"], 228, recolor=(240, 236, 224))
    char2 = crop_rgba(layers["char2"], 228, recolor=(240, 236, 224))
    divider_src = crop_rgba(layers["divider"], 40, recolor=(240, 236, 224))
    seal = crop_rgba(layers["seal"], 66)

    CX, TITLE_TOP = 1020, 132
    total_w = char1.width + 26 + char2.width
    divider = divider_src.resize((total_w, max(8, int(round(divider_src.height * total_w / divider_src.width)))), Image.Resampling.LANCZOS)

    def text_layer(draw_fn):
        im = Image.new("RGBA", (W, H), (0, 0, 0, 0))
        draw_fn(ImageDraw.Draw(im))
        return im

    f_verse = ImageFont.truetype("C:/Windows/Fonts/NotoSerif-Bold.ttf", 50)
    f_sub = ImageFont.truetype("C:/Windows/Fonts/NotoSans-Bold.ttf", 30)
    v1 = text_layer(lambda d: d.text((CX, 478), verse[0], font=f_verse, fill=(242, 237, 224, 255), anchor="mm"))
    v2 = text_layer(lambda d: d.text((CX, 548), verse[1], font=f_verse, fill=(242, 237, 224, 255), anchor="mm"))

    def draw_sub(d):
        spacing = 9
        widths = [d.textlength(ch, font=f_sub) for ch in title_vi]
        total = sum(widths) + spacing * (len(title_vi) - 1)
        x = CX - total / 2
        for ch, wch in zip(title_vi, widths):
            d.text((x, 632), ch, font=f_sub, fill=(*JADE, 255), anchor="lm")
            x += wch + spacing

    sub_layer = text_layer(draw_sub)

    def paste_layer(dst, src, x, y, alpha_f):
        if alpha_f <= 0.01:
            return dst
        s = src.copy()
        a = np.asarray(s)[..., 3].astype(np.float32) * alpha_f
        aa = np.asarray(s).copy()
        aa[..., 3] = a.astype(np.uint8)
        dst.paste(Image.fromarray(aa, "RGBA"), (int(x), int(y)), Image.fromarray(aa, "RGBA"))
        return dst

    def reveal(t, t0, t1):
        return ease_in_out((t - t0) / max(0.01, t1 - t0))

    # jade glow sprite (breathing at the shell)
    glow = Image.new("RGBA", (300, 300), (0, 0, 0, 0))
    gd = ImageDraw.Draw(glow)
    for r in range(150, 0, -6):
        al = int(70 * (1 - r / 150) ** 2)
        gd.ellipse((150 - r, 150 - r, 150 + r, 150 + r), fill=(*JADE, al))
    glow = glow.filter(ImageFilter.GaussianBlur(10))

    rng = random.Random(11)
    embers = [(rng.uniform(0, W), rng.uniform(810, H), rng.uniform(10, 26), rng.uniform(-6, 6),
               rng.uniform(1.2, 2.8), rng.uniform(0, 6.28)) for _ in range(18)]

    dur_s, n = 7.0, int(7.0 * FPS)
    cmd = ["ffmpeg", "-y", "-v", "error", "-f", "rawvideo", "-pix_fmt", "rgb24",
           "-s", f"{W}x{H}", "-r", str(FPS), "-i", "-",
           "-c:v", "libx264", "-preset", "medium", "-crf", "16", "-pix_fmt", "yuv420p", str(out_mp4)]
    proc = subprocess.Popen(cmd, stdin=subprocess.PIPE, stderr=subprocess.PIPE)
    assert proc.stdin is not None
    preview_at = int(4.5 * FPS)
    for i in range(n):
        t = i / FPS
        z = 1.0 + 0.04 * ease_in_out(t / dur_s)
        if z > 1.0005:
            bw, bh = int(round(W * z)), int(round(H * z))
            big = plate.resize((bw, bh), Image.Resampling.LANCZOS)
            x0, y0 = (bw - W) // 2, (bh - H) // 2
            frame = big.crop((x0, y0, x0 + W, y0 + H)).convert("RGBA")
        else:
            frame = plate.convert("RGBA").copy()
        # breathing jade glow at shell (plate point 745,800 mapped through push)
        gx = 960 + (745 - 960) * z - 150
        gy = 540 + (800 - 540) * z - 150
        pulse = 0.62 + 0.22 * math.sin(2 * math.pi * t / 3.5)
        ga = np.asarray(glow).copy()
        ga[..., 3] = (ga[..., 3].astype(np.float32) * pulse).astype(np.uint8)
        frame.paste(Image.fromarray(ga, "RGBA"), (int(gx), int(gy)), Image.fromarray(ga, "RGBA"))
        # drifting embers along the lower edge (screen space)
        ed = ImageDraw.Draw(frame)
        for (ex, ey, vy, vx, r, ph) in embers:
            yy = ey - vy * t
            yy = 810 + ((yy - 810) % 270)
            xx = ex + vx * t + 4 * math.sin(t * 0.9 + ph)
            al = int(120 + 80 * math.sin(t * 2.2 + ph))
            ed.ellipse((xx - r, yy - r, xx + r, yy + r), fill=(255, 150, 60, max(30, min(200, al))))
        # reveals
        x_start = CX - total_w // 2
        paste_layer(frame, char1, x_start, TITLE_TOP, reveal(t, 0.6, 1.6))
        paste_layer(frame, char2, x_start + char1.width + 26, TITLE_TOP, reveal(t, 1.2, 2.2))
        paste_layer(frame, divider, x_start, TITLE_TOP + char1.height + 26, reveal(t, 1.8, 2.3))
        paste_layer(frame, v1, 0, 0, reveal(t, 2.0, 2.8))
        paste_layer(frame, v2, 0, 0, reveal(t, 2.3, 3.1))
        paste_layer(frame, sub_layer, 0, 0, reveal(t, 2.7, 3.4))
        paste_layer(frame, seal, x_start + total_w + 18, TITLE_TOP + 8, reveal(t, 3.0, 3.5))
        if i == preview_at:
            frame.convert("RGB").save(preview_png)
        proc.stdin.write(np.asarray(frame.convert("RGB"), dtype=np.uint8).tobytes())
    proc.stdin.close()
    err = (proc.stderr.read() or b"").decode("utf-8", errors="replace") if proc.stderr else ""
    rc = proc.wait()
    if rc != 0:
        raise RuntimeError(f"b13 render failed rc={rc}: {err[-500:]}")
    print(f"b13 card {out_mp4.name}: {n} frames, preview {preview_png.name}")
    return out_mp4


# ---------------------------------------------------------------------------
# Segment build (one ffmpeg per beat, tag overlay where planned)
# ---------------------------------------------------------------------------
def build_segment(beat, dur, parts, tag):
    take = TAKES / f"{beat}.mp4"
    motion_dur = sum(e - s for s, e in parts)
    expected = int(round(motion_dur * FPS))
    out = SEG / f"{beat}.mp4"
    inputs = ["-i", str(take)]
    n_inputs = 1
    if tag:
        tag_png = make_tag(tag[0], beat)
        inputs += ["-loop", "1", "-framerate", str(FPS), "-i", str(tag_png)]
        n_inputs = 2
    chains = []
    if len(parts) == 1:
        s, e = parts[0]
        sf, ef = int(round(s * FPS)), int(round(e * FPS))
        chains.append(f"[0:v]trim=start_frame={sf}:end_frame={ef},setpts=PTS-STARTPTS,"
                      f"scale={W}:{H}:flags=lanczos,setsar=1,fps={FPS}[vv]")
    else:
        chains.append(f"[0:v]split={len(parts)}" + "".join(f"[s{k}]" for k in range(len(parts))))
        labels = []
        for k, (s, e) in enumerate(parts):
            sf, ef = int(round(s * FPS)), int(round(e * FPS))
            chains.append(f"[s{k}]trim=start_frame={sf}:end_frame={ef},setpts=PTS-STARTPTS,"
                          f"scale={W}:{H}:flags=lanczos,setsar=1,fps={FPS}[p{k}]")
            labels.append(f"[p{k}]")
        chains.append("".join(labels) + f"concat=n={len(parts)}:v=1:a=0[vv]")
    if tag:
        _, tx, ty = tag
        fo = motion_dur - 0.6
        chains.append(f"[1:v]trim=end_frame={expected},setpts=PTS-STARTPTS,"
                      f"fade=t=in:st=0:d=0.75:alpha=1,fade=t=out:st={fo:.3f}:d=0.6:alpha=1,format=rgba[tt]")
        chains.append(f"[vv][tt]overlay={tx}:{ty}:eof_action=endall[vout]")
        vlabel = "[vout]"
    else:
        vlabel = "[vv]"
    chains.append(f"{vlabel}trim=end_frame={expected},setpts=PTS-STARTPTS[vfinal]")
    fc = ";".join(chains)
    run(["ffmpeg", "-y", "-v", "error", *inputs,
         "-filter_complex", fc, "-map", "[vfinal]", "-an",
         "-c:v", "libx264", "-preset", "medium", "-crf", "17", "-pix_fmt", "yuv420p",
         "-r", str(FPS), str(out)])
    nf, d = frame_count(out)
    print(f"segment {beat}: {nf} frames, {d:.3f} s (expected {expected})")
    assert nf == expected, f"{beat}: got {nf} frames, expected {expected}"
    return out


def segment_stage():
    SEG.mkdir(parents=True, exist_ok=True)
    TAGS.mkdir(parents=True, exist_ok=True)
    files = []  # ordered nosubs inputs with expected frame counts
    for beat, dur, parts, tag, hold in PLAN:
        f = build_segment(beat, dur, parts, tag)
        files.append((f, int(round(sum(e - s for s, e in parts) * FPS))))
        if hold:
            at_s, hd = hold
            hf = render_hold(TAKES / f"{beat}.mp4", at_s, hd, SEG / f"{beat}_hold.mp4")
            files.append((hf, int(round(hd * FPS))))
    b13 = render_b13(SEG / "b13.mp4", FINAL / "qa" / "b13_preview.png")
    files.append((b13, int(7.0 * FPS)))
    return files


def nosubs_stage(files):
    assert sum(n for _, n in files) == TOTAL_FRAMES, files
    inputs, chains, labels = [], [], []
    for i, (f, n) in enumerate(files):
        inputs += ["-i", str(f)]
        chains.append(f"[{i}:v]trim=end_frame={n},setpts=PTS-STARTPTS,scale={W}:{H}:flags=lanczos,setsar=1,fps={FPS}[v{i}]")
        labels.append(f"[v{i}]")
    chains.append("".join(labels) + f"concat=n={len(files)}:v=1:a=0[vout]")
    out = WORK / "tuong-gioi-v11-nosubs.mp4"
    run(["ffmpeg", "-y", "-v", "error", *inputs, "-filter_complex", ";".join(chains),
         "-map", "[vout]", "-an", "-c:v", "libx264", "-preset", "medium", "-crf", "17",
         "-pix_fmt", "yuv420p", "-r", str(FPS), "-movflags", "+faststart", str(out)])
    nf, d = frame_count(out)
    print(f"nosubs: {nf} frames, {d:.3f} s")
    assert nf == TOTAL_FRAMES
    return out


# ---------------------------------------------------------------------------
# ASS subtitles (v8 style) from subs.json; b13 verse is on the card itself.
# ---------------------------------------------------------------------------
def fmt_ass(sec):
    cs = int(round(max(0.0, sec) * 100.0))
    h, rem = divmod(cs, 360000)
    m, rem = divmod(rem, 6000)
    s, c = divmod(rem, 100)
    return f"{h}:{m:02d}:{s:02d}.{c:02d}"


def write_ass(path):
    data = json.loads(SUBS_JSON.read_text(encoding="utf-8"))
    lines = [ASS_HEADER.rstrip("\n")]
    scrim = "{\\pos(0,0)\\blur18\\fad(160,160)\\p1}m 0 895 l 1920 895 l 1920 1080 l 0 1080{\\p0}"
    for slot in data["slots"]:
        if slot.get("is_verse_card"):
            continue  # b13 text is baked on the verse card
        t0, t1 = float(slot["start"]), float(slot["end"])
        start, end = fmt_ass(t0 + 0.18), fmt_ass(max(t0 + 0.9, t1 - 0.18))
        txt = slot["vi"].replace("\r\n", "\n").replace("\n", "\\N")
        lines.append(f"Dialogue: 0,{start},{end},Scrim,,0,0,0,,{scrim}")
        lines.append(f"Dialogue: 1,{start},{end},SubVI,,0,0,0,,{{\\fad(160,160)}}{txt}")
    path.write_text("\n".join(lines) + "\n", encoding="utf-8-sig")
    print(f"ASS written: {path} ({len(lines) - 1} dialogue lines)")
    return path


# ---------------------------------------------------------------------------
# Audio: two-pass loudnorm to -14 LUFS (mux_final.py pattern, 90 s).
# ---------------------------------------------------------------------------
def loudnorm_master(src, dst, target_i=-14.0, target_tp=-2.6, target_lra=11.0):
    af_base = f"apad,atrim=0:{DUR:.3f},asetpts=PTS-STARTPTS"
    p1 = run(["ffmpeg", "-v", "info", "-i", str(src),
              "-af", f"{af_base},loudnorm=I={target_i}:TP={target_tp}:LRA={target_lra}:print_format=json",
              "-f", "null", "-"], capture=True)
    tail = p1.stderr[p1.stderr.rfind("[Parsed_loudnorm"):]
    m = json.loads(tail[tail.find("{"):tail.rfind("}") + 1])
    linear = "true" if float(m["input_tp"]) <= target_tp else "false"
    params = ":".join([f"I={target_i}", f"TP={target_tp}", f"LRA={target_lra}",
                       f"measured_I={m['input_i']}", f"measured_TP={m['input_tp']}",
                       f"measured_LRA={m['input_lra']}", f"measured_thresh={m['input_thresh']}",
                       f"offset={m['target_offset']}", f"linear={linear}"])
    run(["ffmpeg", "-y", "-v", "error", "-i", str(src),
         "-af", f"{af_base},loudnorm={params}",
         "-c:a", "pcm_s16le", "-ar", "48000", "-ac", "2", "-t", f"{DUR:.3f}", str(dst)])
    print(f"loudnorm: input I={m['input_i']} TP={m['input_tp']} -> {dst.name} (linear={linear})")
    return {"pass1": m, "linear": linear}


def finals_stage(nosubs):
    if not MUSIC_WAV.exists():
        raise FileNotFoundError(f"waiting for v11music2 deliverable: {MUSIC_WAV}")
    sfx_wav = SFX2_WAV if SFX2_WAV.exists() else SFX1_WAV
    ass = write_ass(WORK / "v11_subs.ass")
    master_wav = WORK / "music-final-master.wav"
    # final mix: clean v11music2 instrumental + SFX stem (unnormalised sum), then two-pass loudnorm
    summed = WORK / "_mix_sum.wav"
    run(["ffmpeg", "-y", "-v", "error", "-i", str(MUSIC_WAV), "-i", str(sfx_wav),
         "-filter_complex", f"[0:a]aresample=48000,aformat=sample_fmts=fltp:channel_layouts=stereo[a0];"
                            f"[1:a]aresample=48000,aformat=sample_fmts=fltp:channel_layouts=stereo[a1];"
                            f"[a0][a1]amix=inputs=2:duration=longest:normalize=0,"
                            f"apad,atrim=0:{DUR:.3f},asetpts=PTS-STARTPTS[out]",
         "-map", "[out]", "-c:a", "pcm_s16le", "-ar", "48000", "-ac", "2", str(summed)])
    ln = loudnorm_master(summed, master_wav)
    print(f"mix sources: music={MUSIC_WAV} sfx={sfx_wav}")
    vf1080 = f"ass=filename='v11_subs.ass':fontsdir='C\\:/Windows/Fonts'"
    out1080 = FINAL / "tuong-gioi-v11.mp4"
    crf, attempts = 20, []
    while True:
        run(["ffmpeg", "-y", "-v", "error", "-i", str(nosubs), "-i", str(master_wav),
             "-map", "0:v:0", "-map", "1:a:0", "-vf", vf1080,
             "-c:v", "libx264", "-preset", "slow", "-crf", str(crf), "-pix_fmt", "yuv420p", "-r", str(FPS),
             "-c:a", "aac", "-b:a", "192k", "-ar", "48000", "-ac", "2",
             "-af", f"apad,atrim=0:{DUR:.3f},asetpts=PTS-STARTPTS", "-t", f"{DUR:.3f}",
             "-movflags", "+faststart", str(out1080)], cwd=WORK)
        size = out1080.stat().st_size
        attempts.append({"crf": crf, "size_bytes": size})
        print(f"1080p crf={crf}: {size/1048576:.1f} MB")
        if size <= 50 * 1024 * 1024 or len(attempts) >= 3:
            break
        crf += 2
    vf1440 = f"scale=2560:1440:flags=lanczos,ass=filename='v11_subs.ass':fontsdir='C\\:/Windows/Fonts'"
    out1440 = FINAL / "tuong-gioi-v11-1440p.mp4"
    run(["ffmpeg", "-y", "-v", "error", "-i", str(nosubs), "-i", str(master_wav),
         "-map", "0:v:0", "-map", "1:a:0", "-vf", vf1440,
         "-c:v", "libx264", "-preset", "slow", "-crf", "16", "-pix_fmt", "yuv420p", "-r", str(FPS),
         "-c:a", "aac", "-b:a", "320k", "-ar", "48000", "-ac", "2",
         "-af", f"apad,atrim=0:{DUR:.3f},asetpts=PTS-STARTPTS", "-t", f"{DUR:.3f}",
         "-movflags", "+faststart", str(out1440)], cwd=WORK)
    print(f"1440p: {out1440.stat().st_size/1048576:.1f} MB")
    shutil.copyfile(EN_SRT_SRC, FINAL / "tuong-gioi-v11-en.srt")
    info = {"loudnorm": ln, "crf_attempts_1080": attempts, "crf_1080": crf,
            "music_src": str(MUSIC_WAV), "sfx_src": str(sfx_wav)}
    (WORK / "finals_info.json").write_text(json.dumps(info, indent=2), encoding="utf-8")
    return info


def ordered_files():
    files = []
    for beat, dur, parts, tag, hold in PLAN:
        files.append((SEG / f"{beat}.mp4", int(round(sum(e - s for s, e in parts) * FPS))))
        if hold:
            files.append((SEG / f"{beat}_hold.mp4", int(round(hold[1] * FPS))))
    files.append((SEG / "b13.mp4", int(7.0 * FPS)))
    return files


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--stage", default="all", choices=["all", "segments", "nosubs", "finals"])
    args = ap.parse_args()
    FINAL.mkdir(parents=True, exist_ok=True)
    (FINAL / "qa").mkdir(parents=True, exist_ok=True)
    if args.stage in ("all", "segments"):
        segment_stage()
    if args.stage in ("all", "nosubs"):
        nosubs_stage(ordered_files())
    if args.stage in ("all", "finals"):
        finals_stage(WORK / "tuong-gioi-v11-nosubs.mp4")
    print("DONE stage", args.stage)


if __name__ == "__main__":
    main()
