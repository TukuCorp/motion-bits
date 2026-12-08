import subprocess
f = r"C:/Users/tukum/Downloads/motion-bits/productions/tuong-gioi-storyboard/runs/ink/tuong-gioi-ink-v4.mp4"
p = subprocess.run(["ffmpeg", "-hide_banner", "-i", f, "-map", "0:v",
                    "-vf", "blackdetect=d=0.1:pix_th=0.10", "-f", "null", "-"],
                   capture_output=True, text=True)
hits = [l.strip() for l in p.stderr.splitlines() if "black_" in l]
print("blackdetect lines (%d):" % len(hits))
for h in hits:
    print(h)
