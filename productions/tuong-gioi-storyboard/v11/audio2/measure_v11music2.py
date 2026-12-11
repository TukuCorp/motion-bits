"""v11music2: measure music-90.wav + stem-sfx-90.wav (ffprobe, loudnorm,
ebur128, per-5s arc, dip/cut/reprise proofs). Base: copied measure_final.py.
Run: python -X utf8 measure_v11music2.py"""
import json, os, re, subprocess, sys
import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
SR = 48000
WAV = sys.argv[1] if len(sys.argv) > 1 else os.path.join(HERE, "music-90.wav")
STEM = sys.argv[2] if len(sys.argv) > 2 else os.path.join(HERE, "stem-sfx-90.wav")


def loudnorm(path):
    r = subprocess.run(["ffmpeg", "-v", "info", "-i", path, "-af",
                        "loudnorm=I=-14:TP=-2.0:LRA=11:print_format=json",
                        "-f", "null", "-"], capture_output=True, text=True, encoding="utf-8", errors="replace")
    tail = r.stderr[r.stderr.rfind("[Parsed_loudnorm"):]
    return json.loads(tail[tail.find("{"):tail.rfind("}") + 1])


def ebur128(path):
    r = subprocess.run(["ffmpeg", "-v", "info", "-i", path, "-af", "ebur128=peak=true",
                        "-f", "null", "-"], capture_output=True, text=True, encoding="utf-8", errors="replace")
    tail = r.stderr[r.stderr.rfind("Summary:"):]
    out = {}
    m = re.search(r"I:\s*(-?[\d.]+) LUFS", tail)
    out["I_LUFS"] = float(m.group(1)) if m else None
    m = re.search(r"(?:True peak|Peak):\s*(-?[\d.]+) dBFS", r.stderr)
    out["peak_dBFS"] = float(m.group(1)) if m else None
    m = re.search(r"LRA:\s*([\d.]+) LU", tail)
    out["LRA_LU"] = float(m.group(1)) if m else None
    pts = [(float(mm.group(1)), float(mm.group(2)))
           for mm in re.finditer(r"t:\s*([\d.]+).*?\sS:\s*(-?[\d.]+)", r.stderr)]
    out["S_median_5s"] = [round(float(np.median([v for (t, v) in pts if a <= t < a + 5 and v > -70] or [None])), 1)
                          if any(a <= t < a + 5 and v > -70 for (t, v) in pts) else None
                          for a in range(0, 90, 5)]
    out["S_max_5s"] = [round(max([v for (t, v) in pts if a <= t < a + 5 and v > -70] or [-99]), 1)
                       for a in range(0, 90, 5)]
    return out


def probe(path):
    r = subprocess.run(["ffprobe", "-v", "error", "-show_entries",
                        "format=duration,size:stream=codec_type,codec_name,sample_rate,channels,width,height",
                        "-of", "json", path], capture_output=True, text=True)
    return json.loads(r.stdout)


def decode(path):
    raw = subprocess.run(["ffmpeg", "-v", "error", "-i", path, "-map", "0:a:0",
                          "-f", "f32le", "-ac", "1", "-ar", str(SR), "-"],
                         capture_output=True, check=True).stdout
    return np.frombuffer(raw, dtype=np.float32).copy()


def rms_db(x, a_s, b_s):
    seg = x[int(a_s * SR):int(b_s * SR)]
    return round(float(20 * np.log10(np.sqrt(np.mean(seg ** 2)) + 1e-12)), 1)


def main():
    x = decode(WAV)
    xs = decode(STEM)
    seg5 = {f"{a}-{a+5}": rms_db(x, a, a + 5) for a in range(0, 90, 5)}
    a83 = x[int(83 * SR):int(90 * SR)]
    a07 = x[int(0 * SR):int(7 * SR)]
    n = min(len(a83), len(a07))
    corr = float(np.corrcoef(a83[:n], a07[:n])[0, 1]) if n > 1000 else None
    rec = {
        "wav_probe": probe(WAV),
        "wav_loudnorm": loudnorm(WAV),
        "wav_ebur128": ebur128(WAV),
        "rms_5s_blocks_dbFS": seg5,
        "dip_pre63": {"before_61.0-62.3": rms_db(x, 61.0, 62.3),
                      "centre_62.55-62.95": rms_db(x, 62.55, 62.95),
                      "after_63.15-64.5": rms_db(x, 63.15, 64.5)},
        "cut_gap_79.5-83": {"before_78.0-79.3": rms_db(x, 78.0, 79.3),
                            "gap_79.7-82.9": rms_db(x, 79.7, 82.9),
                            "return_83.2-86": rms_db(x, 83.2, 86.0),
                            "end_87-89.8": rms_db(x, 87.0, 89.8)},
        "reprise_corr_83-90_vs_0-7": round(corr, 4) if corr is not None else None,
        "stem_probe": probe(STEM),
        "stem_rms_at_biggest_hit_63-64": rms_db(xs, 63.0, 64.0),
        "stem_rms_1s_before_hit_61-62": rms_db(xs, 61.0, 62.0),
        "stem_rms_gap_eye_79.7-82.9": rms_db(xs, 79.7, 82.9),
    }
    out_name = "measurements.json" if len(sys.argv) <= 1 else "measurements" + os.path.basename(WAV).replace("music-90", "").replace(".wav", "") + ".json"
    with open(os.path.join(HERE, out_name), "w", encoding="utf-8") as f:
        json.dump(rec, f, indent=2)
    print(json.dumps(rec, indent=1))


if __name__ == "__main__":
    main()
