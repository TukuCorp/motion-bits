"""v11music: crude voiced-activity check on lullaby candidates vs instrumental bed.
Pitch periodicity per 50 ms frame (autocorr peak in 75-400 Hz) + 1 s RMS gap stats.
Cannot verify lyrics/pronunciation - only that a pitched vocal-like line is present."""
import os
import numpy as np
import subprocess

SR = 48000
HERE = os.path.dirname(os.path.abspath(__file__))


def decode_mono(path):
    cmd = ["ffmpeg", "-v", "error", "-i", path, "-map", "0:a:0", "-f", "f32le",
           "-ac", "1", "-ar", str(SR), "-"]
    raw = subprocess.run(cmd, capture_output=True, check=True).stdout
    return np.frombuffer(raw, dtype=np.float32).astype(np.float64)


def voiced_frac(x, t0=0, t1=60):
    seg = x[int(t0 * SR):int(t1 * SR)]
    frame = int(0.05 * SR); hop = int(0.025 * SR)
    lo = int(SR / 400); hi = int(SR / 75)
    hits = 0; total = 0; pitches = []
    for s in range(0, len(seg) - frame, hop):
        fr = seg[s:s + frame]
        if np.sqrt(np.mean(fr ** 2)) < 0.01:
            continue
        total += 1
        fr = fr - fr.mean()
        ac = np.correlate(fr, fr, mode="full")[len(fr) - 1:]
        if ac[0] <= 0:
            continue
        ac = ac / ac[0]
        lag = lo + int(np.argmax(ac[lo:hi]))
        if ac[lag] > 0.55:
            hits += 1
            pitches.append(SR / lag)
    return hits / max(1, total), (float(np.median(pitches)) if pitches else None), total


for fn in ["lullaby-vi.wav", "lullaby-hum.wav", "cand2a.wav"]:
    x = decode_mono(os.path.join(HERE, "raw", fn))
    n = SR
    m = len(x) // n
    r1 = 20 * np.log10(np.sqrt(np.mean(x[:m * n].reshape(m, n) ** 2, axis=1)) + 1e-12)
    gaps = int(np.sum(r1 < -30))
    print(f"== {fn}")
    for t0 in (0, 60, 120):
        vf, med, tot = voiced_frac(x, t0, t0 + 60)
        print(f"   {t0:3d}-{t0+60:3d}s voiced_frac={vf:.2f} median_pitch={med} frames_above_noise={tot}")
    print(f"   1s RMS: median={np.median(r1):.1f} p10={np.percentile(r1,10):.1f} seconds_below_-30dBFS={gaps}")
    print(f"   first 30 1s RMS: {[round(float(v),1) for v in r1[:30]]}")
