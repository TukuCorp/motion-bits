"""v11music2 refine: 1 s RMS detail for shortlisted windows (entry phrase,
63 s hit zone, 79.5 cut zone, 83-90 end zone) + per-5s ebur S max.
Run: python -X utf8 refine_windows.py"""
import json, os, re, subprocess
import numpy as np

SR = 48000
HERE = os.path.dirname(os.path.abspath(__file__))
RAW = os.path.join(HERE, "raw")
SHORTLIST = [("cand3", "cand3.wav", 0), ("cand3", "cand3.wav", 10),
             ("cand4b", "cand4b.wav", 0), ("cand1", "cand1.wav", 0),
             ("cand1", "cand1.wav", 5), ("cand2", "cand2.wav", 0)]


def decode_mono(path):
    raw = subprocess.run(["ffmpeg", "-v", "error", "-i", path, "-map", "0:a:0",
                          "-f", "f32le", "-ac", "1", "-ar", str(SR), "-"],
                         capture_output=True, check=True).stdout
    return np.frombuffer(raw, dtype=np.float32).copy()


def rms1(x, a_s, b_s):
    seg = x[int(a_s * SR):int(b_s * SR)].astype(np.float64)
    if len(seg) < 10:
        return None
    return round(float(20 * np.log10(np.sqrt(np.mean(seg ** 2)) + 1e-12)), 1)


def ebur_pts(path):
    r = subprocess.run(["ffmpeg", "-hide_banner", "-i", path, "-map", "0:a:0",
                        "-af", "ebur128=peak=true", "-f", "null", "-"],
                       capture_output=True, text=True, encoding="utf-8", errors="replace")
    return [(float(m.group(1)), float(m.group(2)))
            for m in re.finditer(r"t:\s*([\d.]+).*?\sS:\s*(-?[\d.]+)", r.stderr)]


def main():
    out = {}
    cache = {}
    for slug, fname, start in SHORTLIST:
        path = os.path.join(RAW, fname)
        if slug not in cache:
            cache[slug] = (decode_mono(path), ebur_pts(path))
        x, pts = cache[slug]
        key = f"{slug}@{start}"
        rec = {
            "entry_1s": [rms1(x, start + a, start + a + 1) for a in range(0, 15)],
            "hit_zone_58_70_1s": [rms1(x, start + a, start + a + 1) for a in range(58, 70)],
            "cut_zone_75_90_1s": [rms1(x, start + a, start + a + 1) for a in range(75, 90)],
            "eburS_max_5s_film": [
                round(max([v for (t, v) in pts if start + a <= t < start + a + 5 and v > -70] or [-99]), 1)
                for a in range(0, 90, 5)],
        }
        out[key] = rec
        print(f"== {key}")
        print("  entry 0-15s 1sRMS:", rec["entry_1s"])
        print("  film58-70 1sRMS:", rec["hit_zone_58_70_1s"])
        print("  film75-90 1sRMS:", rec["cut_zone_75_90_1s"])
        print("  eburS max/5s film:", rec["eburS_max_5s_film"])
        print(flush=True)
    with open(os.path.join(HERE, "windows_refine.json"), "w", encoding="utf-8") as fh:
        json.dump(out, fh, indent=2)
    print("wrote windows_refine.json")


if __name__ == "__main__":
    main()
