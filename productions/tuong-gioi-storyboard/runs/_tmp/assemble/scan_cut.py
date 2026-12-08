"""Scan the final film 3.5-5.0 s for frame darkness, and print the
first frames of b01/b02 shots for comparison."""
import subprocess

F = r"C:/Users/tukum/Downloads/motion-bits/productions/tuong-gioi-storyboard/runs/ink/tuong-gioi-ink-v4.mp4"
p = subprocess.run(
    ["ffmpeg", "-hide_banner", "-ss", "3.5", "-i", F, "-t", "1.5",
     "-map", "0:v", "-vf", "blackdetect=d=0.03:pix_th=0.10", "-f", "null", "-"],
    capture_output=True, text=True)
print("\n".join(l for l in p.stderr.splitlines() if "black_" in l) or "NO BLACK in 3.5-5.0 (d=0.03)")

# per-frame mean luma 3.8-4.6s via signalstats on a short clip
p2 = subprocess.run(
    ["ffmpeg", "-hide_banner", "-ss", "3.8", "-i", F, "-t", "0.8",
     "-map", "0:v", "-vf", "scale=96:54,signalstats,metadata=print:key=lavfi.signalstats.YAVG",
     "-f", "null", "-"],
    capture_output=True, text=True)
vals = [l.strip() for l in p2.stderr.splitlines()
        if "lavfi.signalstats.YAVG" in l or "pts_time" in l]
print("\n".join(vals[:40]) or "no signalstats")
