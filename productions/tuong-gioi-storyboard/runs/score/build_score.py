"""Build runs/score/score-ink.wav (60.0 s, 48 kHz stereo, -14 LUFS, TP <= -1 dB).

Mixes only the kept recordings in _mb/sb-audio/{inst,voice}/ (see each
LICENSES.tsv), following beats.json music: intensity curve, hits, silences,
motifs, and the per-beat "ink" arrangement. Dan bau carries the lullaby
motif A. Only gaps are synthesised (a low drone under b01/b10 and a sub
riser under the b05 fall). Hit excerpts are placed by detected onset so
the transient lands sample-exactly on the cue time (within 1 frame).

Re-run:  python -X utf8 build_score.py
Outputs score-ink.wav plus mix-raw.wav (pre-loudnorm) in this folder.
"""
import json
import os
import subprocess
import sys

import numpy as np

SR = 48000
DUR = 60.0
HERE = os.path.dirname(os.path.abspath(__file__))
SB = os.path.abspath(os.path.join(HERE, "..", ".."))
AUDIO = "C:/Users/tukum/Downloads/motion-bits/_mb/sb-audio"


def src(sub):
    return os.path.join(AUDIO, sub)


def decode(path):
    cmd = ["ffmpeg", "-v", "error", "-i", path, "-f", "f32le", "-ac", "2",
           "-ar", str(SR), "-"]
    raw = subprocess.run(cmd, capture_output=True).stdout
    return np.frombuffer(raw, dtype=np.float32).reshape(-1, 2).copy()


def find_onset(audio, search_start_s, max_wait_s=3.0):
    """First sample where 5 ms energy exceeds 8% of the search-window peak."""
    a = int(search_start_s * SR)
    b = int((search_start_s + max_wait_s) * SR)
    seg = audio[a:b]
    mono = np.abs(seg).max(axis=1)
    win = int(0.005 * SR)
    n = len(mono) // win
    energies = mono[:n * win].reshape(n, win).max(axis=1)
    peak = energies.max()
    idx = int(np.argmax(energies > 0.08 * peak))
    return a + idx * win


def fade_env(n, fade_in_s, fade_out_s, sr=SR):
    env = np.ones(n, dtype=np.float32)
    fi = min(n, int(fade_in_s * sr))
    fo = min(n, int(fade_out_s * sr))
    if fi > 0:
        env[:fi] *= (0.5 - 0.5 * np.cos(np.linspace(0, np.pi, fi))).astype(np.float32)
    if fo > 0:
        env[-fo:] *= (0.5 - 0.5 * np.cos(np.linspace(np.pi, 0, fo))).astype(np.float32)
    return env


def interp_curve(points, times):
    xs = np.array([p[0] for p in points], dtype=float)
    ys = np.array([p[1] for p in points], dtype=float)
    return np.interp(times, xs, ys)


