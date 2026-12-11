"""v11music: is the b11 hit the film's biggest transient? Peak per 0.5 s window."""
import os, subprocess
import numpy as np
SR = 48000
HERE = os.path.dirname(os.path.abspath(__file__))


def decode(path):
    cmd = ["ffmpeg", "-v", "error", "-i", path, "-map", "0:a:0", "-f", "f32le",
           "-ac", "2", "-ar", str(SR), "-"]
    raw = subprocess.run(cmd, capture_output=True, check=True).stdout
    return np.frombuffer(raw, dtype=np.float32).reshape(-1, 2).copy().astype(np.float64)


x = decode(os.path.join(HERE, "music-90.wav"))
n = int(0.5 * SR)
m = len(x) // n
peaks = np.abs(x[:m * n].reshape(m, n, 2)).max(axis=(1, 2))
order = np.argsort(peaks)[::-1][:10]
for i in order:
    print(f"peak {peaks[i]:.3f} ({20*np.log10(peaks[i]+1e-12):+.1f} dBFS) at {i*0.5:.1f}-{i*0.5+0.5:.1f} s")
for t in (37.0, 50.0, 65.0, 80.0):
    i = int(t * 2)
    print(f"window @{t}s peak {peaks[i]:.3f}")
print("global peak", float(peaks.max()), "at", float(np.argmax(peaks) * 0.5), "s")
