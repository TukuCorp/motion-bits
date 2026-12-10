"""v8bcb: NEW single Flow Music track (B->C->B arc in the composition itself) -> 60.000s master.

Bed: cand2 f3bf1688-09f0-4702-bdeb-6feb5f9f7b6f (final/music-new/raw/cand2-f3bf1688.wav),
ONE continuous trim 65.000-125.000s (chosen by ebur128 short-term + RMS arc scoring,
see analyze_candidates.py / refine_windows.py), 0.3s fade-in / 1.0s fade-out.
Bed-only dips (same as v8audio): -18dB 49.55-50.00 (pre-tear), -24dB 52.50-53.00 (pre-poster).
Licensed VN hits (mix_v8 helpers: pitch -0.5st, HP, room echo), intensity-adaptive scale
as in the proven fused build: whoosh+coins @20.0/20.3 (0.85), trong-cai+chain @35.0/36.5 (1.0),
boom+gong @45.0/45.4 (0.42/0.60), trong-dong+boom @53.4 (0.80).
Master: two-pass loudnorm TP=-2.8 dBTP ceiling (first pass at -2.5 re-measured -2.42, fails
the TP<=-2.5 gate; -2.8 leaves margin), target I auto-iterated to land measured -14 LUFS.
Out: prod/final/music-new/music-BCB.wav (48kHz stereo PCM16, exactly 60.000s).
Re-run: python -X utf8 mix_bcb.py
"""
import json, os, subprocess, sys
import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import mix_v8  # local copy (helpers + SB/PROD paths)

SR = 48000
DUR = 60.0
N = int(DUR * SR)
ROOT = "C:/Users/tukum/Downloads/motion-bits"
OUT_DIR = os.path.join(ROOT, "productions/tuong-gioi-storyboard/v8/prod/final/music-new")
OUT_WAV = os.path.join(OUT_DIR, "music-BCB.wav")
RAW_MIX = os.path.join(HERE, "raw-mix-BCB.wav")
BED = os.path.join(OUT_DIR, "raw/cand2-f3bf1688.wav")
TRIM_START_S = 65.0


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
    os.makedirs(OUT_DIR, exist_ok=True)
    bed_full = mix_v8.decode(BED)
    s0 = int(TRIM_START_S * SR)
    bed = bed_full[s0:s0 + N].astype(np.float64) * 0.9
    assert len(bed) == N, len(bed)
    bed = bed * mix_v8.fade_env(N, 0.3, 1.0)[:, None]
    bed = mix_v8.apply_dip(bed, 49.55, 50.0, -18.0, 0.12)   # pre-tear breath
    bed = mix_v8.apply_dip(bed, 52.50, 53.0, -24.0, 0.15)   # pre-poster primary dip
    mix = bed.copy()
    SB = mix_v8.SB
    gong = mix_v8.decode(os.path.join(SB, "inst/cong-chieng_gong-pagoda_kevp888-578506.mp3"))
    trongdong = mix_v8.decode(os.path.join(SB, "inst/substitute-trong-dong_drum-hit_robertmcdonald-139507.mp3"))
    trongcai = mix_v8.decode(os.path.join(SB, "inst/trong-cai_asian-drums_kevp888-578508.mp3"))
    chain = mix_v8.decode(os.path.join(SB, "voice/chain_whip-crack_mycompasstv_freesound-456897.mp3"))
    boom = mix_v8.decode(os.path.join(SB, "voice/boom_cinematic_qvantor_freesound-879258.mp3"))
    whoosh = mix_v8.decode(os.path.join(SB, "voice/whoosh_reverse-swell_qvantor_freesound-877966.mp3"))
    coins = mix_v8.decode(os.path.join(SB, "voice/coins_pouring_thewoodlandnomad_freesound-363089.mp3"))
    gong_seg = gong[mix_v8.find_onset(gong, 6.0):]
    dong_seg = trongdong[mix_v8.find_onset(trongdong, 0.05):]
    cai_seg = trongcai[int(12 * SR):]
    chain_seg = chain[mix_v8.find_onset(chain, 0.5, 1.5):]
    boom_seg = boom[mix_v8.find_onset(boom, 0.0):]
    whoosh_seg = whoosh[mix_v8.find_onset(whoosh, 0.0):]
    coins_seg = coins[mix_v8.find_onset(coins, 0.0):]

    hits = [
        {"name": "whoosh (b04)", **mix_v8.add_hit(mix, whoosh_seg, 20.0, 0.42 * 0.85, 2.2, 0.4)},
        {"name": "coins (b04)", **mix_v8.add_hit(mix, coins_seg, 20.3, 0.26 * 0.85, 2.4, 0.5)},
        {"name": "trong-cai (b07)", **mix_v8.add_hit(mix, cai_seg, 35.0, 0.58 * 1.0, 2.6, 0.3)},
        {"name": "chain (b07)", **mix_v8.add_hit(mix, chain_seg, 36.5, 0.42 * 1.0, 1.2, 0.15)},
        {"name": "boom (b09a)", **mix_v8.add_hit(mix, boom_seg, 45.0, 0.42, 1.2, 0.3)},
        {"name": "gong (b09a)", **mix_v8.add_hit(mix, gong_seg, 45.4, 0.60, 3.2, 1.2)},
        {"name": "trong-dong (b10)", **mix_v8.add_hit(mix, dong_seg, 53.4, 0.55 * 0.80, 1.6, 0.5)},
        {"name": "boom (b10)", **mix_v8.add_hit(mix, boom_seg, 53.4, 0.50 * 0.80, 1.4, 0.5)},
    ]
    raw_peak = float(np.abs(mix).max())
    print("raw peak", round(raw_peak, 3), flush=True)
    if raw_peak > 0.95:
        mix = mix * (0.95 / raw_peak)
    mix_v8.write_wav(mix, RAW_MIX)

    target_i = -14.0
    meas = None
    for attempt in range(3):
        m1 = loudnorm_two_pass_tp(RAW_MIX, OUT_WAV, target_i, target_tp=-2.8)
        meas = loudnorm_measure(OUT_WAV)
        print(f"attempt {attempt} target_i {target_i} pass1 {m1} -> measured I {meas['input_i']} TP {meas['input_tp']}", flush=True)
        delta = float(meas["input_i"]) - (-14.0)
        if abs(delta) <= 0.05 and float(meas["input_tp"]) <= -2.5:
            break
        target_i = round(target_i - delta, 2)
    results = {"bed": "raw/cand2-f3bf1688.wav", "trim_start_s": TRIM_START_S, "target_i_final": target_i,
               "raw_peak": raw_peak, "hits": hits, "final_loudnorm_measure": meas}
    with open(os.path.join(HERE, "mix-results.json"), "w", encoding="utf-8") as f:
        json.dump(results, f, indent=2)
    print("done", json.dumps(results)[:500], flush=True)


if __name__ == "__main__":
    main()
