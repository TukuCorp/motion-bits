#!/usr/bin/env python3
"""Synthesize the 60.0 s dynamic orchestral score for Tưởng Giới v3.

Timeline and dynamics follow ``pipeline.md`` (10 shots, 60.0 s) and the
reference signature in ``teardown/hai-ba-trung/shots.md``: a 1.2 s
near-silence act break at 18.0-19.2 s, a quiet grief trough at
19.2-28.5 s, a whispered crescendo into the t=106 s rack-focus pivot
(28.5-36.0 s), war horns at 36.2/37.4 s, then the heroic climax.

Only numpy + wave are used for synthesis. The raw mix is written to
``_mb/hbt-score/raw_score.wav`` and mastered with ffmpeg loudnorm
(I=-14.3, TP=-1.7, LRA=11; two-pass linear when the filter reports that
linear normalization is safe, otherwise single-pass dynamic). TP=-1.7
is the -1.5 dBTP brief ceiling plus a 0.2 dB safety margin: a TP=-1.5
pass measures -1.42 dBTP overshoot, TP=-1.7 measures -1.62. Mastered into
``score.wav`` next to this script. Run: ``python make_score.py``.
"""

import json
import math
import os
import shutil
import subprocess
import wave
from pathlib import Path

import numpy as np

SR = 48000
DUR = 60.0
N = int(SR * DUR)
RNG = np.random.default_rng(20261207)
MIX = np.zeros((N, 2), dtype=np.float64)  # stereo accumulator

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[2]  # productions/<slug>/audio -> repo root
OUT = HERE / "score.wav"
RAW = ROOT / "_mb" / "hbt-score" / "raw_score.wav"

HARMONICS = {
    "string": [(1, 1.0), (2, 0.48), (3, 0.22), (4, 0.10), (5, 0.05), (6, 0.02)],
    "brass": [(1, 1.0), (2, 0.82), (3, 0.52), (4, 0.32), (5, 0.16), (6, 0.08)],
    "cello": [(1, 1.0), (2, 0.62), (3, 0.30), (4, 0.14), (5, 0.06)],
    "horn": [(1, 1.10), (2, 0.95), (3, 0.62), (4, 0.38), (5, 0.20), (6, 0.10)],
    "harp": [(1, 1.0), (2, 0.45), (3, 0.18), (4, 0.07)],
    "bell": [(1, 1.0), (2.0, 0.35), (2.74, 0.50), (3.76, 0.28), (5.40, 0.14)],
}
PRESETS = {  # attack s, release s, vibrato cents/rate, exponential decay rate
    "string": dict(attack=0.35, release=0.45, vib_cents=6.0, vib_rate=5.0, decay=0.0),
    "brass": dict(attack=0.09, release=0.18, vib_cents=2.0, vib_rate=4.8, decay=0.0),
    "cello": dict(attack=0.40, release=0.45, vib_cents=7.0, vib_rate=4.6, decay=0.0),
    "horn": dict(attack=0.16, release=0.28, vib_cents=2.0, vib_rate=4.2, decay=0.0),
    "harp": dict(attack=0.004, release=0.12, vib_cents=0.0, vib_rate=5.0, decay=2.6),
    "bell": dict(attack=0.003, release=0.20, vib_cents=0.0, vib_rate=5.0, decay=1.15),
}


def midi_freq(midi):
    return 440.0 * 2.0 ** ((midi - 69) / 12.0)


def _bounds(start, dur):
    i0 = max(0, int(round(start * SR)))
    i1 = min(N, int(round((start + dur) * SR)))
    return i0, i1


