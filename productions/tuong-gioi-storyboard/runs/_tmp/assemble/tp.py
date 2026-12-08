import subprocess
f = r"C:/Users/tukum/Downloads/motion-bits/productions/tuong-gioi-storyboard/runs/ink/tuong-gioi-ink-v4.mp4"
p = subprocess.run(["ffmpeg", "-hide_banner", "-i", f, "-map", "0:a",
                    "-af", "ebur128=peak=true", "-f", "null", "-"],
                   capture_output=True, text=True)
for line in p.stderr.splitlines():
    if "true peak" in line.lower() or "Peak:" in line:
        print(line.strip())
print("---- summary tail ----")
print("\n".join(p.stderr.splitlines()[-14:]))
