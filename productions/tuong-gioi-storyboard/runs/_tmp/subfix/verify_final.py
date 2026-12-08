"""Final-file verifications on the re-rendered film: ffprobe,
ebur128, blackdetect, plus frames at the eight cue midpoints
(downscaled to 400px wide for the phone-width re-check)."""
import os
import subprocess

import cv2

SB = r"C:/Users/tukum/Downloads/motion-bits/productions/tuong-gioi-storyboard"
F = os.path.join(SB, "runs/ink/tuong-gioi-ink-v4.mp4")
OUT = os.path.join(SB, "runs/_tmp/subfix/finalframes")
os.makedirs(OUT, exist_ok=True)

print("== ffprobe ==")
p = subprocess.run(["ffprobe", "-v", "error",
    "-show_entries", "stream=index,codec_type,codec_name,width,height,"
                      "r_frame_rate,pix_fmt,channels,sample_rate",
    "-show_entries", "format=duration,size",
    "-of", "default=noprint_wrappers=1", F],
    capture_output=True, text=True)
print(p.stdout)

print("== blackdetect (d=0.1 pix_th=0.10) ==")
p = subprocess.run(["ffmpeg", "-hide_banner", "-i", F, "-map", "0:v",
                    "-vf", "blackdetect=d=0.1:pix_th=0.10",
                    "-f", "null", "-"],
                   capture_output=True, text=True)
hits = [l.strip() for l in p.stderr.splitlines() if "black_" in l]
print("\n".join(hits) if hits else "none")

print("== ebur128 ==")
p = subprocess.run(["ffmpeg", "-hide_banner", "-i", F, "-map", "0:a",
                    "-af", "ebur128=peak=true", "-f", "null", "-"],
                   capture_output=True, text=True)
print("\n".join(p.stderr.splitlines()[-16:]))

CUES = [("s1", 2.0), ("s2", 6.5), ("s3", 15.0), ("s4", 19.0),
        ("s5", 23.0), ("s6", 31.0), ("s7", 48.0), ("s8", 53.0)]
for cid, t in CUES:
    full = os.path.join(OUT, "final-" + cid + ".png")
    subprocess.run(["ffmpeg", "-y", "-v", "error", "-ss", str(t), "-i", F,
                    "-frames:v", "1", full], check=True)
    img = cv2.imread(full)
    small = cv2.resize(img, (400, 225), interpolation=cv2.INTER_AREA)
    phone = os.path.join(OUT, "finalphone-" + cid + ".png")
    cv2.imwrite(phone, small)
    print("wrote", full, "and", phone)
