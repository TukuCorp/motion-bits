import subprocess
from pathlib import Path
S = Path(__file__).resolve().parent
for d in sorted(S.glob("work-*"), key=lambda p: p.stat().st_mtime):
    for name in ("video_only.mp4", "mix.wav"):
        p = d / name
        if not p.is_file():
            continue
        r = subprocess.run(["ffprobe", "-v", "error", "-count_frames", "-select_streams", "v:0", "-show_entries", "stream=nb_read_frames,duration", "-show_entries", "format=duration", "-of", "default=nw=1", str(p)], capture_output=True, text=True)
        print(d.name, name, p.stat().st_size, p.stat().st_mtime_ns // 10**9, r.stdout.replace("\n", " ").strip())
