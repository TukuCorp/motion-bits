"""Final-file verifications: ffprobe, ebur128, blackdetect, and frames
at 4.15 (black cut), 39 (b09b, no subs), 57.5 (title, no subs),
2 (b01 with subs)."""
import os
import subprocess

SB = r"C:/Users/tukum/Downloads/motion-bits/productions/tuong-gioi-storyboard"
F = os.path.join(SB, "runs/ink/tuong-gioi-ink-v4.mp4")
OUT = os.path.join(SB, "runs/_tmp/assemble/verify")
os.makedirs(OUT, exist_ok=True)

print("== ffprobe ==")
p = subprocess.run(["ffprobe", "-v", "error",
    "-show_entries", "stream=index,codec_type,codec_name,width,height,"
                      "r_frame_rate,pix_fmt,channels,sample_rate",
    "-show_entries", "format=duration,size", "-of", "default=noprint_wrappers=1", F],
    capture_output=True, text=True)
print(p.stdout)

for name, t in [("f415", 4.15), ("f39", 39.0), ("f575", 57.5), ("f2", 2.0)]:
    subprocess.run(["ffmpeg", "-y", "-v", "error", "-ss", str(t), "-i", F,
                    "-frames:v", "1", os.path.join(OUT, name + ".png")], check=True)
    print("wrote", os.path.join(OUT, name + ".png"))

print("== blackdetect (d=0.1 pix_th=0.10) ==")
p = subprocess.run(["ffmpeg", "-hide_banner", "-i", F, "-map", "0:v",
                    "-vf", "blackdetect=d=0.1:pix_th=0.10", "-f", "null", "-"],
                   capture_output=True, text=True)
hits = [l.strip() for l in p.stderr.splitlines() if "black_" in l]
print("\n".join(hits) if hits else "none")

print("== ebur128 ==")
p = subprocess.run(["ffmpeg", "-hide_banner", "-i", F, "-map", "0:a",
                    "-af", "ebur128=peak=true", "-f", "null", "-"],
                   capture_output=True, text=True)
print("\n".join(p.stderr.splitlines()[-16:]))
