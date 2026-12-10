"""v8audio: 3x 60.000s music options (A Ru / B Hanh trinh / C Su thi) over the v8 silent cut.

Beds: Flow Music generations downloaded as WAV into raw/ (see NOTES.md for ids/prompts).
Each bed: ONE continuous 60s trim (A 108-168, B 0-60, C 15-75, chosen by 1s RMS arc),
0.3s fade-in / 1.0s fade-out, dips on the bed only:
  primary -24dB dip 52.50-53.00s (right before s10 poster at 53.0, after s09b tear),
  secondary -18dB dip 49.55-50.00s (right before s09b tear at 50.0).
Licensed VN hits from _mb/sb-audio (pitch -0.5st, HP, room echo; v7audio proven onsets)
at key cuts, scaled per intensity: b04 fall 20.0, b07 fight 35.0 (+chain 36.5),
b09 seal gong 45.4, b10 title 53.4. Master: two-pass loudnorm I=-14 TP=-2.0 LRA=11
(ceiling stricter than the brief's TP<=-1.5, leaves AAC headroom on mux).
Re-run: python -X utf8 mix_v8.py   (writes only prod/audio/ + this lane)
"""
import json, os, subprocess
import numpy as np

SR = 48000
DUR = 60.0
HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = "C:/Users/tukum/Downloads/motion-bits"
SB = os.path.join(ROOT, "_mb/sb-audio")
PROD = os.path.join(ROOT, "productions/tuong-gioi-storyboard/v8/prod")
AUDIO_OUT = os.path.join(PROD, "audio")
SILENT = os.path.join(PROD, "tuong-gioi-v8-silent.mp4")

OPTIONS = [
    # key, bed file, trim start s, hit scale, loudnorm target I (iterated: pass1 landed
    # A -14.17 / B -13.63 / C -14.01 at TP=-2.0; TP ceiling now -2.5 so the AAC mux
    # true-peak rise (~+0.5 dB seen: C mp4 TP -1.48) stays <= -1.5)
    ("A-ru", "raw/A-ru-flow.wav", 108.0, 0.45, -13.9),
    ("B-hanh-trinh", "raw/B-hanh-trinh-flow.wav", 0.0, 0.75, -14.4),
    ("C-su-thi", "raw/C-su-thi-flow.wav", 15.0, 1.0, -14.0),
]


def decode(path):
    cmd = ["ffmpeg", "-v", "error", "-i", path, "-map", "0:a:0", "-f", "f32le",
           "-ac", "2", "-ar", str(SR), "-"]
    raw = subprocess.run(cmd, capture_output=True, check=True).stdout
    return np.frombuffer(raw, dtype=np.float32).reshape(-1, 2).copy()


def write_wav(audio, path):
    pcm = (np.clip(audio, -1, 1) * 32767).astype(np.int16)
    subprocess.run(["ffmpeg", "-y", "-v", "error", "-f", "s16le", "-ac", "2",
                    "-ar", str(SR), "-i", "-", path], input=pcm.tobytes(), check=True)


def fade_env(n, fade_in_s, fade_out_s):
    env = np.ones(n, dtype=np.float64)
    fi = min(n, int(fade_in_s * SR)); fo = min(n, int(fade_out_s * SR))
    if fi > 0:
        env[:fi] *= 0.5 - 0.5 * np.cos(np.linspace(0, np.pi, fi))
    if fo > 0:
        env[-fo:] *= 0.5 - 0.5 * np.cos(np.linspace(np.pi, 0, fo))
    return env


def apply_dip(bed, start_s, end_s, depth_db, ramp_s):
    n = len(bed); dip = np.ones(n); rel = 10 ** (depth_db / 20.0)
    a, b = int(start_s * SR), int(end_s * SR); ramp = int(ramp_s * SR)
    dip[a:b] = rel
    dip[max(0, a - ramp):a] = np.linspace(1.0, rel, a - max(0, a - ramp))
    dip[b:b + ramp] = np.linspace(rel, 1.0, ramp)
    return bed * dip[:, None]


