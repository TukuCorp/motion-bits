"""Verifies a pilot mp4 (default pilot.mp4) and writes contact sheets at given fps."""
import argparse
import subprocess
import sys
from pathlib import Path

H = Path(__file__).resolve().parent
ROOT = H.parents[2]
sys.path.insert(0, str(ROOT / "scripts"))
import motion_check  # noqa: E402


def run(cmd):
    return subprocess.run(cmd, capture_output=True, text=True, encoding="utf-8", errors="replace")


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("video", nargs="?", default=str(H / "pilot.mp4"))
    ap.add_argument("--fps", type=int, default=6)
    args = ap.parse_args()
    vid = Path(args.video).resolve()
    stem = vid.stem

    print(f"=== FFPROBE ({vid.name}) ===")
    p = run([
        "ffprobe", "-v", "error",
        "-show_entries", "format=duration",
        "-show_entries", "stream=codec_type,codec_name,width,height,r_frame_rate,avg_frame_rate,channels,sample_rate",
        "-of", "default=noprint_wrappers=1", str(vid),
    ])
    print(p.stdout.strip())
    dur = float([l.split("=")[1] for l in p.stdout.splitlines() if l.startswith("duration=")][0])

    print("=== LOUDNESS (ebur128) ===")
    p = run(["ffmpeg", "-nostats", "-i", str(vid), "-filter_complex", "ebur128=peak=true", "-f", "null", "-"])
    for line in p.stderr.splitlines():
        if any(k in line for k in ("Integrated loudness", "    I:", "    LRA:", "True peak", "    Peak:")):
            print(line)

    print("=== BLACKDETECT / FREEZEDETECT ===")
    p = run([
        "ffmpeg", "-i", str(vid),
        "-vf", "blackdetect=d=0.4:pix_th=0.10,freezedetect=n=0.003:d=0.4",
        "-an", "-f", "null", "-",
    ])
    hits = [l for l in p.stderr.splitlines() if "black_" in l or "freeze_" in l]
    print("\n".join(hits) if hits else "NONE (0 black >=0.4s, 0 freeze >=0.4s)")

    print(f"=== {args.fps} FPS SHEETS ===")
    mid = dur / 2.0
    s_all = vid.parent / f"{stem}-{args.fps}fps.jpg"
    s_a = vid.parent / f"{stem}-{args.fps}fps-a.jpg"
    s_b = vid.parent / f"{stem}-{args.fps}fps-b.jpg"
    motion_check.sheet(vid, s_all, 0.0, dur, args.fps)
    motion_check.sheet(vid, s_a, 0.0, mid, args.fps)
    motion_check.sheet(vid, s_b, mid, dur, args.fps)
    print(f"Wrote {s_all.name}, {s_a.name}, {s_b.name}")


if __name__ == "__main__":
    main()
