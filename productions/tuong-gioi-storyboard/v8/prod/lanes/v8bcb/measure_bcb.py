"""Measure final BCB WAV: ffprobe, loudnorm, ebur128 (I/LRA/TP + short-term per 5s),
5s RMS blocks, dip proof. Adapted from measure_final.py (v8audio copy in this lane).
Re-run: python -X utf8 measure_bcb.py
"""
import json, os, re, subprocess
import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = "C:/Users/tukum/Downloads/motion-bits"
WAV = os.path.join(ROOT, "productions/tuong-gioi-storyboard/v8/prod/final/music-new/music-BCB.wav")
SR = 48000


def loudnorm(path):
    r = subprocess.run(["ffmpeg", "-v", "info", "-i", path, "-map", "0:a:0", "-af",
                        "loudnorm=I=-14:TP=-2.0:LRA=11:print_format=json", "-f", "null", "-"],
                       capture_output=True, text=True, encoding="utf-8", errors="replace")
    tail = r.stderr[r.stderr.rfind("[Parsed_loudnorm"):]
    return json.loads(tail[tail.find("{"):tail.rfind("}") + 1])


def ebur128(path):
    r = subprocess.run(["ffmpeg", "-hide_banner", "-i", path, "-map", "0:a:0", "-af", "ebur128=peak=true",
                        "-f", "null", "-"], capture_output=True, text=True, encoding="utf-8", errors="replace")
    tail = r.stderr[r.stderr.rfind("Summary:"):]
    out = {}
    m = re.search(r"I:\s*(-?[\d.]+) LUFS", tail)
    out["I_LUFS"] = float(m.group(1)) if m else None
    m = re.search(r"LRA:\s*([\d.]+) LU", tail)
    out["LRA_LU"] = float(m.group(1)) if m else None
    tp = re.findall(r"Peak:\s*(-?[\d.]+) dBFS", r.stderr)
    out["true_peak_dBFS"] = float(tp[-1]) if tp else None
    pts = []
    for mm in re.finditer(r"t:\s*([\d.]+).*?\sS:\s*(-?[\d.]+)", r.stderr):
        pts.append((float(mm.group(1)), float(mm.group(2))))
    shorterm = []
    for a in range(0, 60, 5):
        vals = [v for (t, v) in pts if a <= t < a + 5 and v > -70]
        shorterm.append({"window_s": f"{a}-{a+5}", "median_S_LUFS": round(float(np.median(vals)), 1) if vals else None,
                         "max_S_LUFS": round(float(np.max(vals)), 1) if vals else None})
    out["shorterm_5s"] = shorterm
    return out


def probe(path):
    r = subprocess.run(["ffprobe", "-v", "error", "-show_entries",
                        "format=duration,size:stream=codec_type,codec_name,sample_rate,channels,width,height",
                        "-of", "json", path], capture_output=True, text=True, encoding="utf-8", errors="replace")
    return json.loads(r.stdout)


def decode(path):
    raw = subprocess.run(["ffmpeg", "-v", "error", "-i", path, "-map", "0:a:0",
                          "-f", "f32le", "-ac", "1", "-ar", str(SR), "-"],
                         capture_output=True, check=True).stdout
    return np.frombuffer(raw, dtype=np.float32).copy()


def rms_db(x, a_s, b_s):
    seg = x[int(a_s * SR):int(b_s * SR)].astype(np.float64)
    return round(float(20 * np.log10(np.sqrt(np.mean(seg ** 2)) + 1e-12)), 1)


def main():
    x = decode(WAV)
    seg_means = {f"{a}-{a+5}": rms_db(x, a, a + 5) for a in range(0, 60, 5)}
    rec = {
        "wav_probe": probe(WAV),
        "wav_loudnorm": loudnorm(WAV),
        "wav_ebur128": ebur128(WAV),
        "rms_5s_blocks_dbFS": seg_means,
        "dip_primary_pre_poster": {
            "before_51.5-52.35": rms_db(x, 51.5, 52.35),
            "centre_52.65-52.95": rms_db(x, 52.65, 52.95),
            "after_53.15-54.0": rms_db(x, 53.15, 54.0)},
        "dip_secondary_pre_tear": {
            "before_48.5-49.4": rms_db(x, 48.5, 49.4),
            "centre_49.7-49.95": rms_db(x, 49.7, 49.95),
            "after_50.15-51.0": rms_db(x, 50.15, 51.0)},
    }
    with open(os.path.join(HERE, "measurements.json"), "w", encoding="utf-8") as f:
        json.dump(rec, f, indent=2)
    print(json.dumps(rec, indent=1), flush=True)
    print("wrote measurements.json")


if __name__ == "__main__":
    main()
