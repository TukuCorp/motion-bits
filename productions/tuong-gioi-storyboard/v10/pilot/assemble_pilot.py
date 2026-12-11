"""Assemble v10 pilot: b04 (2.5D layered parallax + Cụ Rùa tag, 7.0s) + b06 (Veo Lite, 8.0s) + b11 (Veo Lite, 8.0s) -> 1080p24 silent MP4."""
import math, pathlib, subprocess
import numpy as np
from PIL import Image, ImageDraw, ImageFilter, ImageFont

ROOT = pathlib.Path("productions/tuong-gioi-storyboard/v10/pilot")
FRAMES = ROOT / "frames"
TAKES = ROOT / "takes"
W, H, FPS = 1920, 1080, 24


def load_font(size):
    for p in ("C:/Windows/Fonts/timesbd.ttf", "C:/Windows/Fonts/georgia.ttf", "C:/Windows/Fonts/arialbd.ttf"):
        if pathlib.Path(p).exists():
            return ImageFont.truetype(p, size)
    return ImageFont.load_default()


def mask_sparkle_rgba(im):
    arr = np.array(im.convert("RGBA"), dtype=np.uint8)
    arr[840:, 1660:, 3] = 0
    return Image.fromarray(arr, "RGBA")


def prep_linh(path):
    im = mask_sparkle_rgba(Image.open(path))
    arr = np.array(im, dtype=np.float32)
    r, g, b = arr[..., 0], arr[..., 1], arr[..., 2]
    jade = np.clip((g - r) / 70.0, 0.0, 1.0)
    # Cool moonlit teal integration, preserving jade bag glow
    arr[..., 0] = np.clip(r * (0.62 + 0.12 * jade), 0, 255)
    arr[..., 1] = np.clip(g * (0.70 + 0.25 * jade), 0, 255)
    arr[..., 2] = np.clip(b * (0.76 + 0.22 * jade), 0, 255)
    clean = Image.fromarray(arr.astype(np.uint8), "RGBA")
    bbox = clean.getbbox()
    if bbox:
        clean = clean.crop(bbox)
    target_h = int(H * 0.44)
    target_w = int(clean.width * (target_h / clean.height))
    return clean.resize((target_w, target_h), Image.Resampling.LANCZOS)


def prep_turtles(path):
    im = mask_sparkle_rgba(Image.open(path))
    arr = np.array(im, dtype=np.float32)
    # Soften bottom feet slightly into lake mist
    yy = np.linspace(0.0, 1.0, arr.shape[0])[:, None]
    fade = np.clip((0.94 - yy) / 0.16, 0.0, 1.0)
    arr[..., 3] = arr[..., 3] * fade
    # Slight cool mist tint
    arr[..., 0] = np.clip(arr[..., 0] * 0.84, 0, 255)
    arr[..., 1] = np.clip(arr[..., 1] * 0.90, 0, 255)
    arr[..., 2] = np.clip(arr[..., 2] * 0.94, 0, 255)
    return Image.fromarray(arr.astype(np.uint8), "RGBA")


def prep_fog(path):
    im = mask_sparkle_rgba(Image.open(path))
    arr = np.array(im, dtype=np.float32)
    arr[..., 3] = arr[..., 3] * 0.52
    return Image.fromarray(arr.astype(np.uint8), "RGBA")


def make_name_tag(text="Cụ Rùa"):
    tag = Image.new("RGBA", (320, 140), (0, 0, 0, 0))
    glow = Image.new("RGBA", (320, 140), (0, 0, 0, 0))
    gd = ImageDraw.Draw(glow)
    gd.ellipse((35, 22, 285, 118), fill=(47, 191, 165, 95))
    glow = glow.filter(ImageFilter.GaussianBlur(18))
    tag.alpha_composite(glow)
    d = ImageDraw.Draw(tag)
    font = load_font(50)
    tb = d.textbbox((0, 0), text, font=font)
    tw, th = tb[2] - tb[0], tb[3] - tb[1]
    tx, ty = (320 - tw) // 2, (140 - th) // 2 - 6
    d.text((tx + 2, ty + 2), text, font=font, fill=(8, 12, 16, 220))
    d.text((tx, ty), text, font=font, fill=(232, 240, 248, 255))
    return tag


