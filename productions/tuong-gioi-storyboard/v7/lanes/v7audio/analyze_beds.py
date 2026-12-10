"""1 s RMS curves for fallback bed candidates + 22 s window scoring."""
import subprocess
import numpy as np

SR = 48000
FILES = {
    "Yearning - Nat Keefe": "C:/Users/tukum/Downloads/motion-bits/_mb/v6audio/Yearning - Nat Keefe.mp3",
    "Samurai Showdown - Sir Cubworth": "C:/Users/tukum/Downloads/motion-bits/_mb/v6audio/Samurai Showdown - Sir Cubworth.mp3",
}

def decode(path):
    cmd = ["ffmpeg", "-v", "error", "-i", path, "-f", "f32le", "-ac", "1", "-ar", str(SR), "-"]
    raw = subprocess.run(cmd, capture_output=True).stdout
    return np.frombuffer(raw, dtype=np.float32).copy()

def rms1s(a):
    n = len(a) // SR
    seg = a[: n * SR].reshape(n, SR)
    return np.sqrt((seg.astype(np.float64) ** 2).mean(axis=1))

for name, path in FILES.items():
    a = decode(path)
    r = rms1s(a)
    db = 20 * np.log10(np.maximum(r, 1e-9))
    print(f"\n=== {name} dur={len(a)/SR:.1f}s 1s RMS dBFS ===")
    for i in range(0, len(db), 10):
        print(f"{i:3d}s: " + " ".join(f"{v:5.1f}" for v in db[i:i+10]))
    # score every 22s window (1s steps): want quiet(0-7) < swell(8-15) < drive(16-21), resolve last sec lower
    best = []
    for s in range(0, len(db) - 22):
        w = db[s:s+22]
        quiet = w[0:8].mean(); swell = w[8:16].mean(); drive = w[16:22].mean()
        # arc score: rising means; resolve: last 1s below drive
        score = (swell - quiet) + (drive - swell) + 0.5 * (drive - w[21])
        # penalize very quiet overall (inaudible bed) and clipping-hot
        score -= max(0.0, -28 - quiet) * 0.3
        best.append((score, s, quiet, swell, drive, w[21]))
    best.sort(reverse=True)
    print("top windows (score,start,quiet,swell,drive,last1s):")
    for b in best[:8]:
        print(f"  score={b[0]:.1f} start={b[1]}s quiet={b[2]:.1f} swell={b[3]:.1f} drive={b[4]:.1f} last={b[5]:.1f}")
