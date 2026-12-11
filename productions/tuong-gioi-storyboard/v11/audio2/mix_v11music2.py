"""v11music2: v8-style B->C->B instrumental score for v11, 90 s, NO sung vocal.

Bed: Flow Music cand4b (raw/cand4b.wav, id 1a3931c1-f4fb-4008-b955-1a1cd1a02af6)
from 0.000 s (natural intro; picked by ebur128 short-term/5s arc score, see
analyze_candidates.py), tempo-conformed 80.4 -> 80.0 BPM (atempo 0.99502).
ONE continuous source window 0-79.5 s in film time with an expansive gain
ride (-3.5 dB tender shelf 0-13 s -> +2.5 dB climax shelf at 63 s; cand3
test mixes with tailored rides were rejected - see NOTES.md), bed-only
dip -24 dB 62.50-63.00 (the
~0.5 s suckback/silence right before b11 at 63.0 per brief; beats-v11 sfx
timing 64.5/65.25 is overridden by the brief), hard cut to digital silence
79.50-83.00 (b12 eye opening = beat start 75 + suckback sfx t 4.5), then
83-90 s B theme returns warm as a reprise of the opening 7 s phrase of the
SAME track (source 0-7 s), so the B melody is literally audible at start
and end. No vocal, no lullaby singing, no SFX inside music-90.wav (clean).
SFX stem (separate file, for v11asm): major-cut hits from the licensed
V/audio/sfx pack + low drone layer; biggest-hit stack (hit+thunder+boom)
at 63.0 s in the stem.
Master: two-pass loudnorm TP ceiling -2.8 dBTP, target I iterated to land
measured -14 LUFS. Helpers (fade/dip/write) from the copied mix_v8.py base.
Run: python -X utf8 mix_v11music2.py"""
import json, os, subprocess, sys
import numpy as np

SR = 48000
DUR = 90.0
N = int(DUR * SR)
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import mix_v8  # copied base (helpers)
ROOT = "C:/Users/tukum/Downloads/motion-bits"
V11 = os.path.join(ROOT, "productions/tuong-gioi-storyboard/v11")
BED_SRC = os.path.join(HERE, os.environ.get("VM2_BED", "raw/cand4b.wav"))
TRIM_S = float(os.environ.get("VM2_TRIM", "0"))
TAG = os.environ.get("VM2_TAG", "")
SFX_DIR = os.path.join(V11, "audio/sfx")
OUT_WAV = os.path.join(HERE, f"music-90{'-' + TAG if TAG else ''}.wav")
RAW_MIX = os.path.join(HERE, f"raw-mix{'-' + TAG if TAG else ''}-90.wav")
BED_BPM_MEAS = float(os.environ.get("VM2_BPM", "80.4"))
CUT_S = 79.5
DIP_S, DIP_E = 62.50, 63.00
BIGGEST_HIT_S = 63.0
RETURN_S = 83.0


def decode(path, atempo=None):
    af = ""
    if atempo:
        chain, f = [], atempo
        while f < 0.5:
            chain.append("atempo=0.5"); f /= 0.5
        while f > 2.0:
            chain.append("atempo=2.0"); f /= 2.0
        chain.append(f"atempo={f}")
        af = ",".join(chain) + ","
    cmd = ["ffmpeg", "-v", "error", "-i", path, "-map", "0:a:0", "-af", af + "aresample=48000",
           "-f", "f32le", "-ac", "2", "-ar", str(SR), "-"]
    raw = subprocess.run(cmd, capture_output=True, check=True).stdout
    return np.frombuffer(raw, dtype=np.float32).reshape(-1, 2).copy().astype(np.float64)


def env_from_points(points, n=N):
    ts = np.array([p[0] for p in points]); vs = np.array([p[1] for p in points])
    return np.interp(np.arange(n) / SR, ts, vs)


def db_env(points_db, n=N):
    return env_from_points([(t, 10 ** (db / 20.0)) for t, db in points_db], n)


