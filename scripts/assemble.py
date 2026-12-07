"""Assemble the Tưởng Giới short: 11 shot clips (hard cuts) + score, loudness-matched to the source.

Usage: python -X utf8 scripts/assemble.py [--no-score]
Output: productions/tuong-gioi/tuong-gioi.mp4 (1920x1080, 60 fps, H.264/AAC), then prints ffprobe + loudness.
"""
import json
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
PROD = ROOT / "productions" / "tuong-gioi"
OUT = PROD / "tuong-gioi.mp4"
SHOTS = [PROD / "shots" / f"s{n:02d}" / f"s{n:02d}.mp4" for n in range(1, 12)]
SCORE = PROD / "audio" / "score.wav"
TARGET_LUFS = -21  # the source measured -21.2 LUFS integrated (teardown/shots.md)
FOLEY_DB = -6      # paper foley sits under the score; assumption, tune by ear


def run(args):
    r = subprocess.run(args, capture_output=True, text=True, encoding="utf-8")
    if r.returncode:
        sys.exit(f"failed: {' '.join(map(str, args))}\n{r.stderr[-2000:]}")
    return r


def main():
    use_score = "--no-score" not in sys.argv and SCORE.exists()
    missing = [str(p) for p in SHOTS if not p.exists()]
    if missing:
        sys.exit("missing clips: " + ", ".join(missing))
    args = ["ffmpeg", "-v", "error", "-y"]
    for p in SHOTS:
        args += ["-i", str(p)]
    if use_score:
        args += ["-i", str(SCORE)]
    n = len(SHOTS)
    # Normalise every clip to the same format before concat; hard cuts like the source.
    parts = [f"[{i}:v]scale=1920:1080,fps=60,format=yuv420p,setsar=1[v{i}];"
             f"[{i}:a]aformat=sample_rates=48000:channel_layouts=stereo[a{i}];" for i in range(n)]
    concat_in = "".join(f"[v{i}][a{i}]" for i in range(n))
    graph = "".join(parts) + f"{concat_in}concat=n={n}:v=1:a=1[v][foley];"
    if use_score:
        graph += (f"[foley]volume={FOLEY_DB}dB[f];[{n}:a]aformat=sample_rates=48000:channel_layouts=stereo[s];"
                  f"[s][f]amix=inputs=2:duration=first:normalize=0[mix];")
    else:
        graph += "[foley]anull[mix];"
    graph += f"[mix]loudnorm=I={TARGET_LUFS}:TP=-2:LRA=9[a]"
    args += ["-filter_complex", graph, "-map", "[v]", "-map", "[a]",
             "-c:v", "libx264", "-preset", "slow", "-crf", "18", "-c:a", "aac", "-b:a", "192k",
             "-movflags", "+faststart", str(OUT)]
    run(args)
    probe = json.loads(run(["ffprobe", "-v", "error", "-print_format", "json", "-show_format", "-show_streams",
                            str(OUT)]).stdout)
    v = next(s for s in probe["streams"] if s["codec_type"] == "video")
    print(f"out: {OUT.relative_to(ROOT)}  {float(probe['format']['duration']):.2f}s  "
          f"{v['width']}x{v['height']} @ {v['r_frame_rate']}  score={'yes' if use_score else 'no'}")
    loud = run(["ffmpeg", "-hide_banner", "-i", str(OUT), "-af", "ebur128", "-f", "null", "-"]).stderr
    summary = loud[loud.rfind("Summary:"):]
    print(" ".join(l.strip() for l in summary.splitlines() if l.strip().startswith(("I:", "Peak:", "LRA:"))))


if __name__ == "__main__":
    main()
