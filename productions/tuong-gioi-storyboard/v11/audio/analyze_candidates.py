"""v11music: measure Flow candidates (BPM autocorr, key chroma, RMS arcs) and
score every 90 s window against the v11 target loudness shape.
Run: python -X utf8 analyze_candidates.py"""
import json, os, subprocess
import numpy as np
from scipy import signal

SR = 48000
HERE = os.path.dirname(os.path.abspath(__file__))
RAW = os.path.join(HERE, "raw")
FILES = ["cand1.wav", "cand2a.wav", "cand2b.wav", "cand3.wav", "cand4.wav",
         "lullaby-vi.wav", "lullaby-hum.wav"]


def decode_mono(path):
    cmd = ["ffmpeg", "-v", "error", "-i", path, "-map", "0:a:0", "-f", "f32le",
           "-ac", "1", "-ar", str(SR), "-"]
    raw = subprocess.run(cmd, capture_output=True, check=True).stdout
    return np.frombuffer(raw, dtype=np.float32).astype(np.float64)


def rms_blocks(x, block_s):
    n = int(block_s * SR)
    m = len(x) // n
    seg = x[:m * n].reshape(m, n)
    return 20 * np.log10(np.sqrt(np.mean(seg ** 2, axis=1)) + 1e-12)


def estimate_bpm(x):
    hop = 512
    # onset envelope: high-frequency-content-ish energy flux on 1024-pt stft mag
    f, t, Z = signal.stft(x, fs=SR, window="hann", nperseg=2048, noverlap=2048 - hop)
    mag = np.abs(Z)
    flux = np.maximum(0, np.diff(mag, axis=1)).sum(axis=0)
    flux = flux - flux.mean()
    fps = SR / hop
    # windowed autocorr in 12 s windows, keep loud ones
    results = []
    win = int(12 * fps)
    for start in range(0, len(flux) - win, win // 2):
        seg = flux[start:start + win]
        if np.std(seg) < 1e-9:
            continue
        ac = np.correlate(seg, seg, mode="full")[len(seg) - 1:]
        ac = ac / (ac[0] + 1e-12)
        lo = int(fps * 60 / 170); hi = int(fps * 60 / 45)
        lag = lo + int(np.argmax(ac[lo:hi]))
        bpm = 60 * fps / lag
        results.append({"t": round(start / fps, 1), "bpm": round(float(bpm), 1),
                        "ac": round(float(ac[lag]), 3), "rms_db": round(float(20 * np.log10(np.std(seg) + 1e-12)), 1)})
    bpms = np.array([r["bpm"] for r in results])
    acs = np.array([r["ac"] for r in results])
    med = float(np.median(bpms)) if len(bpms) else None
    # octave-folded median near 80: map bpm into [60,120] by doubling/halving
    folded = []
    for b in bpms:
        while b < 60: b *= 2
        while b > 120: b /= 2
        folded.append(b)
    near80 = [b for b in folded if 70 <= b <= 90]
    return {"windows": results, "median_bpm": med,
            "median_folded_60_120": float(np.median(folded)) if folded else None,
            "frac_windows_75_85_folded": round(len(near80) / max(1, len(folded)), 2)}


KRUM_MAJOR = np.array([6.35, 2.23, 3.48, 2.33, 4.38, 4.09, 2.52, 5.19, 2.39, 3.66, 2.29, 2.88])
KRUM_MINOR = np.array([6.33, 2.68, 3.52, 5.38, 2.60, 3.53, 2.54, 4.75, 3.98, 2.69, 3.34, 3.17])
NAMES = ["C", "C#", "D", "D#", "E", "F", "F#", "G", "G#", "A", "A#", "B"]


def estimate_key(x):
    # pooled chroma over loud 4 s grains
    f, t, Z = signal.stft(x, fs=SR, window="hann", nperseg=8192, noverlap=4096)
    power = (np.abs(Z) ** 2)
    freqs = f
    chroma = np.zeros(12)
    for pc in range(12):
        lo = 55 * 2 ** ((pc - 9) / 12)  # A1=55Hz pc=9 reference band edges approx
        mask = (freqs >= lo * 2 ** (-1 / 24)) & (freqs < lo * 2 ** (1 / 24))
        # sum over octaves: use midi coverage instead
    # midi-based chroma (cleaner)
    chroma = np.zeros(12)
    midi = np.round(69 + 12 * np.log2(np.maximum(freqs, 1e-9) / 440)).astype(int)
    valid = (freqs >= 50) & (freqs <= 4000)
    pooled = power.mean(axis=1)
    for mval, p in zip(midi[valid], pooled[valid]):
        chroma[mval % 12] += p
    chroma = chroma / (chroma.sum() + 1e-12)
    scores = []
    for root in range(12):
        for mode, prof in (("major", KRUM_MAJOR), ("minor", KRUM_MINOR)):
            p = np.roll(prof, root)
            p = (p - p.mean()) / (p.std() + 1e-12)
            c = (chroma - chroma.mean()) / (chroma.std() + 1e-12)
            scores.append((float(np.corrcoef(c, p)[0, 1]), f"{NAMES[root]} {mode}"))
    scores.sort(reverse=True)
    dmin = [s for s in scores if s[1] == "D minor"][0]
    rank = [s[1] for s in scores].index("D minor") + 1
    return {"top3": [(round(s, 3), n) for s, n in scores[:3]],
            "d_minor_corr": round(dmin[0], 3), "d_minor_rank": rank,
            "chroma": [round(float(c), 3) for c in chroma]}


TARGET = np.array([0.30, 0.35, 0.40, 0.50, 0.60, 0.65, 0.70, 0.80, 0.80,
                   0.85, 0.88, 0.90, 0.95, 1.00, 0.75, 0.45, 0.30, 0.25])


def score_windows(rms5):
    out = []
    n = len(TARGET)
    for start_block in range(0, len(rms5) - n + 1):
        w = rms5[start_block:start_block + n]
        if w.max() - w.min() < 3:
            continue
        wn = (w - w.min()) / (w.max() - w.min() + 1e-12)
        corr = float(np.corrcoef(wn, TARGET)[0, 1])
        nrmse = float(np.sqrt(np.mean((wn - TARGET) ** 2)))
        peak_block = int(np.argmax(w))
        out.append({"start_s": start_block * 5, "composite": round(corr - nrmse, 3),
                    "corr": round(corr, 3), "nrmse": round(nrmse, 3),
                    "range_db": round(float(w.max() - w.min()), 1),
                    "lift_db": round(float(w[10:14].mean() - w[0:3].mean()), 1),
                    "drop_db": round(float(w[10:14].mean() - w[15:18].mean()), 1),
                    "peak_at_s": start_block * 5 + peak_block * 5})
    out.sort(key=lambda d: -d["composite"])
    return out[:3]


def main():
    results = {}
    for fn in FILES:
        path = os.path.join(RAW, fn)
        x = decode_mono(path)
        dur = len(x) / SR
        r1 = rms_blocks(x, 1.0)
        r5 = rms_blocks(x, 5.0)
        bpm = estimate_bpm(x)
        key = estimate_key(x)
        active_frac = float(np.mean(r1 > -35))
        entry = {"dur_s": round(dur, 3), "rms5_dbfs": [round(float(v), 1) for v in r5],
                 "rms1_median_dbfs": round(float(np.median(r1)), 1),
                 "active_frac_above_-35dbfs_1s": round(active_frac, 2),
                 "bpm": bpm, "key": key}
        if fn.startswith("cand"):
            entry["best_windows"] = score_windows(r5)
        results[fn] = entry
        print(f"== {fn} dur={dur:.1f}s bpm_med={bpm['median_bpm']} folded={bpm['median_folded_60_120']} "
              f"key_top={key['top3'][0]} dmin_rank={key['d_minor_rank']}", flush=True)
        if fn.startswith("cand"):
            for w in entry["best_windows"]:
                print("   window", w, flush=True)
    with open(os.path.join(HERE, "candidates.json"), "w", encoding="utf-8") as fh:
        json.dump(results, fh, indent=2)
    print("wrote candidates.json")


if __name__ == "__main__":
    main()
