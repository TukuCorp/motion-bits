import subprocess
import numpy as np

SR = 48000
raw = subprocess.run(["ffmpeg", "-v", "error", "-i", "runs/score/score-ink.wav",
                      "-f", "f32le", "-ac", "1", "-ar", str(SR), "-"],
                     capture_output=True).stdout
a = np.frombuffer(raw, dtype=np.float32)
hits = [(0.1, "drum+ken cry"), (3.6, "chant Hu"), (13.0, "bell"), (15.2, "plate"),
        (21.0, "coins drop"), (24.0, "chieng swell"), (27.4, "chain crack"),
        (34.0, "chant Ho"), (39.0, "gong x2"), (44.8, "choir peak"),
        (48.0, "chieng strike"), (55.5, "boom title")]


def rms(t0, t1):
    seg = a[int(t0 * SR):int(t1 * SR)]
    return float(np.sqrt((seg.astype(np.float64) ** 2).mean())) if len(seg) else 0.0


for t, label in hits:
    before = rms(max(0, t - 0.15), t)
    after = rms(t, t + 0.15)
    # find first 10ms window at/after t-0.05 exceeding 2x before-window rms (or abs floor)
    found = None
    thr = max(2.0 * before, 0.02)
    for off in np.arange(-0.05, 0.30, 0.005):
        if rms(t + off, t + off + 0.03) > thr:
            found = off
            break
    print("%5.1fs %-14s before=%.3f after=%.3f onset_offset=%s" %
          (t, label, before, after, ("none" if found is None else "%+.0fms" % (found * 1000))))
# silence check
for (s0, s1, lab) in [(4.0, 4.3, "cut to black"), (16.5, 17.2, "act break"), (44.9, 45.3, "breath")]:
    print("silence", lab, s0, s1, "rms=%.4f" % rms(s0 + 0.05, s1 - 0.05))
