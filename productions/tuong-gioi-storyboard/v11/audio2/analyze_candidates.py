"""v11music2: score Flow candidates by ebur128 short-term (S) median per 5 s
(+ RMS twin-check + BPM autocorr) against the v11 B->C->B arc target.

Film 90 s = 18x5 s blocks. Brief arc: 0-13 B tender, 13-35 B rising,
35-49 C enters, 49-79 C full/biggest (peak at 63.0 = block 12), 79.5 cut,
83-90 B return. Blocks 16-17 of the SOURCE window sit after the imposed
79.5 cut (silence 79.5-83, opening-theme reprise 83-90 in the mix), so the
primary score uses blocks 0-15 (film 0-80 s); the full-18 score is reported
as a secondary column. Every 90 s window (5 s step) is scored:
composite = corr(target) - normalised RMSE, plus range/lift/peak_at.
Run: python -X utf8 analyze_candidates.py"""
import json, os, re, subprocess
import numpy as np
from scipy import signal

SR = 48000
HERE = os.path.dirname(os.path.abspath(__file__))
RAW = os.path.join(HERE, "raw")
CANDS = [
    ("cand1", "28993523-2644-4e69-93ef-2c6cef6c1084", "cand1.wav"),
    ("cand2", "30adcd7b-4b71-437b-8791-a4e71a3a77e3", "cand2.wav"),
    ("cand3", "446c0104-ab77-4827-8314-67ce28b705c2", "cand3.wav"),
    ("cand4a", "7cdfb871-f8a0-4172-be86-632ceffd828a", "cand4a.wav"),
    ("cand4b", "1a3931c1-f4fb-4008-b955-1a1cd1a02af6", "cand4b.wav"),
]
TARGET16 = np.array([0.25, 0.30, 0.38, 0.48, 0.58, 0.65, 0.72, 0.80,
                     0.85, 0.90, 0.93, 0.96, 1.00, 0.97, 0.90, 0.72])
TARGET18 = np.array(list(TARGET16) + [0.25, 0.32])


def decode_mono(path):
    raw = subprocess.run(["ffmpeg", "-v", "error", "-i", path, "-map", "0:a:0",
                          "-f", "f32le", "-ac", "1", "-ar", str(SR), "-"],
                         capture_output=True, check=True).stdout
    return np.frombuffer(raw, dtype=np.float32).copy()


def blocks5(x):
    n = int(5 * SR); out = []
    for i in range(0, len(x) - n + 1, n):
        seg = x[i:i + n].astype(np.float64)
        out.append(round(float(20 * np.log10(np.sqrt(np.mean(seg ** 2)) + 1e-12)), 2))
    return out


def ebur_median5(path, total_s):
    r = subprocess.run(["ffmpeg", "-hide_banner", "-i", path, "-map", "0:a:0",
                        "-af", "ebur128=peak=true", "-f", "null", "-"],
                       capture_output=True, text=True, encoding="utf-8", errors="replace")
    pts = []
    for m in re.finditer(r"t:\s*([\d.]+).*?\sS:\s*(-?[\d.]+)", r.stderr):
        pts.append((float(m.group(1)), float(m.group(2))))
    out = []
    for a in range(0, int(total_s), 5):
        vals = [v for (t, v) in pts if a <= t < a + 5 and v > -70]
        out.append(round(float(np.median(vals)), 1) if vals else None)
    return out


def estimate_bpm(x):
    hop = 512
    f, t, Z = signal.stft(x, fs=SR, window="hann", nperseg=2048, noverlap=2048 - hop)
    mag = np.abs(Z)
    flux = np.maximum(0, np.diff(mag, axis=1)).sum(axis=0)
    flux = flux - flux.mean()
    fps = SR / hop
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
        results.append({"t": round(start / fps, 1), "bpm": round(float(60 * fps / lag), 1),
                        "ac": round(float(ac[lag]), 3)})
    bpms = np.array([r["bpm"] for r in results]) if results else np.array([])
    folded = []
    for b in bpms:
        while b < 60: b *= 2
        while b > 120: b /= 2
        folded.append(b)
    return {"windows": results,
            "median_bpm": round(float(np.median(bpms)), 1) if len(bpms) else None,
            "median_folded_60_120": round(float(np.median(folded)), 1) if folded else None}


