"""Assemble Tưởng Giới v2 (Bình Ngô) or v3 (Hai Bà Trưng) into master MP4, share MP4, and contact sheet.

Usage:
  python -X utf8 scripts/assemble_v2v3.py binhngo
  python -X utf8 scripts/assemble_v2v3.py haibatrung
"""
import json
import subprocess
import sys
from pathlib import Path
from PIL import Image, ImageDraw

sys.stdout.reconfigure(encoding="utf-8")
ROOT = Path(__file__).resolve().parent.parent

CONFIGS = {
    "binhngo": {
        "dir": ROOT / "productions" / "tuong-gioi-binhngo",
        "slug": "tuong-gioi-binhngo",
        "n_shots": 11,
        "durs": [5.0, 6.0, 5.0, 6.0, 6.0, 6.0, 5.0, 6.0, 5.0, 5.5, 4.5],
        "w": 1920,
        "h": 824,
        "fps": 24,
        "lufs": -13.0,
        "lra": 7.0,
        "title": "Tưởng Giới (Teaser v2 — Bình Ngô Ink-Wash Style) — tiểu thuyết Nhất Quang",
    },
    "haibatrung": {
        "dir": ROOT / "productions" / "tuong-gioi-haibatrung",
        "slug": "tuong-gioi-haibatrung",
        "n_shots": 10,
        "durs": [6.0, 6.0, 6.0, 6.0, 4.5, 7.5, 6.0, 6.0, 6.0, 6.0],
        "w": 1920,
        "h": 1080,
        "fps": 24,
        "lufs": -14.3,
        "lra": 11.0,
        "title": "Tưởng Giới (Teaser v3 — Hai Bà Trưng Motion Comic Style) — tiểu thuyết Nhất Quang",
    },
}


def run(args):
    r = subprocess.run(args, capture_output=True, text=True, encoding="utf-8")
    if r.returncode:
        sys.exit(f"failed: {' '.join(map(str, args))}\n{r.stderr[-2000:]}")
    return r


def make_contact(prod_dir: Path, shot_mp4s: list[Path], out_jpg: Path):
    check_dir = prod_dir / "check"
    check_dir.mkdir(exist_ok=True)
    thumbs = []
    for i, mp4 in enumerate(shot_mp4s, 1):
        probe = json.loads(run(["ffprobe", "-v", "error", "-print_format", "json", "-show_format", str(mp4)]).stdout)
        dur = float(probe["format"]["duration"])
        t = dur * 0.52
        frame_png = check_dir / f"s{i:02d}_mid.png"
        run(["ffmpeg", "-v", "error", "-y", "-ss", f"{t:.2f}", "-i", str(mp4), "-frames:v", "1", str(frame_png)])
        im = Image.open(frame_png).convert("RGB")
        thumbs.append((f"s{i:02d} ({dur:.1f}s)", im))
    cols = 4
    rows = (len(thumbs) + cols - 1) // cols
    tw = 480
    th = int(tw * thumbs[0][1].height / thumbs[0][1].width)
    pad, bar = 10, 26
    sheet = Image.new("RGB", (cols * tw + (cols + 1) * pad, rows * (th + bar) + (rows + 1) * pad), (16, 16, 18))
    draw = ImageDraw.Draw(sheet)
    for idx, (label, im) in enumerate(thumbs):
        r, c = divmod(idx, cols)
        x = pad + c * (tw + pad)
        y = pad + r * (th + bar + pad)
        sheet.paste(im.resize((tw, th), Image.Resampling.LANCZOS), (x, y))
        draw.text((x + 6, y + th + 5), label, fill=(238, 238, 238))
    sheet.save(out_jpg, quality=92)
    print(f"contact sheet: {out_jpg.relative_to(ROOT)}")