def add_hit(mix, seg, at_s, target_peak, dur_s, fade_out_s=0.15):
    seg = seg[:int(dur_s * SR)]
    peak = float(np.abs(seg).max())
    if peak > 1e-6:
        seg = seg * (target_peak / peak)
    seg = seg * mix_v8.fade_env(len(seg), 0.005, fade_out_s)[:, None]
    start = int(round(at_s * SR)); n = min(len(seg), len(mix) - start)
    if n > 0:
        mix[start:start + n] += seg[:n]
    return {"at_s": at_s, "target_peak": target_peak, "dur_s": dur_s, "placed_s": round(n / SR, 3)}


def loudnorm_two_pass_tp(raw_path, out_path, target_i=-14.0, target_tp=-2.8):
    meas = ["ffmpeg", "-v", "info", "-i", raw_path, "-af",
            f"loudnorm=I={target_i}:TP={target_tp}:LRA=11:print_format=json", "-f", "null", "-"]
    r = subprocess.run(meas, capture_output=True, text=True, encoding="utf-8", errors="replace")
    tail = r.stderr[r.stderr.rfind("[Parsed_loudnorm"):]
    m = json.loads(tail[tail.find("{"):tail.rfind("}") + 1])
    lin = "true" if float(m["input_tp"]) <= target_tp else "false"
    finals = ":".join(["measured_I=%s" % m["input_i"], "measured_TP=%s" % m["input_tp"],
                       "measured_LRA=%s" % m["input_lra"], "measured_thresh=%s" % m["input_thresh"],
                       "offset=%s" % m["target_offset"], "linear=%s" % lin])
    subprocess.run(["ffmpeg", "-y", "-v", "error", "-i", raw_path, "-af",
                    f"loudnorm=I={target_i}:TP={target_tp}:LRA=11:" + finals,
                    "-c:a", "pcm_s16le", "-ar", "48000", out_path], check=True)
    return m


def loudnorm_measure(path):
    r = subprocess.run(["ffmpeg", "-v", "info", "-i", path, "-af",
                        "loudnorm=I=-14:TP=-2.0:LRA=11:print_format=json", "-f", "null", "-"],
                       capture_output=True, text=True, encoding="utf-8", errors="replace")
    tail = r.stderr[r.stderr.rfind("[Parsed_loudnorm"):]
    return json.loads(tail[tail.find("{"):tail.rfind("}") + 1])


