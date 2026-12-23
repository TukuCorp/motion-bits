"""Join the previs shots, numbered, with scratch music: python assemble.py -> out/previs.mp4"""
import subprocess
from pathlib import Path
H = Path(__file__).resolve().parent; O = H / "out"; ids = [f"s{i:02d}" for i in range(1, 20)]
args, fc = [], ""
for i, s in enumerate(ids):
    args += ["-i", str(O / f"{s}.mp4")]
    fc += f"[{i}:v]drawtext=fontfile='C\\:/Windows/Fonts/arialbd.ttf':text='{i+1}':x=24:y=h-52:fontsize=32:fontcolor=white:borderw=3[v{i}];"
fc += "".join(f"[v{i}]" for i in range(len(ids))) + f"concat=n={len(ids)}:v=1:a=0[v]"
dur = sum(float(subprocess.check_output(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", str(O / f"{s}.mp4")])) for s in ids)
args += ["-stream_loop", "-1", "-i", str(H.parents[1] / "d-graphic/audio/score-1.wav")]
fc += f";[{len(ids)}:a]atrim=0:{dur:.3f},afade=t=out:st={dur-2:.3f}:d=2,loudnorm=I=-18:TP=-2[a]"
subprocess.run(["ffmpeg", "-y", "-v", "error", *args, "-filter_complex", fc, "-map", "[v]", "-map", "[a]", "-c:v", "libx264", "-crf", "20", "-pix_fmt", "yuv420p", "-c:a", "aac", "-ar", "48000", "-t", f"{dur:.3f}", "-movflags", "+faststart", str(O / "previs.mp4")], check=True)
print(round(dur, 2), "s")