def score(blocks, target):
    b = np.array([v for v in blocks if v is not None], dtype=np.float64)
    if len(b) < len(target):
        return None
    b = b[:len(target)]
    rng = b.max() - b.min()
    if rng < 1.0:
        return None
    norm = (b - b.min()) / rng
    rmse = float(np.sqrt(np.mean((norm - target) ** 2)))
    corr = float(np.corrcoef(norm, target)[0, 1]) if np.std(norm) > 0 else 0.0
    return {"blocks": [round(float(x), 1) for x in b], "corr": round(corr, 3),
            "rmse_norm": round(rmse, 3), "composite": round(corr - rmse, 3),
            "range_db": round(float(rng), 1),
            "lift_db": round(float(b[9:14].mean() - b[0:3].mean()), 1),
            "peak_block": int(np.argmax(b)), "peak_at_s": int(np.argmax(b)) * 5}


def main():
    results = {}
    for slug, tid, fname in CANDS:
        path = os.path.join(RAW, fname)
        x = decode_mono(path)
        dur = len(x) / SR
        rms = blocks5(x)
        ebur = ebur_median5(path, dur)
        bpm = estimate_bpm(x)
        wins, wins18 = [], []
        for s in range(0, len(rms) - 17):
            sc = score(rms[s:s + 16], TARGET16)
            if sc:
                sc["start_s"] = s * 5; wins.append(sc)
            if s * 5 + 90 <= int(dur):
                sc18 = score(rms[s:s + 18], TARGET18)
                if sc18:
                    sc18["start_s"] = s * 5; wins18.append(sc18)
        # ebur128-primary ranking of the same windows
        ewins = []
        for s in range(0, len(ebur) - 15):
            blk = ebur[s:s + 16]
            if any(v is None for v in blk):
                continue
            sc = score(blk, TARGET16)
            if sc:
                sc["start_s"] = s * 5; ewins.append(sc)
        wins.sort(key=lambda w: -w["composite"])
        wins18.sort(key=lambda w: -w["composite"])
        ewins.sort(key=lambda w: -w["composite"])
        at0 = score(rms[0:16], TARGET16)
        at0e = score([v for v in ebur[0:16] if v is not None], TARGET16) if len(ebur) >= 16 else None
        results[slug] = {"track_id": tid, "file": fname, "duration_s": round(dur, 3),
                         "rms5_dbfs": rms, "eburS_median5": ebur,
                         "bpm": {"median": bpm["median_bpm"], "folded": bpm["median_folded_60_120"]},
                         "top_rms16": wins[:3], "top_ebur16": ewins[:3],
                         "top_rms18": wins18[:2], "at0_rms16": at0, "at0_ebur16": at0e}
        print(f"== {slug} {tid[:8]} dur {dur:.1f}s bpm med={bpm['median_bpm']} folded={bpm['median_folded_60_120']}")
        print("  RMS5:", rms)
        print("  EBUR S/5s:", ebur)
        for tag, ws in (("RMS16", wins[:3]), ("EBUR16", ewins[:3])):
            for w in ws:
                print(f"  {tag} @{w['start_s']}s comp {w['composite']} corr {w['corr']} rmse {w['rmse_norm']} "
                      f"range {w['range_db']}dB lift {w['lift_db']}dB peak@{w['peak_at_s']}s")
        if at0:
            print(f"  @0 RMS16 comp {at0['composite']} peak@{at0['peak_at_s']}s lift {at0['lift_db']}dB")
        print(flush=True)
    with open(os.path.join(HERE, "candidates.json"), "w", encoding="utf-8") as fh:
        json.dump(results, fh, indent=2)
    print("wrote candidates.json")


if __name__ == "__main__":
    main()
