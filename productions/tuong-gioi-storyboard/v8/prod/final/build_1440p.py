"""Render the 2560x1440 (1440p) master of Tuong Gioi v8 with sharp post-scale ASS subtitles.

Outputs:
    productions/tuong-gioi-storyboard/v8/prod/final/tuong-gioi-v8-final-1440p.mp4
    productions/tuong-gioi-storyboard/v8/prod/final/qa/qa_1440p.json
    productions/tuong-gioi-storyboard/v8/prod/final/qa/compare_1440p_vs_1080p.png
"""
from __future__ import annotations

import json
import re
import subprocess
from pathlib import Path
from PIL import Image, ImageDraw

ROOT = Path("C:/Users/tukum/Downloads/motion-bits/productions/tuong-gioi-storyboard/v8/prod")
NOSUBS = ROOT / "tuong-gioi-v8-nosubs.mp4"
SUBS_DIR = ROOT / "subs"
ASS_NAME = "subs-A-lucbat.ass"
FINAL_DIR = ROOT / "final"
WAV_IN = FINAL_DIR / "music-new" / "music-BCB.wav"
MP4_1080 = FINAL_DIR / "tuong-gioi-v8-final.mp4"
MP4_1440 = FINAL_DIR / "tuong-gioi-v8-final-1440p.mp4"
QA_DIR = FINAL_DIR / "qa"


def run(cmd: list[str], cwd: Path | None = None, capture: bool = False) -> subprocess.CompletedProcess:
    if not capture:
        print("CMD:", " ".join(cmd), flush=True)
    return subprocess.run(
        cmd,
        cwd=str(cwd) if cwd else None,
        capture_output=capture,
        text=True,
        encoding="utf-8",
        errors="replace",
        check=True,
    )


def render_1440p() -> None:
    FINAL_DIR.mkdir(parents=True, exist_ok=True)
    cmd = [
        "ffmpeg", "-y", "-v", "error",
        "-i", str(NOSUBS),
        "-i", str(WAV_IN),
        "-map", "0:v:0",
        "-map", "1:a:0",
        "-vf", f"scale=2560:1440:flags=lanczos,ass={ASS_NAME}",
        "-c:v", "libx264", "-preset", "slow", "-crf", "16",
        "-pix_fmt", "yuv420p", "-r", "24",
        "-c:a", "aac", "-b:a", "320k", "-ar", "48000", "-ac", "2",
        "-af", "apad,atrim=0:60.000,asetpts=PTS-STARTPTS",
        "-t", "60.000",
        "-movflags", "+faststart",
        str(MP4_1440),
    ]
    run(cmd, cwd=SUBS_DIR)


def measure_audio(path: Path) -> dict:
    r1 = run(["ffmpeg", "-hide_banner", "-i", str(path), "-af", "ebur128=peak=true", "-f", "null", "-"], capture=True)
    m_i = re.findall(r"I:\s*(-?[0-9.]+)\s*LUFS", r1.stderr)
    m_lra = re.findall(r"LRA:\s*(-?[0-9.]+)\s*LU", r1.stderr)
    m_tp = re.findall(r"Peak:\s*(-?[0-9.]+)\s*dBFS", r1.stderr)

    r2 = run([
        "ffmpeg", "-v", "info", "-i", str(path),
        "-af", "loudnorm=I=-14:TP=-2.0:LRA=11:print_format=json", "-f", "null", "-",
    ], capture=True)
    tail = r2.stderr[r2.stderr.rfind("[Parsed_loudnorm"):]
    ln = json.loads(tail[tail.find("{"):tail.rfind("}") + 1])
    return {
        "ebur128_I_lufs": float(m_i[-1]) if m_i else None,
        "ebur128_LRA_lu": float(m_lra[-1]) if m_lra else None,
        "ebur128_peak_dbfs": float(m_tp[-1]) if m_tp else None,
        "loudnorm_I_lufs": float(ln["input_i"]),
        "loudnorm_TP_dbtp": float(ln["input_tp"]),
        "loudnorm_LRA_lu": float(ln["input_lra"]),
    }