def add_tone(start, dur, midi, amp, kind="string", pan=0.0, attack=None,
             release=None, echo=True):
    """Add one additive tone (harmonics, vibrato, stereo detune, echoes)."""
    if amp <= 0 or start >= DUR:
        return
    preset = PRESETS[kind]
    atk = preset["attack"] if attack is None else attack
    rel = preset["release"] if release is None else release
    i0, i1 = _bounds(start, dur)
    n = i1 - i0
    if n <= 0:
        return
    t = np.arange(n) / SR
    env = np.ones(n)
    na = min(n, int(atk * SR))
    if na > 0:
        env[:na] *= 0.5 - 0.5 * np.cos(np.pi * np.arange(na) / na)
    nr = min(n, int(rel * SR))
    if nr > 0:
        env[-nr:] *= 0.5 + 0.5 * np.cos(np.pi * np.arange(nr) / nr)
    if preset["decay"] > 0:
        env *= np.exp(-preset["decay"] * t)
    harmonics = HARMONICS[kind]
    norm = math.sqrt(sum(w * w for _, w in harmonics))
    gains = (math.cos((pan + 1) * math.pi / 4), math.sin((pan + 1) * math.pi / 4))
    base = midi_freq(midi)
    for ch in (0, 1):
        detune = 2.0 ** (((-4.0 if ch == 0 else 4.0) / 1200.0)) if kind in PRESETS else 1.0
        freq = base * (detune if kind in ("string", "cello", "brass", "horn") else 1.0)
        if preset["vib_cents"] > 0:
            vib = 2.0 ** ((preset["vib_cents"] / 1200.0)
                          * np.sin(2 * np.pi * preset["vib_rate"] * t + 0.7 * ch))
            phase = 2 * np.pi * np.cumsum(freq * vib) / SR
        else:
            phase = 2 * np.pi * freq * t
        sig = np.zeros(n)
        for idx, (mult, weight) in enumerate(harmonics):
            sig += weight * np.sin(mult * phase + 0.35 * idx + 0.7 * ch)
        sig /= norm
        if kind == "string":  # gentle bow tremolo keeps pads alive
            sig *= 1.0 + 0.08 * np.sin(2 * np.pi * 4.5 * t + 1.3 * ch)
        MIX[i0:i1, ch] += amp * gains[ch] * env * sig
    if echo and kind in ("string", "brass", "cello", "horn") and dur >= 1.2:
        for delay, gain in ((0.13, 0.16), (0.29, 0.07)):
            add_tone(start + delay, dur, midi, amp * gain, kind, pan,
                     attack=min(atk, 0.25), release=rel, echo=False)


def add_chord(start, dur, notes, amp, kind="string", spread=0.7, attack=None,
              release=None, echo=True):
    if len(notes) == 1:
        pans = [0.0]
    else:
        pans = np.linspace(-spread, spread, len(notes))
    for note, pan in zip(notes, pans):
        add_tone(start, dur, note, amp, kind, float(pan), attack, release, echo)


def add_arpeggio(start, notes, step, dur, amp, kind="harp"):
    for i, note in enumerate(notes):
        pan = -0.45 + 0.9 * (i % 3) / 2.0
        add_tone(start + i * step, dur, note, amp, kind, pan, echo=False)


def _noise(n, smooth=1):
    noise = RNG.standard_normal(n)
    if smooth > 1:
        noise = np.convolve(noise, np.ones(smooth) / smooth, mode="same")
        noise /= np.std(noise) + 1e-9
    return noise


def add_drum(start, amp, f0=120.0, f1=45.0, dur=0.38, decay=9.0):
    """Kick/tom: pitch-swept sine plus a short noise thump, near-centre."""
    i0, i1 = _bounds(start, dur)
    n = i1 - i0
    if n <= 0:
        return
    t = np.arange(n) / SR
    freq = f1 + (f0 - f1) * np.exp(-t * 16.0)
    env = amp * (1.0 - np.exp(-t * 70.0)) * np.exp(-decay * t)
    noise_env = amp * 0.35 * np.exp(-t * 45.0) * _noise(n, smooth=15)
    for ch in (0, 1):
        phase = 2 * np.pi * np.cumsum(freq * (1.0 + 0.002 * ch)) / SR
        MIX[i0:i1, ch] += env * np.sin(phase) * 0.85 + noise_env * (1.0 - 0.15 * ch)


