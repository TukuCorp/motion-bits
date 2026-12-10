"""1s RMS around cand2 trim boundaries (60-70s start, 120-130s end) - phrase check."""
import subprocess
import numpy as np

SR = 48000
path = "C:/Users/tukum/Downloads/motion-bits/productions/tuong-gioi-storyboard/v8/prod/final/music-new/raw/cand2-f3bf1688.wav"
raw = subprocess.run(["ffmpeg", "-v", "error", "-i", path, "-map", "0:a:0",
                      "-f", "f32le", "-ac", "1", "-ar", str(SR), "-"], capture_output=True, check=True).stdout
x = np.frombuffer(raw, dtype=np.float32).astype(np.float64)


def rms_db(a, b):
    seg = x[int(a * SR):int(b * SR)]
    return round(float(20 * np.log10(np.sqrt(np.mean(seg ** 2)) + 1e-12)), 2)


print("start region 1s RMS 58-72s:")
for s in range(58, 72):
    print(f"  {s}-{s+1}s {rms_db(s, s+1)}")
print("end region 1s RMS 118-132s:")
for s in range(118, 132):
    print(f"  {s}-{s+1}s {rms_db(s, s+1)}")
print("0.25s RMS around 64-66s:")
t = 64.0
while t < 66.0:
    print(f"  {t:.2f}-{t+0.25:.2f}s {rms_db(t, t+0.25)}")
    t += 0.25
