"""v7audio S5: 22.000 s pilot soundtrack + blind A/B kit (fallback bed route).

Flow Music route failed on this machine 2026-12-10: flowmusic.app opened in an
own Helium tab, terms/pricing were screenshotted, but sending the brief prompt
raised the login gate ("Get free studio access / Continue with Google").
Signing in is forbidden by the brief, so per brief fallback the continuous bed
is one excerpt from _mb/v6audio/Yearning - Nat Keefe.mp3 (chosen 142.0-164.0 s
by 1 s RMS arc analysis; Samurai Showdown rejected because score-v6.wav already
derives from it). Licensed VN hits from _mb/sb-audio are pitch (-0.5 st),
high-passed and given a short room echo, then laid at the brief cue times over
the bed's -24 dB dip at 7.55-8.05 s. Two-pass loudnorm I=-14 TP=-2.0 LRA=11.

Re-run:  python -X utf8 mix_pilot.py
Outputs (all in this folder): score-v7-pilot.wav, score-v6-22s.wav,
ab-1.wav, ab-2.wav, ab_key.json, measurements.json (+ silent-picture mp4s).
"""
import json
import os
import random
import shutil
import subprocess

import numpy as np

SR = 48000
DUR = 22.0          # pilot total (v7_03 0-8, v7_05 8-16, v7_06 16-22)
SEED = 20261210     # logged shuffle seed for the blind A/B assignment
HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = "C:/Users/tukum/Downloads/motion-bits"
SB = os.path.join(ROOT, "_mb/sb-audio")
BED_PATH = os.path.join(ROOT, "_mb/v6audio/Yearning - Nat Keefe.mp3")
BED_START = 142.0   # quiet -20.0 / swell -17.9 / drive -13.6 dBFS (1 s RMS means)
V6_PATH = os.path.join(ROOT, "productions/tuong-gioi-storyboard/runs/score/score-v6.wav")
V6_START = 32.0     # 32.0-54.0 s continuous excerpt per brief


def decode(path):
    cmd = ["ffmpeg", "-v", "error", "-i", path, "-f", "f32le", "-ac", "2",
           "-ar", str(SR), "-"]
    raw = subprocess.run(cmd, capture_output=True, check=True).stdout
    return np.frombuffer(raw, dtype=np.float32).reshape(-1, 2).copy()


def write_wav(audio, path):
    pcm = (np.clip(audio, -1, 1) * 32767).astype(np.int16)
    subprocess.run(["ffmpeg", "-y", "-v", "error", "-f", "s16le", "-ac", "2",
                    "-ar", str(SR), "-i", "-", path],
                   input=pcm.tobytes(), check=True)


def fade_env(n, fade_in_s, fade_out_s):
    env = np.ones(n, dtype=np.float64)
    fi = min(n, int(fade_in_s * SR))
    fo = min(n, int(fade_out_s * SR))
    if fi > 0:  # raised-cosine (qsin-equivalent) fades, as in build_score.py
        env[:fi] *= 0.5 - 0.5 * np.cos(np.linspace(0, np.pi, fi))
    if fo > 0:
        env[-fo:] *= 0.5 - 0.5 * np.cos(np.linspace(np.pi, 0, fo))
    return env


def find_onset(audio, search_start_s, max_wait_s=3.0):
    a = int(search_start_s * SR)
    seg = audio[a:a + int(max_wait_s * SR)]
    mono = np.abs(seg).max(axis=1)
    win = int(0.005 * SR)
    n = len(mono) // win
    energies = mono[:n * win].reshape(n, win).max(axis=1)
    idx = int(np.argmax(energies > 0.08 * energies.max()))
    return a + idx * win


# ---- light hit processing: pitch -0.5 st, FFT high-pass, short room echo ----
def pitch_down(seg, semitones=0.5):
    factor = 2 ** (semitones / 12.0)  # slower playback = lower pitch
    n = int(len(seg) * factor)
    x = np.linspace(0, len(seg) - 1, n)
    idx = np.arange(len(seg))
    return np.stack([np.interp(x, idx, seg[:, c]) for c in range(2)], axis=1)