def add_timpani(start, dur, midi, amp):
    """Timpani: slightly falling pitch, inharmonic membrane modes."""
    i0, i1 = _bounds(start, dur)
    n = i1 - i0
    if n <= 0:
        return
    t = np.arange(n) / SR
    freq = midi_freq(midi) * (1.0 - 0.03 * (1.0 - np.exp(-t * 2.0)))
    env = np.ones(n)
    na = min(n, int(0.02 * SR))
    env[:na] *= np.arange(na) / max(na, 1)
    nr = min(n, int(0.35 * min(dur, 1.0) * SR))
    if nr > 0:
        env[-nr:] *= 0.5 + 0.5 * np.cos(np.pi * np.arange(nr) / nr)
    env *= np.exp(-0.9 * t / max(dur, 0.1)) ** 2
    modes = [(1.0, 0.9), (1.504, 0.45), (1.994, 0.30), (2.653, 0.15)]
    norm = math.sqrt(sum(w * w for _, w in modes))
    for ch in (0, 1):
        phase = 2 * np.pi * np.cumsum(freq * (1.0 + 0.0015 * ch)) / SR
        sig = sum(w * np.sin(m * phase) for m, w in modes) / norm
        MIX[i0:i1, ch] += amp * 0.72 * env * sig


def add_crash(start, dur, amp):
    """Cymbal wash: high-passed (differentiated) noise, decorrelated."""
    i0, i1 = _bounds(start, dur)
    n = i1 - i0
    if n <= 0:
        return
    t = np.arange(n) / SR
    env = amp * (1.0 - np.exp(-t * 120.0)) * np.exp(-3.0 * t / max(dur, 0.1))
    for ch in (0, 1):
        noise = _noise(n)
        high = np.diff(noise, prepend=noise[0])
        MIX[i0:i1, ch] += env * high * 0.45


def add_noise_hit(start, amp, dur=0.08):
    i0, i1 = _bounds(start, dur)
    n = i1 - i0
    if n <= 0:
        return
    t = np.arange(n) / SR
    env = amp * np.exp(-t * 55.0)
    for ch in (0, 1):
        noise = _noise(n)
        MIX[i0:i1, ch] += env * np.diff(noise, prepend=noise[0]) * 0.4


# --- Shot sections (pipeline.md beat sheet) --------------------------------

def s01_poster_map():
    # 0-3 s E minor, 3-6 s G major: string swell + warm brass fifths.
    add_chord(0.0, 3.0, [52, 55, 59, 64], 0.115, "string", attack=1.4, release=0.8)
    add_chord(0.0, 3.0, [40, 47, 52], 0.085, "brass", attack=0.7, release=0.5)
    add_tone(0.0, 3.0, 40, 0.18, "cello")
    add_chord(3.0, 3.0, [55, 59, 62, 67], 0.13, "string", attack=1.1, release=0.8)
    add_chord(3.0, 3.0, [43, 50, 55], 0.10, "brass", attack=0.6, release=0.5)
    add_tone(3.0, 3.0, 43, 0.19, "cello")


def s02_cradle():
    # 6-12 s: tender cello melody over a harp arpeggio (G-Em-C-D).
    pads = [(6.0, [55, 59, 62, 67]), (7.5, [52, 55, 59, 64]),
            (9.0, [60, 64, 67, 72]), (10.5, [57, 62, 66, 69])]
    harps = [[55, 59, 62, 67, 62, 59], [52, 55, 59, 64, 59, 55],
             [60, 64, 67, 72, 67, 64], [62, 66, 69, 74, 69, 66]]
    for (start, chord), arp in zip(pads, harps):
        add_chord(start, 1.5, chord, 0.038, "string", attack=0.5, release=0.4, echo=False)
        add_arpeggio(start, arp, 0.25, 0.55, 0.075, "harp")
    for start, note in ((6.0, 55), (7.5, 59), (9.0, 60), (10.5, 57)):
        add_tone(start, 1.45, note, 0.17, "cello", attack=0.25, release=0.3)
        add_tone(start, 1.45, note - 12, 0.07, "cello", attack=0.25, release=0.3, echo=False)


def s03_doorway():
    # 12-18 s: pulsing low strings, rising timpani tension, B-dominant glare.
    pat1 = [40, 52, 40, 47, 40, 52]
    pat2 = [40, 52, 47, 40, 50, 47]
    for i, note in enumerate(pat1):
        add_tone(12.0 + 0.5 * i, 0.46, note, 0.105 + 0.008 * i, "string",
                 attack=0.05, release=0.10, echo=False)
    for i, note in enumerate(pat2):
        add_tone(15.0 + 0.5 * i, 0.46, note, 0.135 + 0.009 * i, "string",
                 attack=0.05, release=0.10, echo=False)
    add_chord(12.0, 3.0, [52, 55, 59], 0.050, "string", attack=0.8, release=0.6, echo=False)
    add_chord(15.0, 3.0, [52, 55, 59], 0.065, "string", attack=0.8, release=0.6, echo=False)
    add_chord(16.5, 1.5, [47, 54, 59, 62], 0.055, "string", attack=0.5, release=0.5, echo=False)
    for start, amp in ((12.0, 0.08), (13.5, 0.12), (15.0, 0.16), (16.5, 0.20), (17.25, 0.22)):
        add_timpani(start, 0.8, 40, amp)


