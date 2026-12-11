"""Assemble v9 pilot: b01 (2.5D parallax + name tag, 7.0s) + b05 (Veo) + b10 (Veo) -> 1080p24 silent MP4."""
import argparse, math, pathlib, random, subprocess, sys
import numpy as np
from PIL import Image, ImageDraw, ImageFilter, ImageFont

ROOT = pathlib.Path("productions/tuong-gioi-storyboard/v9/pilot")
FRAMES = ROOT / "frames"
TAKES = ROOT / "takes"
W, H, FPS = 1920, 1080, 24


def load_font(size):
    for p in (
        "C:/Windows/Fonts/timesbd.ttf",
        "C:/Windows/Fonts/georgia.ttf",
        "C:/Windows/Fonts/arialbd.ttf",
    ):
        if pathlib.Path(p).exists():
            return ImageFont.truetype(p, size)
    return ImageFont.load_default()


def prep_linh(linh_path):
    im = Image.open(linh_path).convert("RGBA")
    arr = np.array(im, dtype=np.float32)
    # Mask out bottom-right Flow sparkle
    arr[880:, 1650:, 3] = 0.0
    # Warm torchlight integration: darken overall, keep jade glow (#2fbfa5) slightly brighter
    r, g, b, a = arr[..., 0], arr[..., 1], arr[..., 2], arr[..., 3]
    jade = np.clip((g - r) / 80.0, 0.0, 1.0)
    arr[..., 0] = np.clip(r * (0.68 + 0.15 * jade), 0, 255)
    arr[..., 1] = np.clip(g * (0.63 + 0.28 * jade), 0, 255)
    arr[..., 2] = np.clip(b * (0.56 + 0.30 * jade), 0, 255)
    clean = Image.fromarray(arr.astype(np.uint8), "RGBA")
    bbox = clean.getbbox()
    if bbox:
        clean = clean.crop(bbox)
    # Scale to ~58% of frame height so Linh fits the table scale
    target_h = int(H * 0.62)
    target_w = int(clean.width * (target_h / clean.height))
    return clean.resize((target_w, target_h), Image.Resampling.LANCZOS)


def make_name_tag():
    # Glowing calligraphic-style vertical badge matching reference clip look
    tag = Image.new("RGBA", (260, 160), (0, 0, 0, 0))
    glow = Image.new("RGBA", (260, 160), (0, 0, 0, 0))
    gd = ImageDraw.Draw(glow)
    gd.ellipse((30, 25, 230, 135), fill=(47, 191, 165, 90))
    glow = glow.filter(ImageFilter.GaussianBlur(18))
    tag.alpha_composite(glow)
    d = ImageDraw.Draw(tag)
    font = load_font(54)
    text = "Linh"
    tb = d.textbbox((0, 0), text, font=font)
    tw, th = tb[2] - tb[0], tb[3] - tb[1]
    tx, ty = (260 - tw) // 2, (160 - th) // 2 - 6
    # Subtle dark shadow + bright ivory-blue text
    d.text((tx + 2, ty + 2), text, font=font, fill=(8, 12, 16, 220))
    d.text((tx, ty), text, font=font, fill=(232, 240, 248, 255))
    return tag


