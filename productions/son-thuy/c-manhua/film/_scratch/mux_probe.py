import subprocess
from pathlib import Path
S = Path(__file__).resolve().parent
W = S / "work-24632"
for tag, extra in (("noshort", []), ("short", ["-shortest"])):
    out = S / f"muxprobe_{tag}.mp4"
    cmd = ["ffmpeg", "-y", "-v", "error", "-i", str(W / "video_only.mp4"), "-i", str(W / "mix.wav"), "-map", "0:v:0", "-map", "1:a:0",
           "-c:v", "copy", "-c:a", "aac", "-b:a", "192k", "-ar", "48000", "-ac", "2", *extra, "-movflags", "+faststart", str(out)]
    subprocess.run(cmd, check=True)
    r = subprocess.run(["ffprobe", "-v", "error", "-count_frames", "-show_entries", "format=duration:stream=codec_type,nb_read_frames,duration", "-of", "default=nw=1", str(out)], capture_output=True, text=True)
    print(tag, out.stat().st_size, r.stdout.replace("\n", " | "))