def grief_trough():
    # 19.2-28.5 s: -9 dB trough (s04 grief wide + s05 double ECU).
    add_tone(19.2, 4.8, 76, 0.060, "string", pan=-0.2, attack=1.8, release=1.2, echo=False)
    add_tone(19.2, 4.8, 71, 0.025, "string", pan=0.25, attack=1.8, release=1.2, echo=False)
    add_tone(24.0, 4.5, 79, 0.050, "string", pan=-0.1, attack=1.8, release=1.4, echo=False)
    add_tone(24.0, 4.5, 76, 0.020, "string", pan=0.3, attack=1.8, release=1.4, echo=False)
    add_tone(19.2, 9.3, 40, 0.025, "cello", attack=2.0, release=2.0, echo=False)
    for start, note, amp, pan in ((20.2, 76, 0.11, -0.35), (22.8, 71, 0.09, 0.2),
                                  (25.2, 67, 0.09, -0.15), (27.4, 76, 0.07, 0.3)):
        add_tone(start, 2.4, note, amp, "bell", pan=pan, echo=False)


def rack_focus_pivot():
    # 28.5-36.0 s (s06): whisper-quiet start, exponential cello+timpani rise.
    segs = [(28.5, 40, [52, 55, 59], 0.035, 0.018), (30.4, 43, [55, 59, 62], 0.060, 0.030),
            (32.3, 48, [55, 60, 64], 0.095, 0.045), (34.2, 47, [54, 59, 62], 0.150, 0.060)]
    for start, bass, chord, bamp, pamp in segs:
        add_tone(start, 1.9, bass, bamp, "cello", attack=0.9, release=0.6)
        add_chord(start, 1.9, chord, pamp, "string", attack=1.0, release=0.7, echo=False)
    add_tone(34.2, 1.8, 71, 0.045, "string", attack=0.8, release=0.7, echo=False)
    t = 28.9
    while t < 35.95:
        prog = (t - 28.5) / 7.5
        amp = 0.018 * (0.20 / 0.018) ** prog
        pitch = 40 if t < 30.4 else 43 if t < 32.3 else 48 if t < 34.2 else 47
        add_timpani(t, 0.30, pitch, amp)
        t += 0.25


def war_horns():
    # 36.0-42.0 s (s07): bronze horn blasts, then urgent brass + drums.
    add_chord(36.2, 1.0, [40, 47, 52], 0.24, "horn", spread=0.35, attack=0.16, release=0.25)
    add_chord(37.4, 0.75, [43, 50, 55], 0.22, "horn", spread=0.35, attack=0.14, release=0.22)
    add_crash(38.2, 1.4, 0.10)
    motif = [(38.2, 64), (38.65, 67), (39.1, 71), (39.55, 69), (40.0, 67), (40.45, 64)]
    for start, note in motif:
        add_tone(start, 0.42, note, 0.17, "brass", attack=0.06, release=0.12, echo=False)
    pat = [40, 52, 40, 47, 40, 52, 47, 50]
    for i, note in enumerate(pat):
        add_tone(38.2 + 0.5 * i, 0.46, note, 0.15, "string", attack=0.05, release=0.10, echo=False)
    add_chord(38.2, 3.8, [40, 52, 55, 59], 0.070, "horn", attack=0.4, release=0.8, echo=False)
    t, flip = 38.2, False
    while t < 41.95:
        if flip:
            add_drum(t, 0.20, f0=180.0, f1=70.0, dur=0.45, decay=7.0)   # tom
        else:
            add_drum(t, 0.25, f0=120.0, f1=45.0, dur=0.38, decay=9.0)   # kick
        flip = not flip
        t += 0.5
    add_timpani(38.2, 0.9, 40, 0.25)
    add_timpani(40.2, 0.9, 43, 0.22)