def highpass(seg, fc=80.0):
    spec = np.fft.rfft(seg, axis=0)
    freqs = np.fft.rfftfreq(len(seg), 1.0 / SR)
    gain = np.clip((freqs - fc / 2) / fc, 0.0, 1.0)  # 0 below fc/2, 1 above 1.5*fc
    return np.fft.irfft(spec * gain[:, None], n=len(seg), axis=0)


def room_echo(seg):
    out = seg.astype(np.float64).copy()
    for delay_ms, g in ((90, 0.10), (190, 0.05)):
        d = int(delay_ms * SR / 1000)
        out[d:] += seg[:-d] * g
    return out


def process_hit(seg):
    return room_echo(highpass(pitch_down(seg.astype(np.float64))))


def loudnorm_two_pass(raw_path, out_path):
    """ffmpeg loudnorm I=-14:TP=-2.0:LRA=11, two-pass (brief settings)."""
    meas = ["ffmpeg", "-v", "info", "-i", raw_path, "-af",
            "loudnorm=I=-14:TP=-2.0:LRA=11:print_format=json", "-f", "null", "-"]
    r = subprocess.run(meas, capture_output=True, text=True)
    tail = r.stderr[r.stderr.rfind("[Parsed_loudnorm"):]
    m = json.loads(tail[tail.find("{"):tail.rfind("}") + 1])
    lin = "true" if float(m["input_tp"]) <= -2.0 else "false"
    finals = ":".join([
        "measured_I=%s" % m["input_i"], "measured_TP=%s" % m["input_tp"],
        "measured_LRA=%s" % m["input_lra"], "measured_thresh=%s" % m["input_thresh"],
        "offset=%s" % m["target_offset"], "linear=%s" % lin])
    subprocess.run(["ffmpeg", "-y", "-v", "error", "-i", raw_path, "-af",
                    "loudnorm=I=-14:TP=-2.0:LRA=11:" + finals,
                    "-c:a", "pcm_s16le", "-ar", "48000", out_path], check=True)
    return m


def measure(path):
    r = subprocess.run(["ffmpeg", "-v", "info", "-i", path, "-af",
                        "loudnorm=I=-14:TP=-2.0:LRA=11:print_format=json",
                        "-f", "null", "-"], capture_output=True, text=True)
    tail = r.stderr[r.stderr.rfind("[Parsed_loudnorm"):]
    m = json.loads(tail[tail.find("{"):tail.rfind("}") + 1])
    p = subprocess.run(["ffprobe", "-v", "error", "-show_entries",
                        "format=duration:stream=codec_name,sample_rate,channels",
                        "-of", "json", path], capture_output=True, text=True)
    probe = json.loads(p.stdout)
    return {"duration_s": float(probe["format"]["duration"]),
            "stream": probe["streams"][0],
            "input_i": float(m["input_i"]), "input_tp": float(m["input_tp"]),
            "input_lra": float(m["input_lra"])}


def add_hit(mix, seg, at_s, target_peak, dur_s, fade_out_s=0.15):
    seg = process_hit(seg)[:int(dur_s * SR)]
    peak = float(np.abs(seg).max())
    if peak > 1e-6:
        seg = seg * (target_peak / peak)
    seg = seg * fade_env(len(seg), 0.005, fade_out_s)[:, None]
    start = int(round(at_s * SR))
    n = min(len(seg), len(mix) - start)
    if n > 0:
        mix[start:start + n] += seg[:n]