def render_b04(out_mp4, dur=7.0):
    bg = Image.open(FRAMES / "b04_bg.png").convert("RGB")
    bg_arr = np.array(bg)
    bg_arr[950:1040, 1780:1870] = bg_arr[950:1040, 1680:1770]
    bg = Image.fromarray(bg_arr)

    turtles = prep_turtles(FRAMES / "b04_turtles.png")
    fog = prep_fog(FRAMES / "b04_fog.png")
    linh = prep_linh(FRAMES / "b04_linh.png")
    tag = make_name_tag("Cụ Rùa")

    yy, xx = np.mgrid[0:H, 0:W]
    nx = (xx - W * 0.5) / (W * 0.5)
    ny = (yy - H * 0.5) / (H * 0.5)
    vig = np.clip(1.0 - 0.34 * (nx * nx + ny * ny), 0.56, 1.0).astype(np.float32)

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
        e = u * u * (3 - 2 * u)

        # 1. Background slow push-in (1.00 -> 1.045)
        bg_z = 1.0 + 0.045 * e
        bw, bh = int(round(W * bg_z)), int(round(H * bg_z))
        bg_s = bg.resize((bw, bh), Image.Resampling.BILINEAR)
        cx, cy = int((bw - W) * 0.52), int((bh - H) * 0.48)
        frame = bg_s.crop((cx, cy, cx + W, cy + H)).convert("RGBA")

        # 2. Midground turtle elders (1.00 -> 1.065, slight rightward drift, sunk into lake)
        tz = 1.0 + 0.065 * e
        tw, th = int(round(W * tz)), int(round(H * tz))
        t_s = turtles.resize((tw, th), Image.Resampling.BILINEAR)
        tx = int((W - tw) * 0.45 + 140 + 18 * e)
        ty = int((H - th) * 0.42 + 65)
        frame.alpha_composite(t_s, (tx, ty))

        # 3. Drifting fog bank across waterline (below Linh's head)
        fx = int(-140 + 180 * e)
        fy = int(170 + 12 * math.sin(t * 0.9))
        frame.alpha_composite(fog, (fx, fy))

        # 4. Foreground Linh (1.00 -> 1.09, left shore)
        lz = 1.0 + 0.09 * e
        lw, lh = int(round(linh.width * lz)), int(round(linh.height * lz))
        l_s = linh.resize((lw, lh), Image.Resampling.BILINEAR)
        lx = int(W * 0.16 - 18 * e)
        ly = int(H * 0.95 - lh + 10 * e)
        frame.alpha_composite(l_s, (lx, ly))

        # 5. Name tag "Cụ Rùa" (fade in 1.0-1.6s, hold, fade out 5.0-5.6s)
        if 1.0 <= t <= 5.6:
            ta = (t - 1.0) / 0.6 if t < 1.6 else ((5.6 - t) / 0.6 if t > 5.0 else 1.0)
            if ta > 0.01:
                t_arr = np.array(tag)
                t_arr[..., 3] = (t_arr[..., 3].astype(np.float32) * ta).astype(np.uint8)
                frame.alpha_composite(Image.fromarray(t_arr, "RGBA"), (1160, 190))

        rgb = np.array(frame.convert("RGB"), dtype=np.float32)
        rgb = np.clip(rgb * vig[..., None], 0, 255).astype(np.uint8)
        proc.stdin.write(rgb.tobytes())

    proc.stdin.close()
    rc = proc.wait()
    if rc != 0:
        raise RuntimeError(f"ffmpeg b04 failed rc={rc}")


def main():
    b04_mp4 = ROOT / "b04_parallax.mp4"
    render_b04(b04_mp4, dur=7.0)
    print("rendered", b04_mp4)

    out = ROOT / "tuong-gioi-v10-pilot.mp4"
    # Clean filter_complex concat (never -c copy) so all 3 clips share exact timebase/SAR/fps
    subprocess.run([
        "ffmpeg", "-y", "-hide_banner", "-loglevel", "error",
        "-i", str(b04_mp4),
        "-i", str(TAKES / "b06.mp4"),
        "-i", str(TAKES / "b11.mp4"),
        "-filter_complex",
        f"[0:v]fps={FPS},scale={W}:{H}:flags=lanczos,setsar=1[v0];"
        f"[1:v]fps={FPS},scale={W}:{H}:flags=lanczos,setsar=1[v1];"
        f"[2:v]fps={FPS},scale={W}:{H}:flags=lanczos,setsar=1[v2];"
        "[v0][v1][v2]concat=n=3:v=1:a=0[v]",
        "-map", "[v]", "-an",
        "-c:v", "libx264", "-preset", "medium", "-crf", "18", "-pix_fmt", "yuv420p",
        "-movflags", "+faststart", str(out),
    ], check=True)

    subprocess.run([
        "ffmpeg", "-y", "-hide_banner", "-loglevel", "error",
        "-i", str(out), "-vf", "fps=1/1.5,scale=400:-1,tile=4x4",
        "-frames:v", "1", str(ROOT / "pilot_strip.png"),
    ], check=True)

    probe = subprocess.run([
        "ffprobe", "-v", "error",
        "-show_entries", "format=duration,size:stream=codec_name,width,height,r_frame_rate",
        "-of", "compact", str(out),
    ], capture_output=True, text=True, check=True)
    print(probe.stdout.strip())


if __name__ == "__main__":
    main()