def find_onset(audio, search_start_s, max_wait_s=3.0):
    a = int(search_start_s * SR)
    seg = audio[a:a + int(max_wait_s * SR)]
    mono = np.abs(seg).max(axis=1); win = int(0.005 * SR)
    k = len(mono) // win
    energies = mono[:k * win].reshape(k, win).max(axis=1)
    idx = int(np.argmax(energies > 0.08 * energies.max()))
    return a + idx * win


def pitch_down(seg, semitones=0.5):
    factor = 2 ** (semitones / 12.0)
    n = int(len(seg) * factor)
    x = np.linspace(0, len(seg) - 1, n); idx = np.arange(len(seg))
    return np.stack([np.interp(x, idx, seg[:, c]) for c in range(2)], axis=1)


def highpass(seg, fc=80.0):
    spec = np.fft.rfft(seg, axis=0)
    freqs = np.fft.rfftfreq(len(seg), 1.0 / SR)
    gain = np.clip((freqs - fc / 2) / fc, 0.0, 1.0)
    return np.fft.irfft(spec * gain[:, None], n=len(seg), axis=0)


def room_echo(seg):
    out = seg.astype(np.float64).copy()
    for delay_ms, g in ((90, 0.10), (190, 0.05)):
        d = int(delay_ms * SR / 1000); out[d:] += seg[:-d] * g
    return out


def process_hit(seg):
    return room_echo(highpass(pitch_down(seg.astype(np.float64))))


def add_hit(mix, seg, at_s, target_peak, dur_s, fade_out_s=0.15):
    seg = process_hit(seg)[:int(dur_s * SR)]
    peak = float(np.abs(seg).max())
    if peak > 1e-6:
        seg = seg * (target_peak / peak)
    seg = seg * fade_env(len(seg), 0.005, fade_out_s)[:, None]
    start = int(round(at_s * SR)); n = min(len(seg), len(mix) - start)
    if n > 0:
        mix[start:start + n] += seg[:n]
    return {"at_s": at_s, "target_peak": target_peak, "dur_s": dur_s}


def loudnorm_two_pass(raw_path, out_path, target_i=-14.0):
    meas = ["ffmpeg", "-v", "info", "-i", raw_path, "-af",
            f"loudnorm=I={target_i}:TP=-2.5:LRA=11:print_format=json", "-f", "null", "-"]
    r = subprocess.run(meas, capture_output=True, text=True)
    tail = r.stderr[r.stderr.rfind("[Parsed_loudnorm"):]
    m = json.loads(tail[tail.find("{"):tail.rfind("}") + 1])
    lin = "true" if float(m["input_tp"]) <= -2.5 else "false"
    finals = ":".join(["measured_I=%s" % m["input_i"], "measured_TP=%s" % m["input_tp"],
                       "measured_LRA=%s" % m["input_lra"], "measured_thresh=%s" % m["input_thresh"],
                       "offset=%s" % m["target_offset"], "linear=%s" % lin])
    subprocess.run(["ffmpeg", "-y", "-v", "error", "-i", raw_path, "-af",
                    f"loudnorm=I={target_i}:TP=-2.5:LRA=11:" + finals,
                    "-c:a", "pcm_s16le", "-ar", "48000", out_path], check=True)
    return m