def main():
    if len(sys.argv) < 2 or sys.argv[1] not in CONFIGS:
        sys.exit("Usage: python -X utf8 scripts/assemble_v2v3.py <binhngo|haibatrung>")
    cfg = CONFIGS[sys.argv[1]]
    prod = cfg["dir"]
    shots = [prod / "shots" / f"s{n:02d}" / f"s{n:02d}.mp4" for n in range(1, cfg["n_shots"] + 1)]
    for i, p in enumerate(shots):
        ok = p.exists() and subprocess.run(
            ["ffprobe", "-v", "error", "-show_format", str(p)], capture_output=True
        ).returncode == 0
        if not ok:
            shot_dir = p.parent
            if not (shot_dir / "index.html").exists():
                sys.exit(f"Missing shot source: {shot_dir / 'index.html'}")
            print(f"Re-rendering invalid/missing {p.relative_to(ROOT)} ({cfg['durs'][i]}s)...")
            run([
                sys.executable, "-X", "utf8", str(ROOT / "scripts" / "render_html_shot.py"),
                str(shot_dir), "--width", str(cfg["w"]), "--height", str(cfg["h"]),
                "--fps", str(cfg["fps"]), "--duration", str(cfg["durs"][i]), "--out", str(p),
            ])
    score = prod / "audio" / "score.wav"
    use_score = score.exists()
    out_master = prod / f"{cfg['slug']}.mp4"
    out_share = prod / f"{cfg['slug']}-share.mp4"

    args = ["ffmpeg", "-v", "error", "-y"]
    for p in shots:
        args += ["-i", str(p)]
    if use_score:
        args += ["-i", str(score)]
    n = len(shots)
    parts = [
        f"[{i}:v]scale={cfg['w']}:{cfg['h']},fps={cfg['fps']},format=yuv420p,setsar=1[v{i}];"
        for i in range(n)
    ]
    concat_in = "".join(f"[v{i}]" for i in range(n))
    graph = "".join(parts) + f"{concat_in}concat=n={n}:v=1:a=0[v];"
    if use_score:
        graph += f"[{n}:a]aformat=sample_rates=48000:channel_layouts=stereo,loudnorm=I={cfg['lufs']}:TP=-1.5:LRA={cfg['lra']}[a]"
        audio_map = "[a]"
    else:
        graph += f"anullsrc=r=48000:cl=stereo[a]"
        audio_map = "[a]"

    args += [
        "-filter_complex", graph,
        "-map", "[v]", "-map", audio_map,
        "-c:v", "libx264", "-preset", "slow", "-crf", "18",
        "-c:a", "aac", "-b:a", "192k", "-shortest",
        "-metadata", f"title={cfg['title']}",
        "-metadata", "comment=Chuyển thể từ tiểu thuyết Tưởng Giới của Nhất Quang (2022)",
        "-movflags", "+faststart", str(out_master),
    ]
    run(args)

    # Share copy (~4-5 Mbps, lightweight for easy sharing/upload)
    run([
        "ffmpeg", "-v", "error", "-y", "-i", str(out_master),
        "-c:v", "libx264", "-preset", "medium", "-b:v", "4500k", "-maxrate", "6000k", "-bufsize", "9000k",
        "-c:a", "copy", "-movflags", "+faststart", str(out_share),
    ])

    probe = json.loads(run([
        "ffprobe", "-v", "error", "-print_format", "json", "-show_format", "-show_streams", str(out_master)
    ]).stdout)
    v = next(s for s in probe["streams"] if s["codec_type"] == "video")
    print(f"master: {out_master.relative_to(ROOT)}  {float(probe['format']['duration']):.2f}s  "
          f"{v['width']}x{v['height']} @ {v['r_frame_rate']}  {out_master.stat().st_size/1e6:.1f} MB  score={use_score}")
    print(f"share:  {out_share.relative_to(ROOT)}  {out_share.stat().st_size/1e6:.1f} MB")
    loud = run(["ffmpeg", "-hide_banner", "-i", str(out_master), "-af", "ebur128", "-f", "null", "-"]).stderr
    summary = loud[loud.rfind("Summary:"):]
    print(" ".join(l.strip() for l in summary.splitlines() if l.strip().startswith(("I:", "Peak:", "LRA:"))))
    make_contact(prod, shots, prod / "check" / "contact.jpg")


if __name__ == "__main__":
    main()
