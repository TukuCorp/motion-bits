"""Measure final v8 audio WAVs+MP4s: ffprobe, loudnorm, ebur128, dip RMS, video-copy check."""
import json, os, re, subprocess
import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = "C:/Users/tukum/Downloads/motion-bits"
PROD = os.path.join(ROOT, "productions/tuong-gioi-storyboard/v8/prod")
AUDIO = os.path.join(PROD, "audio")
SILENT = os.path.join(PROD, "tuong-gioi-v8-silent.mp4")
SLUGS = ["A-ru", "B-hanh-trinh", "C-su-thi"]
SR = 48000


def loudnorm(path):
    r = subprocess.run(["ffmpeg", "-v", "info", "-i", path, "-af",
                        "loudnorm=I=-14:TP=-2.0:LRA=11:print_format=json",
                        "-f", "null", "-"], capture_output=True, text=True)
    tail = r.stderr[r.stderr.rfind("[Parsed_loudnorm"):]
    return json.loads(tail[tail.find("{"):tail.rfind("}") + 1])


def ebur128(path):
    r = subprocess.run(["ffmpeg", "-v", "info", "-i", path, "-af", "ebur128",
                        "-f", "null", "-"], capture_output=True, text=True)
    tail = r.stderr[r.stderr.rfind("Summary:"):]
    out = {}
    m = re.search(r"I:\s*(-?[\d.]+) LUFS", tail)
    out["I_LUFS"] = float(m.group(1)) if m else None
    m = re.search(r"(?:True peak|Peak):\s*(-?[\d.]+) dBFS", r.stderr)
    out["peak_dBFS"] = float(m.group(1)) if m else None
    m = re.search(r"LRA:\s*([\d.]+) LU", tail)
    out["LRA_LU"] = float(m.group(1)) if m else None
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


def streamhash(path):
    r = subprocess.run(["ffmpeg", "-v", "error", "-i", path, "-map", "0:v:0",
                        "-c", "copy", "-f", "streamhash", "-hash", "md5", "-"],
                       capture_output=True, text=True)
    return r.stdout.strip()


results = {}
silent_hash = streamhash(SILENT)
print("silent video hash:", silent_hash, flush=True)
for slug in SLUGS:
    wav = os.path.join(AUDIO, f"tuong-gioi-v8-{slug}.wav")
    mp4 = os.path.join(AUDIO, f"tuong-gioi-v8-{slug}.mp4")
    x = decode(wav)
    seg_means = {}
    for a in range(0, 60, 5):
        seg_means[f"{a}-{a+5}"] = rms_db(x, a, a + 5)
    rec = {
        "wav_probe": probe(wav),
        "wav_loudnorm": loudnorm(wav),
        "wav_ebur128": ebur128(wav),
        "mp4_probe": probe(mp4),
        "mp4_loudnorm_audio": loudnorm(mp4),
        "mp4_video_hash_matches_silent": streamhash(mp4) == silent_hash,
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
    results[slug] = rec
    print(slug, json.dumps(rec, indent=1), flush=True)

with open(os.path.join(HERE, "measurements.json"), "w", encoding="utf-8") as f:
    json.dump(results, f, indent=2)
print("wrote measurements.json")