def main():
    n_total = int(DUR * SR)
    print("decoding bed + hits ...", flush=True)
    bed_full = decode(BED_PATH)
    s0 = int(BED_START * SR)
    bed = bed_full[s0:s0 + n_total].astype(np.float64) * 0.9
    assert len(bed) == n_total, len(bed)
    write_wav(bed, os.path.join(HERE, "bed-excerpt.wav"))  # audit copy, pre-dip/fades

    # bed fades 0.3 s in / 0.8 s out (applied to bed layer below, after dip)
    bed = bed * fade_env(n_total, 0.3, 0.8)[:, None]

    # -24 dB smooth dip on the bed across 7.55-8.05 s (act-break breath)
    dip = np.ones(n_total)
    rel = 10 ** (-24 / 20.0)
    a, b = int(7.55 * SR), int(8.05 * SR)
    ramp = int(0.15 * SR)
    dip[a:b] = rel
    dip[a - ramp:a] = np.linspace(1.0, rel, ramp)
    dip[b:b + ramp] = np.linspace(rel, 1.0, ramp)
    bed = bed * dip[:, None]

    mix = bed.copy()
    bell = decode(os.path.join(SB, "inst/chuong-chua_bell_trp-574663.mp3"))
    danbau = decode(os.path.join(SB, "inst/dan-bau_phrase_molinsky-497060.mp3"))
    plate = decode(os.path.join(SB, "voice/plate_shatter_jcsg_freesound-565642.mp3"))
    trongdong = decode(os.path.join(SB, "inst/substitute-trong-dong_drum-hit_robertmcdonald-139507.mp3"))
    sao = decode(os.path.join(SB, "inst/sao-truc_flute-night_kevp888-578505.mp3"))
    gong = decode(os.path.join(SB, "inst/cong-chieng_gong-pagoda_kevp888-578506.mp3"))
    trongcai = decode(os.path.join(SB, "inst/trong-cai_asian-drums_kevp888-578508.mp3"))
    chain = decode(os.path.join(SB, "voice/chain_whip-crack_mycompasstv_freesound-456897.mp3"))
    boom = decode(os.path.join(SB, "voice/boom_cinematic_qvantor_freesound-879258.mp3"))

    print("layering hits ...", flush=True)
    # excerpt origins follow build_score.py's proven choices where one exists
    add_hit(mix, bell[find_onset(bell, 15.0):], 0.4, 0.35, 4.0)                  # temple bell
    add_hit(mix, danbau[int(4 * SR):], 1.2, 0.28, 3.6)                            # dan bau phrase, low
    add_hit(mix, plate[find_onset(plate, 0.0):], 2.2, 0.30, 1.0)                  # ceramic accent
    add_hit(mix, trongdong[find_onset(trongdong, 0.05):], 8.3, 0.55, 1.2)         # trong dong reveal
    add_hit(mix, sao[int(16 * SR):], 8.3, 0.30, 3.4)                              # sao truc reveal
    add_hit(mix, gong[find_onset(gong, 6.0):], 13.2, 0.50, 2.8)                   # gong swell
    add_hit(mix, trongcai[int(12 * SR):], 16.0, 0.55, 3.2)                        # ambush drums
    add_hit(mix, chain[find_onset(chain, 0.5, 1.5):], 18.2, 0.45, 1.4)            # chain whip
    add_hit(mix, boom[find_onset(boom, 0.0):], 21.0, 0.60, 1.0)                   # final sting

    peak = float(np.abs(mix).max())
    print("raw mix peak", peak, flush=True)
    if peak > 0.95:
        mix = mix * (0.95 / peak)
    raw_pilot = os.path.join(HERE, "score-v7-raw.wav")
    write_wav(mix, raw_pilot)
    pilot = os.path.join(HERE, "score-v7-pilot.wav")
    m1 = loudnorm_two_pass(raw_pilot, pilot)
    print("pilot pass1:", json.dumps(m1), flush=True)

    # ---- v6 comparator excerpt (32.0-54.0 s, same fades + loudnorm) ----
    v6_full = decode(V6_PATH)
    v0 = int(V6_START * SR)
    v6 = v6_full[v0:v0 + n_total].astype(np.float64)
    assert len(v6) == n_total, len(v6)
    v6 = v6 * fade_env(n_total, 0.3, 0.8)[:, None]
    raw_v6 = os.path.join(HERE, "score-v6-raw.wav")
    write_wav(v6, raw_v6)
    v6_out = os.path.join(HERE, "score-v6-22s.wav")
    m2 = loudnorm_two_pass(raw_v6, v6_out)
    print("v6 pass1:", json.dumps(m2), flush=True)

    # ---- blind A/B assignment (seeded; key ONLY in ab_key.json) ----
    pair = [pilot, v6_out]
    rng = random.Random(SEED)
    rng.shuffle(pair)
    ab1, ab2 = pair
    shutil.copyfile(ab1, os.path.join(HERE, "ab-1.wav"))
    shutil.copyfile(ab2, os.path.join(HERE, "ab-2.wav"))
    key = {"seed": SEED,
           "ab-1": os.path.basename(ab1),
           "ab-2": os.path.basename(ab2)}
    with open(os.path.join(HERE, "ab_key.json"), "w", encoding="utf-8") as f:
        json.dump(key, f, indent=2)
    print("ab assigned (see ab_key.json)", flush=True)

    # ---- silent pilot picture -> ab-1.mp4 / ab-2.mp4 (if pieces exist) ----
    flow = os.path.join(ROOT, "productions/tuong-gioi-storyboard/v7/lanes/v7flow")
    clips = [os.path.join(flow, f"v7_0{b}_t1.mp4") for b in (3, 5, 6)]
    if all(os.path.exists(c) for c in clips):
        silent = os.path.join(HERE, "pilot-picture-silent.mp4")
        fc = ("[0:v]tpad=stop_mode=clone:stop_duration=0.07,trim=duration=8,setpts=PTS-STARTPTS[v0];"
              "[1:v]tpad=stop_mode=clone:stop_duration=0.07,trim=duration=8,setpts=PTS-STARTPTS[v1];"
              "[2:v]trim=duration=6,setpts=PTS-STARTPTS[v2];"
              "[v0][v1][v2]concat=n=3:v=1:a=0[v]")
        cmd = ["ffmpeg", "-y", "-v", "error",
               "-i", clips[0], "-i", clips[1], "-i", clips[2],
               "-filter_complex", fc, "-map", "[v]",
               "-c:v", "libx264", "-preset", "veryfast", "-crf", "18",
               "-r", "24", "-pix_fmt", "yuv420p", silent]
        r = subprocess.run(cmd, capture_output=True, text=True)
        if r.returncode == 0 and os.path.exists(silent):
            for ab in ("ab-1", "ab-2"):
                subprocess.run(["ffmpeg", "-y", "-v", "error", "-i", silent,
                                "-i", os.path.join(HERE, ab + ".wav"),
                                "-map", "0:v", "-map", "1:a", "-c:v", "copy",
                                "-c:a", "aac", "-b:a", "192k", "-ar", "48000",
                                "-shortest", os.path.join(HERE, ab + ".mp4")],
                               check=True)
            print("wrote ab-1.mp4 / ab-2.mp4 over silent pilot picture", flush=True)
        else:
            print("silent picture mux failed:", r.stderr[-500:], flush=True)
    else:
        print("no v7flow pilot pieces; skipping mp4s", flush=True)

    # ---- final measurements ----
    results = {}
    for name in ("score-v7-pilot.wav", "ab-1.wav", "ab-2.wav", "score-v6-22s.wav"):
        results[name] = measure(os.path.join(HERE, name))
        print(name, json.dumps(results[name]), flush=True)
    with open(os.path.join(HERE, "measurements.json"), "w", encoding="utf-8") as f:
        json.dump(results, f, indent=2)
    print("done", flush=True)


if __name__ == "__main__":
    main()
