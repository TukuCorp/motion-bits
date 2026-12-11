"""v11music verification: ffprobe + loudnorm + ebur128 on music-90.wav, stem
silence/active checks (bed cut at 79.5, lullaby states), grid.json sanity.
Run: python -X utf8 measure_v11.py"""
import json, os, subprocess, re
import numpy as np

SR = 48000
HERE = os.path.dirname(os.path.abspath(__file__))
WAV = os.path.join(HERE, "music-90.wav")


def ffprobe(path):
    r = subprocess.run(["ffprobe", "-v", "error", "-show_entries",
                        "format=duration,size:stream=codec_name,sample_rate,channels,width,height",
                        "-of", "json", path], capture_output=True, text=True, encoding="utf-8", check=True)
    return json.loads(r.stdout)


def loudnorm_measure(path):
    r = subprocess.run(["ffmpeg", "-v", "info", "-i", path, "-af",
                        "loudnorm=I=-14:TP=-2.0:LRA=11:print_format=json", "-f", "null", "-"],
                       capture_output=True, text=True, encoding="utf-8", errors="replace")
    tail = r.stderr[r.stderr.rfind("[Parsed_loudnorm"):]
    return json.loads(tail[tail.find("{"):tail.rfind("}") + 1])


def ebur128(path):
    r = subprocess.run(["ffmpeg", "-i", path, "-af", "ebur128=peak=true", "-f", "null", "-"],
                       capture_output=True, text=True, encoding="utf-8", errors="replace")
    m = re.findall(r"I:\s*(-?[\d.]+) LUFS.*?LRA:\s*([\d.]+) LU.*?Peak:\s*(-?[\d.]+) dBFS", r.stderr, re.S)
    return m[-1] if m else None


def decode(path):
    cmd = ["ffmpeg", "-v", "error", "-i", path, "-map", "0:a:0", "-f", "f32le",
           "-ac", "2", "-ar", str(SR), "-"]
    raw = subprocess.run(cmd, capture_output=True, check=True).stdout
    return np.frombuffer(raw, dtype=np.float32).reshape(-1, 2).copy().astype(np.float64)


def rms_db(x, t0, t1):
    seg = x[int(t0 * SR):int(t1 * SR)]
    return float(20 * np.log10(np.sqrt(np.mean(seg ** 2)) + 1e-12))


def main():
    out = {"ffprobe": ffprobe(WAV), "loudnorm": loudnorm_measure(WAV), "ebur128_I_LRA_TP": ebur128(WAV)}
    print("music-90.wav ffprobe:", json.dumps(out["ffprobe"]), flush=True)
    print("loudnorm:", out["loudnorm"], flush=True)
    print("ebur128 I/LRA/TP:", out["ebur128_I_LRA_TP"], flush=True)
    mix = decode(WAV)
    checks = {
        "rms_1s_at_b11_hit_65.0-66.0": round(rms_db(mix, 65.0, 66.0), 1),
        "rms_1s_before_hit_63.0-64.0": round(rms_db(mix, 63.0, 64.0), 1),
        "rms_1s_after_hit_67.0-68.0": round(rms_db(mix, 67.0, 68.0), 1),
        "rms_cut_gap_79.7-80.1_excl_boom": round(rms_db(mix, 79.7, 80.1), 1),
        "rms_cut_gap_81.0-82.9": round(rms_db(mix, 81.0, 82.9), 1),
        "rms_b13_lullaby_84.0-89.0": round(rms_db(mix, 84.0, 89.0), 1),
        "rms_b01_open_1.0-5.0": round(rms_db(mix, 1.0, 5.0), 1),
        "rms_b12_drone_76.0-79.0": round(rms_db(mix, 76.0, 79.0), 1),
    }
    print("mix RMS checks:", checks, flush=True)
    stems = {}
    for name in ("stem-bed-90.wav", "stem-lullaby-90.wav", "stem-sfx-90.wav"):
        p = os.path.join(HERE, name)
        x = decode(p)
        stems[name] = {"dur_s": round(len(x) / SR, 3),
                       "rms_bed_after_cut_80-90": round(rms_db(x, 80, 90), 1),
                       "rms_0-6": round(rms_db(x, 0, 6), 1),
                       "rms_63-71_b11": round(rms_db(x, 63, 71), 1),
                       "rms_83-90_b13": round(rms_db(x, 83, 90), 1)}
        print(name, stems[name], flush=True)
    grid = json.load(open(os.path.join(HERE, "grid.json"), encoding="utf-8"))
    gcheck = {"bpm": grid["bpm"], "n_downbeats": len(grid["downbeats_s"]),
              "first_downbeat": grid["downbeats_s"][0], "last_downbeat": grid["downbeats_s"][-1],
              "n_beats": len(grid["beats_s"]), "n_hit_times": len(grid["hit_times_s"]),
              "hit_min": min(grid["hit_times_s"]), "hit_max": max(grid["hit_times_s"])}
    print("grid:", gcheck, flush=True)
    out["mix_rms_checks"] = checks; out["stems"] = stems; out["grid_check"] = gcheck
    json.dump(out, open(os.path.join(HERE, "measurements.json"), "w", encoding="utf-8"), indent=2)
    print("wrote measurements.json")


if __name__ == "__main__":
    main()