def make_comparison() -> Path:
    QA_DIR.mkdir(parents=True, exist_ok=True)
    times = [2.5, 47.0, 56.0]
    tmp_imgs = []
    for idx, t in enumerate(times):
        p1080 = QA_DIR / f"_cmp_1080_{idx}.png"
        p1440 = QA_DIR / f"_cmp_1440_{idx}.png"
        run(["ffmpeg", "-y", "-v", "error", "-ss", f"{t:.2f}", "-i", str(MP4_1080), "-frames:v", "1", str(p1080)], capture=True)
        run(["ffmpeg", "-y", "-v", "error", "-ss", f"{t:.2f}", "-i", str(MP4_1440), "-frames:v", "1", str(p1440)], capture=True)
        tmp_imgs.append((t, p1080, p1440))

    # Composite 3 rows: left=1080p (scaled to 960x540), right=1440p (scaled to 960x540)
    tile_w, tile_h = 960, 540
    header_h = 34
    canvas = Image.new("RGB", (tile_w * 2 + 12, (tile_h + header_h) * len(times) + 12), (18, 18, 18))
    draw = ImageDraw.Draw(canvas)
    for row, (t, p1080, p1440) in enumerate(tmp_imgs):
        y0 = 6 + row * (tile_h + header_h)
        draw.text((10, y0 + 8), f"1080p final @ t={t:.1f}s (1920x1080)", fill=(230, 230, 230))
        draw.text((tile_w + 16, y0 + 8), f"1440p master @ t={t:.1f}s (2560x1440, post-scale ASS)", fill=(79, 209, 185))
        im1 = Image.open(p1080).resize((tile_w, tile_h), Image.Resampling.LANCZOS)
        im2 = Image.open(p1440).resize((tile_w, tile_h), Image.Resampling.LANCZOS)
        canvas.paste(im1, (4, y0 + header_h))
        canvas.paste(im2, (tile_w + 8, y0 + header_h))
        p1080.unlink(missing_ok=True)
        p1440.unlink(missing_ok=True)

    out_png = QA_DIR / "compare_1440p_vs_1080p.png"
    canvas.save(out_png)
    return out_png


def main() -> None:
    render_1440p()
    fp = json.loads(run([
        "ffprobe", "-v", "error", "-show_entries",
        "format=duration,size,bit_rate:stream=codec_type,codec_name,width,height,r_frame_rate,bit_rate,sample_rate,channels",
        "-of", "json", str(MP4_1440),
    ], capture=True).stdout)
    audio = measure_audio(MP4_1440)
    cmp_png = make_comparison()

    size_bytes = int(fp["format"]["size"])
    size_mb = size_bytes / (1024 * 1024)
    dur = float(fp["format"]["duration"])
    v = next(s for s in fp["streams"] if s["codec_type"] == "video")
    a = next(s for s in fp["streams"] if s["codec_type"] == "audio")

    report = {
        "file": str(MP4_1440),
        "size_bytes": size_bytes,
        "size_mb": round(size_mb, 2),
        "duration_s": dur,
        "video": v,
        "audio_stream": a,
        "loudness": audio,
        "compare_png": str(cmp_png),
        "pass": (
            abs(dur - 60.0) <= 0.05
            and v["width"] == 2560
            and v["height"] == 1440
            and v["r_frame_rate"] == "24/1"
            and audio["ebur128_I_lufs"] is not None
            and abs(audio["ebur128_I_lufs"] - (-14.0)) <= 0.5
            and audio["loudnorm_TP_dbtp"] <= -1.5
        ),
    }
    (QA_DIR / "qa_1440p.json").write_text(json.dumps(report, indent=2), encoding="utf-8")
    print(json.dumps(report, indent=2))
    if not report["pass"]:
        raise SystemExit(1)


if __name__ == "__main__":
    main()
