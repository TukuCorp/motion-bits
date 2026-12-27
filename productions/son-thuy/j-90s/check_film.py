"""Verifies film-48.mp4 (ffprobe, loudness, black/freeze >0.3s, 6 fps sheets)."""
import subprocess
import sys
from pathlib import Path

H = Path(__file__).resolve().parent
ROOT = H.parents[2]
sys.path.insert(0, str(ROOT / "scripts"))
import motion_check  # noqa: E402

FILM = H / "film-48.mp4"


def run(cmd):
    return subprocess.run(cmd, capture_output=True, text=True, encoding="utf-8", errors="replace")


def main():
    print("=== FFPROBE ===")
    p = run([
        "ffprobe", "-v", "error",
        "-show_entries", "format=duration",
        "-show_entries", "stream=codec_type,codec_name,width,height,r_frame_rate,avg_frame_rate,channels,sample_rate",
        "-of", "default=noprint_wrappers=1", str(FILM),
    ])
    print(p.stdout.strip())
    dur = float([l.split("=")[1] for l in p.stdout.splitlines() if l.startswith("duration=")][0])

    print("=== LOUDNESS (ebur128) ===")
    p = run(["ffmpeg", "-nostats", "-i", str(FILM), "-filter_complex", "ebur128=peak=true", "-f", "null", "-"])
    for line in p.stderr.splitlines():
        if any(k in line for k in ("Integrated loudness", "    I:", "    LRA:", "True peak", "    Peak:")):
            print(line)

    print("=== BLACKDETECT / FREEZEDETECT (>0.3 s) ===")
    p = run([
        "ffmpeg", "-i", str(FILM),
        "-vf", "blackdetect=d=0.3:pix_th=0.10,freezedetect=n=0.003:d=0.3",
        "-an", "-f", "null", "-",
    ])
    hits = [l for l in p.stderr.splitlines() if "black_" in l or "freeze_" in l]
    print("\n".join(hits) if hits else "NONE (0 black >=0.3s, 0 freeze >=0.3s)")

    print("=== 6 FPS SHEETS (4 quarters) ===")
    for idx, (t0, t1) in enumerate([(0, 12), (12, 24), (24, 36), (36, dur)], 1):
        out = H / f"film-48-6fps-q{idx}.jpg"
        motion_check.sheet(FILM, out, t0, min(t1, dur), 6)
        print(f"Wrote {out.name} ({t0:.1f}-{min(t1, dur):.2f} s)")


if __name__ == "__main__":
    main()