def main():
    os.makedirs(AUDIO_OUT, exist_ok=True)
    n_total = int(DUR * SR)
    print("decoding hits ...", flush=True)
    gong = decode(os.path.join(SB, "inst/cong-chieng_gong-pagoda_kevp888-578506.mp3"))
    trongdong = decode(os.path.join(SB, "inst/substitute-trong-dong_drum-hit_robertmcdonald-139507.mp3"))
    trongcai = decode(os.path.join(SB, "inst/trong-cai_asian-drums_kevp888-578508.mp3"))
    chain = decode(os.path.join(SB, "voice/chain_whip-crack_mycompasstv_freesound-456897.mp3"))
    boom = decode(os.path.join(SB, "voice/boom_cinematic_qvantor_freesound-879258.mp3"))
    whoosh = decode(os.path.join(SB, "voice/whoosh_reverse-swell_qvantor_freesound-877966.mp3"))
    coins = decode(os.path.join(SB, "voice/coins_pouring_thewoodlandnomad_freesound-363089.mp3"))
    gong_seg = gong[find_onset(gong, 6.0):]
    dong_seg = trongdong[find_onset(trongdong, 0.05):]
    cai_seg = trongcai[int(12 * SR):]
    chain_seg = chain[find_onset(chain, 0.5, 1.5):]
    boom_seg = boom[find_onset(boom, 0.0):]
    whoosh_seg = whoosh[find_onset(whoosh, 0.0):]
    coins_seg = coins[find_onset(coins, 0.0):]

    results = {}
    for slug, bed_rel, start_s, scale, target_i in OPTIONS:
        print(f"== {slug} bed {bed_rel} start {start_s} scale {scale} targetI {target_i}", flush=True)
        bed_full = decode(os.path.join(HERE, bed_rel))
        s0 = int(start_s * SR)
        bed = bed_full[s0:s0 + n_total].astype(np.float64) * 0.9
        assert len(bed) == n_total, (slug, len(bed))
        bed = bed * fade_env(n_total, 0.3, 1.0)[:, None]
        bed = apply_dip(bed, 49.55, 50.0, -18.0, 0.12)   # before s09b tear
        bed = apply_dip(bed, 52.50, 53.0, -24.0, 0.15)   # before s10 poster (primary)
        mix = bed.copy()
        hits = []
        # b04 fall (20.0): reverse whoosh + coin cascade, intensity-scaled
        hits.append(add_hit(mix, whoosh_seg, 20.0, 0.42 * scale, 2.2, 0.4))
        hits.append(add_hit(mix, coins_seg, 20.3, 0.26 * scale, 2.4, 0.5))
        # b07 fight (35.0): war drums + chain whip at 36.5
        hits.append(add_hit(mix, cai_seg, 35.0, 0.58 * scale, 2.6, 0.3))
        hits.append(add_hit(mix, chain_seg, 36.5, 0.42 * scale, 1.2, 0.15))
        # b09 seal (45.0 shot, gong strike +0.4 per audio cue)
        hits.append(add_hit(mix, gong_seg, 45.4, 0.62 * scale, 3.2, 1.2))
        if scale >= 1.0:
            hits.append(add_hit(mix, boom_seg, 45.0, 0.45, 1.2, 0.3))
        # b10 poster title write-on (53.0 shot, 53.4 write-on)
        hits.append(add_hit(mix, dong_seg, 53.4, 0.55 * scale, 1.6, 0.5))
        hits.append(add_hit(mix, boom_seg, 53.4, 0.50 * scale, 1.4, 0.5))
        if scale <= 0.5:
            hits.append(add_hit(mix, gong_seg, 54.2, 0.30 * scale, 3.0, 1.5))
        peak = float(np.abs(mix).max())
        print(" raw peak", round(peak, 3), flush=True)
        if peak > 0.95:
            mix = mix * (0.95 / peak)
        raw_path = os.path.join(HERE, f"raw-mix-{slug}.wav")
        write_wav(mix, raw_path)
        wav_out = os.path.join(AUDIO_OUT, f"tuong-gioi-v8-{slug}.wav")
        m = loudnorm_two_pass(raw_path, wav_out, target_i)
        print(" loudnorm pass1", json.dumps(m), flush=True)
        mp4_out = os.path.join(AUDIO_OUT, f"tuong-gioi-v8-{slug}.mp4")
        subprocess.run(["ffmpeg", "-y", "-v", "error", "-i", SILENT, "-i", wav_out,
                        "-map", "0:v", "-map", "1:a", "-c:v", "copy",
                        "-c:a", "aac", "-b:a", "192k", "-ar", "48000",
                        "-movflags", "+faststart", "-shortest", mp4_out], check=True)
        results[slug] = {"bed": bed_rel, "trim_start_s": start_s, "scale": scale,
                         "loudnorm_pass1": m, "hits": hits, "raw_peak": peak}
    with open(os.path.join(HERE, "mix-results.json"), "w", encoding="utf-8") as f:
        json.dump(results, f, indent=2)
    print("done", flush=True)


if __name__ == "__main__":
    main()