def heroic_rally():
    # 42.0-48.0 s (s08): full-throttle climax (Em-C-G-D).
    add_crash(42.0, 1.8, 0.16)
    chords = [(42.0, [52, 55, 59, 64], 40, [40, 47, 52]),
              (43.5, [60, 64, 67, 72], 48, [48, 55, 60]),
              (45.0, [55, 59, 62, 67], 43, [43, 50, 55]),
              (46.5, [50, 54, 57, 62], 38, [38, 45, 50])]
    for start, chord, root, brass_low in chords:
        add_chord(start, 1.5, chord, 0.120, "string", attack=0.35, release=0.3)
        add_chord(start, 1.5, brass_low, 0.105, "brass", attack=0.15, release=0.25)
        add_tone(start, 1.5, root, 0.22, "cello", attack=0.2, release=0.3, echo=False)
        add_timpani(start, 1.2, root + 12, 0.26)
    for start, note, dur in ((42.0, 64, 1.45), (43.5, 67, 1.45), (45.0, 71, 1.45),
                             (46.5, 69, 0.70), (47.25, 66, 0.70)):
        add_tone(start, dur, note, 0.20, "brass", attack=0.10, release=0.18)
    t, flip = 42.0, False
    while t < 47.95:
        if flip:
            add_drum(t, 0.24, f0=180.0, f1=70.0, dur=0.45, decay=7.0)
        else:
            add_drum(t, 0.28, f0=120.0, f1=45.0, dur=0.38, decay=9.0)
        add_noise_hit(t + 0.25, 0.035)
        flip = not flip
        t += 0.5


def cyan_tableau():
    # 48.0-54.0 s (s09): bright open major resolution, shimmering strings.
    segs = [(48.0, [55, 59, 62, 67], 43, 71), (50.0, [60, 64, 67, 72], 48, 67),
            (52.0, [55, 59, 62, 67], 43, 67)]
    for start, chord, root, melody in segs:
        add_chord(start, 2.0, chord, 0.100, "string", attack=0.5, release=0.6)
        add_chord(start, 2.0, [root, root + 7, root + 12], 0.120, "brass",
                  attack=0.25, release=0.4)
        add_tone(start, 2.0, root, 0.16, "cello", attack=0.3, release=0.4, echo=False)
        add_tone(start, 1.9, melody, 0.17, "brass", attack=0.15, release=0.3)
        add_timpani(start, 1.2, root + 12, 0.18)
        shim = [chord[i] + 12 for i in (0, 1, 2, 3, 2, 1)]
        add_arpeggio(start, shim, 0.375, 0.38, 0.042, "string")
    for t in (48.0, 49.0, 50.0, 51.0, 52.0, 53.0):
        add_drum(t, 0.10, f0=120.0, f1=45.0, dur=0.35, decay=9.0)


def title_tail():
    # 54.0-60.0 s (s10): graceful decrescendo into a warm decaying chord.
    segs = [(54.0, 2.0, [55, 59, 62, 67], 43, 67, 0.110, 0.090, 0.120),
            (56.0, 1.5, [52, 55, 59, 64], 40, 64, 0.090, 0.075, 0.100),
            (57.5, 1.0, [60, 64, 67, 72], 48, 67, 0.070, 0.060, 0.080),
            (58.5, 1.5, [52, 55, 59, 64], 40, 64, 0.055, 0.065, 0.070)]
    for start, dur, chord, root, melody, bamp, samp, camp in segs:
        final = start >= 58.5
        add_chord(start, dur, chord, samp, "string", attack=0.6,
                  release=1.2 if final else 0.5)
        add_chord(start, dur, [root, root + 7], bamp, "brass", attack=0.3,
                  release=1.0 if final else 0.4, echo=False)
        add_tone(start, dur, root, camp, "cello", attack=0.4,
                 release=1.0 if final else 0.4, echo=False)
        add_tone(start, min(dur, 1.9), melody, bamp, "brass", attack=0.25,
                 release=0.9 if final else 0.4, echo=False)
    add_timpani(54.0, 1.5, 55, 0.12)
    add_tone(58.6, 1.4, 76, 0.06, "bell", pan=0.2, echo=False)


