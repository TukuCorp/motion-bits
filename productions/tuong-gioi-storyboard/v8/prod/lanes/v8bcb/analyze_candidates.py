"""v8bcb: score 4 Flow Music candidates by 5s loudness arc vs B->C->B target.

Target (60s picture, 12x5s blocks):
  blocks 0-2 (0-15s, B open incl b03 start) low
  blocks 3-4 (15-25s, rising b03-b04) mid rising
  blocks 5-8 (25-45s, C full b05-b08) high
  block 9   (45-50s, C peaks at seal) high
  block 10  (50-55s, tear -> poster) falling
  block 11  (55-60s, B returns on poster) low warm

For each candidate WAV: 5s RMS blocks (dBFS) + ebur128 short-term (S)
per 5s window (parsed from ffmpeg ebur128 frame lines, median S).
Slide a 60s window (5s step) over the track; score each window:
  corr with target shape, normalised RMSE, dynamic range,
  mid-start lift, mid-end drop. Composite = corr - rmse_norm.
Writes candidates.json + prints a table. Re-run: python -X utf8 analyze_candidates.py
"""
import json, os, re, subprocess
import numpy as np

SR = 48000
HERE = os.path.dirname(os.path.abspath(__file__))
RAW = os.path.join(HERE, "..", "..", "final", "music-new", "raw")
RAW = os.path.normpath(RAW)
CANDS = [
    ("cand1", "678fe823-58ab-4ecb-a511-c0da54934597", "cand1-678fe823.wav"),
    ("cand2", "f3bf1688-09f0-4702-bdeb-6feb5f9f7b6f", "cand2-f3bf1688.wav"),
    ("cand3", "2e7b7271-9e2f-45e9-9d79-3090f1047831", "cand3-2e7b7271.wav"),
    ("cand4", "4a9eb3ce-69c5-4ede-b8f2-feec8ceef26d", "cand4-4a9eb3ce.wav"),
]
TARGET = np.array([0.25, 0.35, 0.45, 0.60, 0.80, 0.95, 1.00, 1.00, 0.95, 0.90, 0.60, 0.35])


def decode_mono(path):
    raw = subprocess.run(["ffmpeg", "-v", "error", "-i", path, "-map", "0:a:0",
                          "-f", "f32le", "-ac", "1", "-ar", str(SR), "-"],
                         capture_output=True, check=True).stdout
    return np.frombuffer(raw, dtype=np.float32).copy()


def rms_blocks(x, block_s=5.0):
    n = int(block_s * SR)
    out = []
    for i in range(0, len(x) - n + 1, n):
        seg = x[i:i + n].astype(np.float64)
        out.append(round(float(20 * np.log10(np.sqrt(np.mean(seg ** 2)) + 1e-12)), 2))
    return out


def ebur_shorterm(path, total_s):
    """Median ebur128 short-term (S) per 5s window, parsed from frame lines."""
    r = subprocess.run(["ffmpeg", "-hide_banner", "-i", path, "-map", "0:a:0", "-af", "ebur128=peak=true",
                        "-f", "null", "-"], capture_output=True, text=True, encoding="utf-8", errors="replace")
    pts = []
    for m in re.finditer(r"t:\s*([\d.]+).*?\sS:\s*(-?[\d.]+)", r.stderr):
        pts.append((float(m.group(1)), float(m.group(2))))
    out = []
    for a in range(0, int(total_s), 5):
        vals = [v for (t, v) in pts if a <= t < a + 5 and v > -70]
        out.append(round(float(np.median(vals)), 1) if vals else None)
    return out


def score_window(blocks12):
    b = np.array(blocks12, dtype=np.float64)
    rng = b.max() - b.min()
    if rng < 1.0:
        return None
    norm = (b - b.min()) / rng
    rmse = float(np.sqrt(np.mean((norm - TARGET) ** 2)))
    corr = float(np.corrcoef(norm, TARGET)[0, 1]) if np.std(norm) > 0 else 0.0
    start = b[0:3].mean(); mid = b[5:9].mean(); end = b[11]
    lift = float(mid - start); drop = float(mid - end)
    composite = corr - rmse
    return {"blocks_dbfs": [round(float(x), 2) for x in b], "norm": [round(float(x), 2) for x in norm],
            "corr": round(corr, 3), "rmse_norm": round(rmse, 3), "composite": round(composite, 3),
            "range_db": round(float(rng), 2), "lift_mid_minus_start_db": round(lift, 2),
            "drop_mid_minus_end_db": round(drop, 2)}


def main():
    results = {}
    for slug, tid, fname in CANDS:
        path = os.path.join(RAW, fname)
        x = decode_mono(path)
        dur = len(x) / SR
        blocks = rms_blocks(x)
        ebur = ebur_shorterm(path, dur)
        windows = []
        for s in range(0, len(blocks) - 11):
            sc = score_window(blocks[s:s + 12])
            if sc:
                sc["start_s"] = s * 5
                windows.append(sc)
        windows.sort(key=lambda w: w["composite"], reverse=True)
        first60 = score_window(blocks[0:12]) if len(blocks) >= 12 else None
        results[slug] = {"track_id": tid, "file": fname, "duration_s": round(dur, 3),
                         "rms_5s_blocks_dbfs": blocks, "ebur128_shorterm_median_5s": ebur,
                         "first60_score": first60,
                         "top_windows": windows[:3]}
        print(f"== {slug} {tid[:8]} dur {dur:.1f}s blocks {len(blocks)}")
        print("  RMS5:", blocks)
        print("  EBUR S median/5s:", ebur)
        if first60:
            print(f"  first60: composite {first60['composite']} corr {first60['corr']} rmse {first60['rmse_norm']} range {first60['range_db']}dB lift {first60['lift_mid_minus_start_db']} drop {first60['drop_mid_minus_end_db']}")
        for w in windows[:3]:
            print(f"  win @{w['start_s']}s composite {w['composite']} corr {w['corr']} rmse {w['rmse_norm']} range {w['range_db']}dB lift {w['lift_mid_minus_start_db']} drop {w['drop_mid_minus_end_db']}")
            print(f"    blocks: {w['blocks_dbfs']}")
    out = os.path.join(HERE, "candidates.json")
    with open(out, "w", encoding="utf-8") as f:
        json.dump(results, f, indent=2)
    print("wrote", out)


if __name__ == "__main__":
    main()
