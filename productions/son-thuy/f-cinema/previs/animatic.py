"""Whole film as rough 3D with scratch music -> ../film/animatic.mp4"""
import subprocess
from pathlib import Path
O = Path(__file__).resolve().parent / "out"; F = O.parents[1]
IDS = "a1 a2 c11 a4 a5 c12 a7 a9 c13 b1 b2 b3 b4 b5 b6 b7 b8 c22 c23 c31 c34 c33 c41 c42 c43 d1 d2 d3 d4 d5 d6 d7 d8 d9 d10 e1 e2 e3 e4 e5 e6 e7 e8 e9 e10".split()
def frames(s): return int(subprocess.check_output(["ffprobe", "-v", "error", "-select_streams", "v", "-count_packets", "-show_entries", "stream=nb_read_packets", "-of", "csv=p=0", str(O / f"{s}.mp4")]).strip().strip(b","))
t, at = 0, {}
for s in IDS: at[s] = round(t / 24, 2); t += frames(s)
dur = t / 24; (O / "film.txt").write_text("".join(f"file '{s}.mp4'\n" for s in IDS))
subprocess.run(["ffmpeg", "-y", "-v", "error", "-f", "concat", "-i", str(O / "film.txt"), "-i", str(F.parent / "e-ink/audio/score-1.mp3"), "-t", str(dur), "-af", f"afade=t=out:st={dur - 1.5}:d=1.5", "-c:v", "libx264", "-crf", "21", "-preset", "fast", "-pix_fmt", "yuv420p", "-c:a", "aac", "-b:a", "160k", "-movflags", "+faststart", str(F / "film/animatic.mp4")], check=True)
print("dur", round(dur, 2), "shots", len(IDS), at)