def apply_gates():
    # Act-break dip: true near-silence 18.0-19.2 s, short cosine ramps.
    def ramp(i0, i1, down):
        n = i1 - i0
        w = 0.5 + 0.5 * np.cos(np.pi * np.arange(n) / max(n, 1))
        MIX[i0:i1] *= (w if down else 1.0 - w)[:, None]
    ramp(int(17.85 * SR), int(18.0 * SR), down=True)
    MIX[int(18.0 * SR):int(19.2 * SR)] = 0.0
    ramp(int(19.2 * SR), int(19.45 * SR), down=False)
    # Fade-out: cleanly to (exact) silence at 60.0 s.
    n = int(1.2 * SR)
    w = 0.5 + 0.5 * np.cos(np.pi * np.arange(n) / n)
    MIX[-n:] *= (w * w)[:, None]


def write_wav(path, data, peak_target=0.82):
    peak = float(np.max(np.abs(data))) or 1.0
    scaled = np.clip(data * (peak_target / peak), -1.0, 1.0)
    pcm = np.round(scaled * 32767.0).astype("<i2")
    with wave.open(str(path), "wb") as wf:
        wf.setnchannels(2)
        wf.setsampwidth(2)
        wf.setframerate(SR)
        wf.writeframes(pcm.tobytes())
    return peak


def _loudnorm_number(text):
    return float(str(text).split()[0])


def master(raw_path, out_path):
    """Master with ffmpeg loudnorm I=-14.3 TP=-1.7 LRA=11 (see module doc)."""
    ffmpeg = shutil.which("ffmpeg")
    if not ffmpeg:
        print("WARNING: ffmpeg not found; packed raw mix as score.wav", flush=True)
        shutil.copyfile(raw_path, out_path)
        return
    base = "loudnorm=I=-14.3:TP=-1.7:LRA=11"
    null_dev = "NUL" if os.name == "nt" else "-"
    measure_cmd = [ffmpeg, "-hide_banner", "-i", str(raw_path), "-vn",
                   "-af", base + ":print_format=json", "-f", "null", null_dev]
    res = subprocess.run(measure_cmd, capture_output=True, text=True)
    meas = None
    if res.returncode == 0 and "{" in res.stderr:
        try:
            meas = json.loads(res.stderr[res.stderr.rfind("{"):])
        except json.JSONDecodeError:
            meas = None
    filt = base  # single-pass dynamic fallback
    if meas and meas.get("normalization_type") == "linear":
        filt = (base + ":measured_I={input_i}:measured_TP={input_tp}"
                ":measured_LRA={input_lra}:measured_thresh={input_thresh}"
                ":offset={target_offset}:linear=true").format(
                    input_i=_loudnorm_number(meas["input_i"]),
                    input_tp=_loudnorm_number(meas["input_tp"]),
                    input_lra=_loudnorm_number(meas["input_lra"]),
                    input_thresh=_loudnorm_number(meas["input_thresh"]),
                    target_offset=_loudnorm_number(meas["target_offset"]))
        print(f"loudnorm: linear pass (raw I={meas['input_i']}, "
              f"LRA={meas['input_lra']}, TP={meas['input_tp']})", flush=True)
    else:
        print("loudnorm: dynamic pass", flush=True)
    cmd = [ffmpeg, "-y", "-hide_banner", "-i", str(raw_path), "-af", filt,
           "-ar", str(SR), "-ac", "2", str(out_path)]
    res = subprocess.run(cmd, capture_output=True, text=True)
    if res.returncode != 0:
        raise RuntimeError("ffmpeg loudnorm failed:\n" + res.stderr[-2000:])


def main():
    s01_poster_map()
    s02_cradle()
    s03_doorway()
    grief_trough()
    rack_focus_pivot()
    war_horns()
    heroic_rally()
    cyan_tableau()
    title_tail()
    apply_gates()
    RAW.parent.mkdir(parents=True, exist_ok=True)
    peak = write_wav(RAW, MIX)
    print(f"synthesized raw mix (pre-normalisation peak {peak:.3f}) "
          f"-> {RAW}", flush=True)
    master(RAW, OUT)
    print(f"mastered score -> {OUT}", flush=True)


if __name__ == "__main__":
    main()