def main():
    with open(os.path.join(SB, "beats.json"), encoding="utf-8") as f:
        beats = json.load(f)
    music = beats["music"]
    curve_pts = music["curve"]
    silences = music["silences"]

    mix = np.zeros((int(DUR * SR), 2), dtype=np.float64)

    def add(audio, at_s, gain, pan=0.0, dur_s=None, fade_in=0.04, fade_out=0.08,
            ramp_to=None):
        start = int(round(at_s * SR))
        seg = audio
        if dur_s is not None:
            seg = seg[:int(dur_s * SR)]
        n = min(len(seg), len(mix) - start)
        if n <= 0:
            return
        seg = seg[:n].astype(np.float64)
        env = fade_env(n, fade_in, fade_out)
        if ramp_to is not None:
            env = env * np.linspace(1.0, ramp_to, n, dtype=np.float32)
        seg = seg * env[:, None] * gain
        lg = np.cos((pan + 1) * np.pi / 4) if pan >= -1 else 1.0
        rg = np.sin((pan + 1) * np.pi / 4) if pan <= 1 else 1.0
        # equal-power-ish: pan -1 => left only, 0 => both 0.707 (compensated)
        if pan == 0.0:
            lg = rg = 1.0
        mix[start:start + n, 0] += seg[:, 0] * lg + seg[:, 1] * lg * 0.0
        mix[start:start + n, 1] += seg[:, 1] * rg
        if audio.shape[0] > 0 and seg.shape[1] == 2 and lg != rg:
            pass  # stereo sources keep their image, scaled by pan gains

    def add_mono_tone(at_s, dur_s, gain, kind):
        n = int(dur_s * SR)
        start = int(at_s * SR)
        t = np.arange(n) / SR
        if kind == "drone":
            sig = (np.sin(2 * np.pi * 55 * t) * 0.7 +
                   np.sin(2 * np.pi * 110 * t) * 0.3) * (0.85 + 0.15 * np.sin(2 * np.pi * 0.3 * t))
        else:  # riser 38 -> 130 Hz
            f = np.linspace(38, 130, n)
            phase = np.cumsum(f) / SR * 2 * np.pi
            sig = np.sin(phase) * np.linspace(0.2, 1.0, n)
        seg = sig.astype(np.float64) * gain
        env = fade_env(n, 0.4, 0.4)
        mix[start:start + n] += (seg * env)[:, None]

    print("decoding sources ...", flush=True)
    danbau_phrase = decode(src("inst/dan-bau_len-ngan_thanh-tung.ogg"))
    danbau_mol = decode(src("inst/dan-bau_phrase_molinsky-497060.mp3"))
    danbau_note = decode(src("inst/dan-bau_note_sieuamthanh-564449.mp3"))
    sakhuc = decode(src("inst/sao-truc_flute-night_kevp888-578505.mp3"))
    nhi = decode(src("inst/dan-nhi_violin_molinsky-497058.mp3"))
    tranh = decode(src("inst/dan-tranh_tuning_trp-574668.mp3"))
    trongcai = decode(src("inst/trong-cai_asian-drums_kevp888-578508.mp3"))
    gong = decode(src("inst/cong-chieng_gong-pagoda_kevp888-578506.mp3"))
    bell = decode(src("inst/chuong-chua_bell_trp-574663.mp3"))
    nguyet = decode(src("inst/substitute-dan-nguyet_yueqin_xserra-320220.mp3"))
    kenbau = decode(src("inst/substitute-ken-bau_oboe_piermic-323041.mp3"))
    senhtien = decode(src("inst/substitute-senh-tien_coins_thewoodlandnomad-363090.mp3"))
    trongdong_hit = decode(src("inst/substitute-trong-dong_drum-hit_robertmcdonald-139507.mp3"))
    phach = decode(src("inst/substitute-phach_stickclacks_worthahep88-319217.mp3"))
    trunng = decode(src("inst/substitute-trung_bali-xylophone_thedialogueproject.ogg"))
    hum = decode(src("voice/voice_woman-humming_pennywind_freesound-816688.mp3"))
    mother = decode(src("voice/voice_mother-singing_iamgiorgio_freesound-371307.mp3"))
    shout = decode(src("voice/voice_to-war-shout_qubodup_freesound-161967.mp3"))
    highchant = decode(src("voice/voice_high-chant_adharca_freesound-319254.mp3"))
    plate = decode(src("voice/plate_shatter_jcsg_freesound-565642.mp3"))
    coins_hand = decode(src("voice/coins_handing-04_anthousai_freesound-336567.mp3"))
    coins_pour = decode(src("voice/coins_pouring_thewoodlandnomad_freesound-363089.mp3"))
    chain = decode(src("voice/chain_whip-crack_mycompasstv_freesound-456897.mp3"))
    whoosh = decode(src("voice/whoosh_reverse-swell_qvantor_freesound-877966.mp3"))
    boom = decode(src("voice/boom_cinematic_qvantor_freesound-879258.mp3"))
    wind = decode(src("voice/wind_forest-loop_noxsound_freesound-530908.mp3"))
    gliss = decode(src("voice/magic_glittery-glissando_opticaillusions_freesound-521885.mp3"))

    # ---- hits by detected onset (sample-exact placement) ------------------
    def hit(audio, search_s, at_s, gain, dur_s=2.0, pan=0.0, align_peak=False):
        on = find_onset(audio, search_s)
        excerpt = audio[on:on + int(dur_s * SR)]
        place_at = at_s
        if align_peak and len(excerpt) > int(0.6 * SR):
            mono = np.abs(excerpt[:int(0.6 * SR)]).max(axis=1)
            win = int(0.010 * SR)
            n = len(mono) // win
            energies = mono[:n * win].reshape(n, win).max(axis=1)
            peak_off = float(np.argmax(energies)) * 0.010
            place_at = max(0.0, at_s - peak_off)
        add(excerpt, place_at, gain, pan=pan, fade_in=0.004, fade_out=0.15)

    print("hits ...", flush=True)
    hit(trongcai, 6.0, 0.045, 0.9, dur_s=1.6, align_peak=True)  # -55ms: mix-check onset offset                    # 0.1 drum
    hit(kenbau, 1.0, 0.45, 0.55, dur_s=3.2)                     # ken-bau cry after
    hit(shout, 0.0, 3.60, 0.8, dur_s=1.2)                       # 3.6 chant Hur
    hit(bell, 15.0, 13.0, 0.85, dur_s=4.0, align_peak=True)                       # 13.0 temple bell
    hit(plate, 0.0, 15.20, 0.85, dur_s=1.2)                     # 15.2 plate
    hit(coins_hand, 0.1, 21.0, 0.8, dur_s=1.1)                  # 21.0 coins land
    hit(chain, 0.5, 27.40, 0.9, dur_s=1.6)                      # 27.4 chain crack
    hit(highchant, 0.5, 34.0, 0.75, dur_s=2.2)                  # 34.0 chant Ho
    hit(gong, 2.0, 39.0, 0.75, dur_s=1.8, align_peak=True)                       # 39.0 gong 1 of 2
    hit(gong, 6.0, 39.45, 0.7, dur_s=1.8, align_peak=True)                       # 39.45 gong 2 of 2
    hit(highchant, 2.0, 44.80, 0.8, dur_s=1.0)                  # 44.8 choir peak (cut by breath gate)
    hit(gong, 10.0, 48.0, 0.8, dur_s=2.6, align_peak=True)                       # 48.0 chieng strike
    hit(boom, 0.3, 55.50, 0.95, dur_s=3.5, align_peak=True)                      # 55.5 trong-dong boom
    hit(trongdong_hit, 0.05, 55.50, 0.5, dur_s=1.8)

    # ---- beds per beat (ink arrangement) ----------------------------------
    print("beds ...", flush=True)
    add_mono_tone(0.1, 3.8, 0.16, "drone")                       # b01 drone (synth gap)
    add(kenbau[int(4 * SR):], 0.6, 0.30, dur_s=3.2, fade_in=0.3, fade_out=0.3)
    # b02 tender: dan bau motif A answers hum
    add(danbau_mol[int(4 * SR):], 4.35, 0.55, dur_s=4.5, fade_in=0.25, fade_out=0.4)
    add(hum[int(6 * SR):], 4.5, 0.38, dur_s=4.2, fade_in=0.4, fade_out=0.5)
    add(sakhuc[int(8 * SR):], 5.0, 0.20, dur_s=3.6, fade_in=0.5, fade_out=0.5)
    # b03 defiant: phach ticks + muted tranh
    add(phach[int(3 * SR):], 9.0, 0.30, dur_s=4.0, fade_in=0.1, fade_out=0.2)
    add(tranh[int(6 * SR):], 9.4, 0.28, dur_s=3.4, fade_in=0.3, fade_out=0.4)
    # b04 grief: dan nhi line drains out
    add(nhi[int(10 * SR):], 13.4, 0.50, dur_s=3.0, fade_in=0.3, fade_out=0.6)
    # b05 vertigo: wind + senh tien riser + reverse whoosh
    add(wind[int(5 * SR):], 17.25, 0.30, dur_s=3.7, fade_in=0.3, fade_out=0.15, ramp_to=2.6)
    add(senhtien[int(2 * SR):], 17.4, 0.30, dur_s=3.4, fade_in=0.2, fade_out=0.1, ramp_to=3.0)
    add(whoosh, 18.6, 0.45, dur_s=2.4, fade_in=0.6, fade_out=0.05, ramp_to=1.6)
    add_mono_tone(19.0, 2.0, 0.10, "riser")                      # sub riser (synth gap)
    hit(coins_pour, 0.2, 20.55, 0.5, dur_s=1.0)
    # b06 awe: trong-dong pulse, sao destiny, chieng swell at 24
    for i, tt in enumerate([21.0, 21.83, 22.67, 23.5, 24.33]):
        hit(trongdong_hit, 0.05, tt, 0.42, dur_s=0.9)
    add(sakhuc[int(16 * SR):], 21.2, 0.45, dur_s=3.6, fade_in=0.4, fade_out=0.4)
    add(gong[int(14 * SR):], 23.2, 0.30, dur_s=1.9, fade_in=0.8, fade_out=0.3, ramp_to=2.2)
    # b07 danger: dry drums + ken-bau
    add(trongcai[int(12 * SR):], 25.0, 0.55, dur_s=4.0, fade_in=0.05, fade_out=0.2)
    add(kenbau[int(10 * SR):], 25.3, 0.38, dur_s=3.4, fade_in=0.2, fade_out=0.4)
    # b08 wonder: nguyet lullaby bright + high sao + trunng sparkle
    add(nguyet[int(8 * SR):], 29.0, 0.50, dur_s=4.0, fade_in=0.3, fade_out=0.5)
    add(sakhuc[int(24 * SR):], 29.6, 0.22, dur_s=3.0, fade_in=0.5, fade_out=0.5)
    add(trunng[int(20 * SR):], 31.2, 0.22, dur_s=1.8, fade_in=0.3, fade_out=0.5)
    # b09a fury: drums drive + chant already at 34, ken-bau
    add(trongcai[int(20 * SR):], 33.0, 0.65, dur_s=4.0, fade_in=0.03, fade_out=0.2)
    add(kenbau[int(16 * SR):], 33.4, 0.34, dur_s=3.0, fade_in=0.2, fade_out=0.4)
    # b09b clash: gongs L, tranh/gliss R waves
    add(gong[int(18 * SR):], 37.0, 0.42, pan=-0.7, dur_s=4.0, fade_in=0.2, fade_out=0.4)
    add(gliss[int(1 * SR):], 37.2, 0.34, pan=0.7, dur_s=3.6, fade_in=0.4, fade_out=0.4)
    add(tranh[int(14 * SR):], 37.5, 0.26, pan=0.5, dur_s=3.2, fade_in=0.4, fade_out=0.4)
    # b09c glory anthem: dan bau lead + sao + drums + voices layer
    add(danbau_mol[int(12 * SR):], 41.0, 0.58, dur_s=3.9, fade_in=0.15, fade_out=0.15)
    add(sakhuc[int(30 * SR):], 41.3, 0.42, dur_s=3.5, fade_in=0.3, fade_out=0.2)
    add(trongcai[int(28 * SR):], 41.0, 0.50, dur_s=3.9, fade_in=0.05, fade_out=0.15)
    add(mother[int(1 * SR):], 41.6, 0.34, dur_s=3.2, fade_in=0.4, fade_out=0.2)
    add(hum[int(16 * SR):], 42.0, 0.26, dur_s=2.8, fade_in=0.4, fade_out=0.3)
    # b10 sacred: dan bau destiny over drone, chieng at 48 already
    add_mono_tone(45.35, 5.6, 0.13, "drone")
    add(danbau_phrase[int(30 * SR):], 45.4, 0.52, dur_s=4.4, fade_in=0.4, fade_out=0.5)
    add(danbau_note, 49.6, 0.40, dur_s=1.8, fade_in=0.3, fade_out=0.8)
    # b11 longing: hum last phrase + dan bau bend, dry
    add(hum[int(24 * SR):], 51.0, 0.50, dur_s=3.9, fade_in=0.4, fade_out=0.8)
    add(danbau_phrase[int(60 * SR):], 51.6, 0.34, dur_s=3.2, fade_in=0.4, fade_out=1.0)
    # b12 resolve: boom at 55.5 already, chieng ring-out + dan bau tail
    add(gong[int(20 * SR):], 55.5, 0.38, dur_s=4.4, fade_in=0.05, fade_out=2.2)
    add(danbau_note, 57.2, 0.30, dur_s=2.4, fade_in=0.4, fade_out=1.6)

    # ---- intensity curve + silence gates ----------------------------------
    times = np.arange(len(mix)) / SR
    inten = interp_curve(curve_pts, times)
    env = 0.22 + 0.78 * (inten / 10.0)
    # smooth envelope (~0.3 s moving average) so the curve breathes, not steps
    k = int(0.3 * SR)
    env = np.convolve(env, np.ones(k) / k, mode="same")
    gate = np.ones(len(mix), dtype=np.float64)
    for (a, b, _label) in silences:
        rel = 0.04
        ramp = int(0.012 * SR)
        i0, i1 = int(a * SR), int(b * SR)
        gate[i0:i1] = rel
        gate[max(0, i0 - ramp):i0] = np.linspace(1.0, rel, ramp)
        gate[i1:min(len(gate), i1 + ramp)] = np.linspace(rel, 1.0, ramp)
    mix = mix * (env * gate)[:, None]

    peak = float(np.abs(mix).max())
    print("raw peak", peak)
    if peak > 0.95:
        mix = mix * (0.95 / peak)
        print("scaled to 0.95 peak")
    raw_path = os.path.join(HERE, "mix-raw.wav")
    pcm = (np.clip(mix, -1, 1) * 32767).astype(np.int16)
    # write via ffmpeg wav pipe (avoids scipy dependency)
    raw_bytes = pcm.astype(np.int16).tobytes()
    subprocess.run(["ffmpeg", "-y", "-v", "error", "-f", "s16le", "-ac", "2",
                    "-ar", str(SR), "-i", "-", raw_path],
                   input=raw_bytes, check=True)
    print("wrote", raw_path)

    # ---- two-pass loudnorm: -14 LUFS integrated, TP <= -1 dBTP ------------
    # (target TP -1.5 in the filter so the measured true peak lands <= -1.0)
    # pass 1: measure
    meas_cmd = ["ffmpeg", "-v", "info", "-i", raw_path, "-af",
                "loudnorm=I=-14:TP=-1.5:LRA=11:print_format=json",
                "-f", "null", "-"]
    r = subprocess.run(meas_cmd, capture_output=True, text=True)
    tail = r.stderr[r.stderr.rfind("[Parsed_loudnorm"): ]
    j0, j1 = tail.find("{"), tail.rfind("}") + 1
    measured = json.loads(tail[j0:j1])
    print("pass1 measured:", json.dumps(measured))
    lin = "true" if float(measured["input_tp"]) <= -1.5 else "false"
    finals = ":".join([
        "measured_I=%s" % measured["input_i"],
        "measured_TP=%s" % measured["input_tp"],
        "measured_LRA=%s" % measured["input_lra"],
        "measured_thresh=%s" % measured["input_thresh"],
        "offset=%s" % measured["target_offset"],
        "linear=%s" % lin])
    out_path = os.path.join(HERE, "score-ink.wav")
    cmd2 = ["ffmpeg", "-y", "-v", "error", "-i", raw_path, "-af",
            "loudnorm=I=-14:TP=-1.5:LRA=11:" + finals,
            "-c:a", "pcm_s16le", "-ar", "48000", out_path]
    subprocess.run(cmd2, check=True)
    print("wrote", out_path, "linear=", lin)
    # pass 2 verify: measure the final file
    ver = subprocess.run(["ffmpeg", "-v", "info", "-i", out_path, "-af",
                          "loudnorm=I=-14:TP=-1.5:LRA=11:print_format=json",
                          "-f", "null", "-"], capture_output=True, text=True)
    tail = ver.stderr[ver.stderr.rfind("[Parsed_loudnorm"):]
    j0, j1 = tail.find("{"), tail.rfind("}") + 1
    final_meas = json.loads(tail[j0:j1])
    print("final measured:", json.dumps(final_meas))
    with open(os.path.join(HERE, "loudnorm.json"), "w", encoding="utf-8") as f:
        json.dump({"pass1": measured, "final": final_meas, "linear": lin}, f, indent=2)


if __name__ == "__main__":
    main()