def render_b01(out_mp4, dur=7.0):
    bg = Image.open(FRAMES / "b01_bg.png").convert("RGB")
    # Mask bottom-right sparkle on bg by gently darkening/cloning a tiny patch
    bg_arr = np.array(bg)
    bg_arr[950:1040, 1780:1870] = bg_arr[950:1040, 1680:1770]
    bg = Image.fromarray(bg_arr)

    linh = prep_linh(FRAMES / "b01_linh.png")
    tag = make_name_tag()

    rng = random.Random(42)
    embers = [
        (rng.uniform(180, 560), rng.uniform(220, 820), rng.uniform(18, 45), rng.uniform(1.8, 4.2), rng.uniform(0, 6.28))
        for _ in range(22)
    ]

    # Pre-build subtle vignette mask
    yy, xx = np.mgrid[0:H, 0:W]
    nx = (xx - W * 0.5) / (W * 0.5)
    ny = (yy - H * 0.5) / (H * 0.5)
    vig = np.clip(1.0 - 0.35 * (nx * nx + ny * ny), 0.55, 1.0).astype(np.float32)
    left_mask = np.clip(1.0 - xx / (W * 0.55), 0.0, 1.0).astype(np.float32)

    cmd = [
        "ffmpeg", "-y", "-hide_banner", "-loglevel", "error",
        "-f", "rawvideo", "-vcodec", "rawvideo", "-pix_fmt", "rgb24",
        "-s", f"{W}x{H}", "-r", str(FPS), "-i", "-",
        "-c:v", "libx264", "-preset", "medium", "-crf", "18", "-pix_fmt", "yuv420p",
        str(out_mp4),
    ]
    proc = subprocess.Popen(cmd, stdin=subprocess.PIPE)
    n_frames = int(round(dur * FPS))

    for i in range(n_frames):
        t = i / FPS
        u = i / max(1, n_frames - 1)
        # Smooth ease-in-out
        e = u * u * (3 - 2 * u)

        # 1. Background slow push-in (1.00 -> 1.05) toward table/right-center
        bg_z = 1.0 + 0.05 * e
        bw, bh = int(round(W * bg_z)), int(round(H * bg_z))
        bg_s = bg.resize((bw, bh), Image.Resampling.BILINEAR)
        cx = int((bw - W) * 0.56)
        cy = int((bh - H) * 0.52)
        frame = bg_s.crop((cx, cy, cx + W, cy + H)).convert("RGBA")

        # 2. Foreground Linh: slightly faster push-in (1.00 -> 1.085) + rightward parallax
        lz = 1.0 + 0.085 * e
        lw, lh = int(round(linh.width * lz)), int(round(linh.height * lz))
        linh_s = linh.resize((lw, lh), Image.Resampling.BILINEAR)
        # Position on foreground right, leaning toward table center
        lx = int(W * 0.62 - lw * 0.45 + 22 * e)
        ly = int(H * 0.94 - lh + 10 * e)
        frame.alpha_composite(linh_s, (lx, ly))

        # 3. Drifting torch embers on left
        ed = ImageDraw.Draw(frame, "RGBA")
        for ex0, ey0, spd, rad, ph in embers:
            ey = (ey0 - spd * t) % 720 + 140
            ex = ex0 + math.sin(t * 2.1 + ph) * 14.0
            alpha = int(130 + 90 * math.sin(t * 5.0 + ph))
            ed.ellipse((ex - rad, ey - rad, ex + rad, ey + rad), fill=(245, 165, 72, max(0, min(255, alpha))))

        # 4. Name tag "Linh" (fade in 0.9-1.5s, hold, fade out 4.2-4.8s)
        if 0.9 <= t <= 4.8:
            if t < 1.5:
                ta = (t - 0.9) / 0.6
            elif t > 4.2:
                ta = (4.8 - t) / 0.6
            else:
                ta = 1.0
            if ta > 0.01:
                t_im = tag.copy()
                t_arr = np.array(t_im)
                t_arr[..., 3] = (t_arr[..., 3].astype(np.float32) * ta).astype(np.uint8)
                frame.alpha_composite(Image.fromarray(t_arr, "RGBA"), (1460, 260))

        # 5. Subtle torch flicker on left + vignette
        flick = 1.0 + 0.035 * math.sin(t * 9.3) + 0.02 * math.sin(t * 17.7)
        rgb = np.array(frame.convert("RGB"), dtype=np.float32)
        mod = vig * (1.0 + (flick - 1.0) * left_mask)
        rgb = np.clip(rgb * mod[..., None], 0, 255).astype(np.uint8)
        proc.stdin.write(rgb.tobytes())

    proc.stdin.close()
    rc = proc.wait()
    if rc != 0:
        raise RuntimeError(f"ffmpeg b01 failed rc={rc}")


def norm_veo(src_mp4, dst_mp4, max_dur=8.0):
    subprocess.run([
        "ffmpeg", "-y", "-hide_banner", "-loglevel", "error",
        "-i", str(src_mp4), "-t", str(max_dur),
        "-vf", f"scale={W}:{H}:flags=lanczos,fps={FPS}",
        "-an", "-c:v", "libx264", "-preset", "medium", "-crf", "18", "-pix_fmt", "yuv420p",
        str(dst_mp4),
    ], check=True)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--b01-only", action="store_true")
    args = ap.parse_args()

    b01_mp4 = ROOT / "b01_parallax.mp4"
    render_b01(b01_mp4, dur=7.0)
    print("rendered", b01_mp4)
    if args.b01_only:
        subprocess.run([
            "ffmpeg", "-y", "-hide_banner", "-loglevel", "error",
            "-i", str(b01_mp4), "-vf", "fps=1/1.5,scale=480:-1,tile=5x1",
            "-frames:v", "1", str(ROOT / "b01_strip.png"),
        ], check=True)
        return

    b05_norm = ROOT / "b05_1080.mp4"
    b10_norm = ROOT / "b10_1080.mp4"
    norm_veo(TAKES / "b05.mp4", b05_norm, 8.0)
    norm_veo(TAKES / "b10.mp4", b10_norm, 8.0)

    lst = ROOT / "concat.txt"
    lst.write_text(
        f"file '{b01_mp4.resolve().as_posix()}'\n"
        f"file '{b05_norm.resolve().as_posix()}'\n"
        f"file '{b10_norm.resolve().as_posix()}'\n",
        encoding="utf-8",
    )
    out = ROOT / "tuong-gioi-v9-pilot.mp4"
    subprocess.run([
        "ffmpeg", "-y", "-hide_banner", "-loglevel", "error",
        "-f", "concat", "-safe", "0", "-i", str(lst),
        "-c", "copy", "-movflags", "+faststart", str(out),
    ], check=True)
    subprocess.run([
        "ffmpeg", "-y", "-hide_banner", "-loglevel", "error",
        "-i", str(out), "-vf", "fps=1/1.5,scale=400:-1,tile=4x4",
        "-frames:v", "1", str(ROOT / "pilot_strip.png"),
    ], check=True)
    probe = subprocess.run([
        "ffprobe", "-v", "error", "-show_entries", "format=duration,size:stream=codec_name,width,height,r_frame_rate",
        "-of", "compact", str(out),
    ], capture_output=True, text=True, check=True)
    print(probe.stdout.strip())


if __name__ == "__main__":
    main()