def main():
    bed_full = decode(BED_SRC, atempo=80.0 / BED_BPM_MEAS)
    t0 = int(TRIM_S * SR)
    assert len(bed_full) >= t0 + N, len(bed_full)
    bed = bed_full[t0:t0 + N].copy()
    bed *= 0.85
    # Expansive ride: source range is only ~7.6 dB and loudnorm dynamics compress
    # it (first mix measured ~3 dB median range 0-70 s), so widen pre-master:
    # tender start -3.5 dB shelf -> +2.5 dB climax shelf at 63 s.
    OPEN_DB = float(os.environ.get("VM2_OPEN_DB", "-3.5"))
    ride = db_env([(0, OPEN_DB), (13, OPEN_DB), (20, OPEN_DB * 0.55), (35, -0.5), (49, 1.0), (55, 1.0),
                   (58, 2.0), (63, 2.5), (68, 2.0), (75, 0.0), (79.3, -0.5), (79.5, -60), (90, -60)])
    bed *= ride[:, None]
    bed = mix_v8.apply_dip(bed, DIP_S, DIP_E, -24.0, 0.12)  # silence breath before 63.0 hit
    bed[int(CUT_S * SR):int(RETURN_S * SR)] = 0.0           # eye cut: SFX-only gap
    bed = bed * mix_v8.fade_env(N, 0.3, 0.0)[:, None]
    # B-theme reprise 83-90: opening 7 s phrase of the same conformed track
    reprise = bed_full[t0:t0 + int(7.0 * SR)].copy() * 0.85 * float(os.environ.get("VM2_REPRISE", "0.635"))  # window opening phrase, gain matches opening shelf x 0.95 warm
    reprise *= mix_v8.fade_env(len(reprise), 0.4, 1.0)[:, None]
    bed[int(RETURN_S * SR):int(RETURN_S * SR) + len(reprise)] = reprise

    # ---------- SFX stem (separate; music-90.wav stays clean) ----------
    pack = {name: decode(os.path.join(SFX_DIR, f"{name}.wav")) for name in
            ["hit", "boom", "thunder", "suckback", "riser", "whoosh", "horn",
             "stomp", "gong", "chain", "coins", "plate", "drone"]}
    sfx = np.zeros((N, 2))
    tiles = int(np.ceil(N / len(pack["drone"])))
    drone_layer = np.tile(pack["drone"], (tiles, 1))[:N]
    drone_g = env_from_points([(0, 0.08), (79, 0.08), (79.5, 0.12), (82.9, 0.12),
                               (83.4, 0.05), (90, 0.05)])[:, None]
    sfx += drone_layer * drone_g
    # (t_s, file, peak, dur_s, fade_out_s, note)
    LAYOUT = [
        (8.25, "plate", 0.25, 1.2, 0.3, "b02 bowl/ceramic (beats boom cue at same t)"),
        (16.0, "horn", 0.30, 3.0, 0.8, "b03 shell handover"),
        (20.0, "whoosh", 0.30, 2.2, 0.3, "b04 paper-money fall"),
        (20.3, "coins", 0.18, 2.4, 0.5, "b04 coin stream"),
        (22.25, "hit", 0.45, 1.6, 0.3, "b04 hit"),
        (24.0, "stomp", 0.30, 0.6, 0.15, "b05 ambush stomps"),
        (26.25, "hit", 0.45, 1.6, 0.3, "b05 shell swing"),
        (26.8, "chain", 0.30, 1.5, 0.3, "b05 chain whip"),
        (27.0, "boom", 0.42, 1.6, 0.3, "b05 cart blast"),
        (31.25, "riser", 0.20, 3.5, 0.6, "b06 lantern flare into b07"),
        (37.25, "horn", 0.30, 3.0, 0.8, "b07 axe strike horn"),
        (37.25, "hit", 0.45, 1.6, 0.3, "b07 axe strike"),
        (45.25, "boom", 0.42, 1.6, 0.3, "b08 monster/cave collapse"),
        (47.5, "whoosh", 0.30, 2.2, 0.3, "b08 run-out whoosh"),
        (49.0, "riser", 0.20, 6.3, 0.6, "b09 riser starts"),
        (50.5, "thunder", 0.42, 3.5, 1.2, "b09 thunder"),
        (52.75, "thunder", 0.42, 3.5, 1.2, "b09 thunder"),
        (55.0, "riser", 0.20, 6.3, 0.6, "b10 riser continues"),
        (57.25, "thunder", 0.42, 3.5, 1.2, "b10 thunder"),
        (58.0, "hit", 0.45, 1.6, 0.3, "b10 wave crash"),
        (60.85, "suckback", 0.34, 2.15, 0.05, "brief: swell into the 63.0 hit (ends 63.0)"),
        (63.0, "hit", 0.62, 1.6, 0.3, "BIGGEST HIT b11 clash (brief timing)"),
        (63.0, "thunder", 0.55, 3.5, 1.2, "BIGGEST HIT stack"),
        (63.0, "boom", 0.50, 1.6, 0.3, "BIGGEST HIT stack"),
        (71.0, "hit", 0.45, 1.6, 0.3, "b11r insert hit"),
        (76.5, "riser", 0.20, 3.0, 0.6, "b12 seal burn riser"),
        (78.0, "hit", 0.45, 1.6, 0.3, "b12 seal burst"),
        (79.5, "suckback", 0.34, 2.15, 0.4, "b12 eye-open cut (beats t=4.5)"),
        (80.25, "boom", 0.42, 1.6, 0.3, "b12 eye shockwave"),
    ]
    placements = []
    for t_s, name, peak, dur_s, fo, note in LAYOUT:
        info = add_hit(sfx, pack[name], t_s, peak, dur_s, fo)
        placements.append({"t_s": t_s, "type": name, "file": f"sfx/{name}.wav", "note": note, **info})

    # ---------- master (music bed only) ----------
    raw_peak = float(np.abs(bed).max())
    print("raw bed peak", round(raw_peak, 3), flush=True)
    if raw_peak > 0.95:
        bed = bed * (0.95 / raw_peak)
    mix_v8.write_wav(bed, RAW_MIX)
    suffix = f"-{TAG}" if TAG else ""
    mix_v8.write_wav(bed, os.path.join(HERE, f"stem-bed{suffix}-90.wav"))
    mix_v8.write_wav(sfx, os.path.join(HERE, f"stem-sfx{suffix}-90.wav"))

    target_i = -14.0
    meas = None
    for attempt in range(4):
        loudnorm_two_pass_tp(RAW_MIX, OUT_WAV, target_i, target_tp=-2.8)
        meas = loudnorm_measure(OUT_WAV)
        print(f"attempt {attempt} target_i {target_i} -> measured I {meas['input_i']} TP {meas['input_tp']}", flush=True)
        delta = float(meas["input_i"]) - (-14.0)
        if abs(delta) <= 0.05 and float(meas["input_tp"]) <= -2.5:
            break
        target_i = round(target_i - delta, 2)

    grid = {
        "bpm": 80.0,
        "beats_per_bar": 4,
        "beat_s": 0.75,
        "bar_s": 3.0,
        "offset_s": 0.0,
        "duration_s": DUR,
        "downbeats_s": [round(3.0 * i, 3) for i in range(30)],
        "beats_s": [round(0.75 * i, 3) for i in range(120)],
        "act_turns_s": {"b03_B_rising": 13.0, "b07_C_enters": 35.0,
                        "b09_C_full": 49.0, "b11_silence_dip": DIP_S,
                        "b11_biggest_hit": BIGGEST_HIT_S, "b12_eye_cut": CUT_S,
                        "b13_B_return": RETURN_S},
        "hit_times_s": sorted({p["t_s"] for p in placements}),
        "measured_bed_bpm_raw": BED_BPM_MEAS,
        "bed_tempo_conform": round(80.0 / BED_BPM_MEAS, 5),
        "key_intent": "none specified (v8bcb prompt wording reused; no key field used)",
        "snap_tolerance_s": 0.375,
        "note": "Grid at exactly 80.0 BPM after tempo-conforming the chosen bed (cand4b, raw autocorr median 80.4) by x0.99502; beat starts in beats-v11.json snap to this grid within +-0.375 s. Music file is clean instrumental bed only; hits live in stem-sfx-90.wav (hit_times_s).",
    }
    json.dump(grid, open(os.path.join(HERE, f"grid{suffix}.json"), "w", encoding="utf-8"), indent=2)
    results = {"bed": f"{os.environ.get('VM2_BED', 'raw/cand4b.wav')} @{TRIM_S}s",
               "raw_peak_pre_guard": raw_peak, "target_i_final": target_i,
               "final_loudnorm_measure": meas, "sfx_placements": placements,
               "n_sfx_placements": len(placements)}
    json.dump(results, open(os.path.join(HERE, f"mix-results{suffix}.json"), "w", encoding="utf-8"), indent=2)
    print("done", json.dumps({k: results[k] for k in ("raw_peak_pre_guard", "target_i_final", "final_loudnorm_measure", "n_sfx_placements")}), flush=True)


if __name__ == "__main__":
    main()
