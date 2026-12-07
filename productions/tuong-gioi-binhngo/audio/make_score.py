#!/usr/bin/env python3
"""Synthesize the 60 s epic ink-wash trailer score for Tưởng Giới v2 (Bình Ngô).

Output: score.wav — 60.0 s, 48 kHz stereo, mastered with ffmpeg loudnorm
(I=-13, TP=-1.5, LRA=6). Palette: D minor / ngũ cung D-F-G-A-C.

Shot map (matches productions/tuong-gioi-binhngo/pipeline.md):
  s01  0.0- 5.0  ominous drone, heartbeat war-drum, crimson whoosh @2.5
  s02  5.0-11.0  đàn tranh pluck motif over soft drone
  s03 11.0-16.0  rising pulse, ribbon-whip wind whooshes
  s04 16.0-22.0  porcelain shatter, underwater sub-drop @18.5
  s05 22.0-28.0  low brass swell + temple bell (Xứ Thanh Giang)
  s06 28.0-34.0  paper-storm whooshes, urgent war-drums
  s07 34.0-39.0  ticking war-drum / pluck tension over the map
  s08 39.0-45.0  peak: chain clanks, heavy taiko, fast ostinato
  s09 45.0-50.0  poetic breath: shimmer plucks + moonlight pad
  s10 50.0-55.5  crescendo riser, rapid stings 54.7-55.5, boom @55.5
  s11 55.5-60.0  dark tail, distant bronze bell fading to silence

Pure numpy/scipy synthesis (no samples). Deterministic seed.
"""
import json
import subprocess
import sys
from pathlib import Path

import numpy as np
from scipy.io import wavfile
from scipy.signal import butter, lfilter, sawtooth, sosfilt

SR = 48000
DUR = 60.0
N = int(SR * DUR)
HERE = Path(__file__).resolve().parent
OUT = HERE / "score.wav"
RAW = HERE / "score_raw.wav"
RNG = np.random.default_rng(20261207)

MIX = np.zeros((N, 2), dtype=np.float64)  # stereo float mix
T = np.arange(N) / SR


def mtof(midi):
    return 440.0 * 2.0 ** ((midi - 69) / 12.0)


# Ngũ cung on D: D F G A C — midi helpers
D2, F2, G2, A2, C3 = 38, 41, 43, 45, 48
D3, F3, G3, A3, C4 = 50, 53, 55, 57, 60
D4, F4, G4, A4, C5, D5 = 62, 65, 67, 69, 72, 74


def pan_gains(pan):
    """Equal-power pan, pan in [-1, 1]."""
    ang = (pan + 1.0) * np.pi / 4.0
    return np.cos(ang), np.sin(ang)


def add(start_s, mono, pan=0.0, gain=1.0):
    """Add a mono segment to the stereo mix at start_s (seconds)."""
    i0 = int(start_s * SR)
    if i0 >= N or i0 < 0:
        return
    i1 = min(N, i0 + len(mono))
    if i1 <= i0:
        return
    gl, gr = pan_gains(pan)
    seg = mono[: i1 - i0] * gain
    MIX[i0:i1, 0] += seg * gl
    MIX[i0:i1, 1] += seg * gr


def lowpass(sig, cutoff, order=4):
    sos = butter(order, cutoff, btype="low", fs=SR, output="sos")
    return sosfilt(sos, sig)


def highpass(sig, cutoff, order=2):
    sos = butter(order, cutoff, btype="high", fs=SR, output="sos")
    return sosfilt(sos, sig)


def bandpass(sig, lo, hi, order=2):
    sos = butter(order, [lo, hi], btype="band", fs=SR, output="sos")
    return sosfilt(sos, sig)


def env_exp(n, tau_s):
    t = np.arange(n) / SR
    return np.exp(-t / tau_s)


def env_ar(n, attack_s, release_s):
    """Raised-cosine attack / release envelope, sustain = 1 in between."""
    env = np.ones(n)
    na = max(1, int(attack_s * SR))
    nr = max(1, int(release_s * SR))
    if na > 1:
        env[:na] = 0.5 - 0.5 * np.cos(np.pi * np.arange(na) / na)
    if nr > 1 and n - nr > 0:
        env[n - nr:] *= 0.5 + 0.5 * np.cos(np.pi * np.arange(nr) / nr)
    return env


def time_s(n):
    return np.arange(n) / SR


# --- instruments -----------------------------------------------------------

def pluck(freq, dur=1.1, damp=0.996):
    """Karplus-Strong plucked string (đàn tranh) via a sparse IIR comb."""
    n = int(dur * SR)
    p = max(2, int(round(SR / freq)))
    burst = RNG.standard_normal(p)
    burst *= np.hanning(p) * 0.9 + 0.1
    a = np.zeros(p + 2)
    a[0], a[p], a[p + 1] = 1.0, -0.5 * damp, -0.5 * damp
    exc = np.zeros(n)
    exc[:p] = burst
    y = lfilter([1.0], a, exc)
    # gentle lowpass darkens the bright KS attack on long notes
    return lowpass(y[:n], min(6000.0, freq * 14), order=2)


def bell(freq, dur=3.0, gain=1.0, bright=True):
    n = int(dur * SR)
    t = time_s(n)
    ratios = [1.0, 2.02, 2.74, 3.76, 5.43]
    amps = [1.0, 0.62, 0.42, 0.24, 0.12] if bright else [1.0, 0.4, 0.22, 0.1, 0.05]
    taus = [dur / 2.2, dur / 3.0, dur / 4.0, dur / 5.0, dur / 6.5]
    sig = np.zeros(n)
    for r, a, tau in zip(ratios, amps, taus):
        sig += a * np.sin(2 * np.pi * freq * r * t) * np.exp(-t / tau)
    # strike transient
    ns = int(0.03 * SR)
    sig[:ns] += RNG.standard_normal(ns) * np.exp(-time_s(ns) / 0.008) * 0.35
    return sig * gain


def drum(start_s, gain=1.0, size=1.0, pan=0.0, rim=0.0):
    """Taiko: pitched sub-punch (sine sweep) + filtered noise body + rim."""
    dur = 0.85
    n = int(dur * SR)
    t = time_s(n)
    f0, f1 = 135.0 / size, 38.0 / size
    finst = f1 + (f0 - f1) * np.exp(-t * 14.0)
    phase = 2 * np.pi * np.cumsum(finst) / SR
    punch = np.sin(phase) * np.exp(-t / (0.22 / size ** 0.3))
    noise = RNG.standard_normal(n)
    body = lowpass(noise, 1100, order=2) * np.exp(-t / 0.11) * 0.85
    sig = punch + body
    if rim > 0:  # resonant rim tick: short bright partials
        for fr, a in ((1750.0, 0.5), (2630.0, 0.3), (3410.0, 0.18)):
            sig += a * np.sin(2 * np.pi * fr * t) * np.exp(-t / 0.045)
        sig += highpass(RNG.standard_normal(n), 3000) * np.exp(-t / 0.03) * 0.4
        sig *= 1.0
        add(start_s, sig, pan, gain * (0.75 + 0.5 * rim))
        return
    add(start_s, sig, pan, gain)


def whoosh(start_s, dur=1.0, gain=1.0, center=900.0, pan=0.0):
    """Band-passed noise burst; the sine envelope gives the sweep feel."""
    n = int(dur * SR)
    t = time_s(n)
    lo = max(60.0, center * 0.45)
    hi = min(center * 2.4, SR / 2 - 500)
    sig = bandpass(RNG.standard_normal(n), lo, hi)
    env = np.sin(np.pi * np.clip(t / dur, 0, 1)) ** 1.5
    sig *= env
    sig = highpass(sig, 120, order=1)
    add(start_s, sig, pan, gain)


def sub_sweep(start_s, f0, f1, dur, gain):
    n = int(dur * SR)
    t = time_s(n)
    finst = np.exp(np.linspace(np.log(f0), np.log(f1), n))
    phase = 2 * np.pi * np.cumsum(finst) / SR
    sig = np.sin(phase) * env_ar(n, min(0.03, dur * 0.1), dur * 0.35)
    add(start_s, sig, 0.0, gain)


def shatter(start_s, gain=1.0):
    n = int(0.9 * SR)
    t = time_s(n)
    sig = highpass(RNG.standard_normal(n), 2400) * np.exp(-t / 0.16) * 0.9
    add(start_s, sig, 0.0, gain)
    for _ in range(14):  # porcelain shards: bright metallic pings
        off = start_s + RNG.uniform(0, 0.55)
        fr = RNG.uniform(1800, 7500)
        nn = int(0.25 * SR)
        tt = time_s(nn)
        ping = np.sin(2 * np.pi * fr * tt) * np.exp(-tt / RNG.uniform(0.03, 0.12))
        ping += 0.6 * np.sin(2 * np.pi * fr * 1.47 * tt) * np.exp(-tt / 0.05)
        add(off, ping, RNG.uniform(-0.8, 0.8), gain * RNG.uniform(0.15, 0.5))


def clank(start_s, gain=1.0, pan=0.0):
    n = int(0.35 * SR)
    t = time_s(n)
    base = RNG.uniform(850, 1500)
    sig = np.zeros(n)
    for r, a, tau in ((1.0, 1.0, 0.09), (1.48, 0.6, 0.07), (2.13, 0.45, 0.05), (2.91, 0.3, 0.035)):
        sig += a * np.sin(2 * np.pi * base * r * t) * np.exp(-t / tau)
    sig += bandpass(RNG.standard_normal(n), 1500, 7000) * np.exp(-t / 0.035) * 0.7
    add(start_s, sig, pan, gain)


def brass(start_s, midis, dur, gain, attack=0.8, release=0.6, cutoff=950.0, pan=0.0):
    n = int(dur * SR)
    t = time_s(n)
    sig = np.zeros(n)
    for m in midis:
        f = mtof(m)
        sig += sawtooth(2 * np.pi * f * t) * 0.55
        sig += sawtooth(2 * np.pi * f * 1.003 * t) * 0.35  # detune chorus
        sig += np.sin(2 * np.pi * f / 2 * t) * 0.5  # sub octave weight
    sig = lowpass(sig, cutoff)
    sig *= env_ar(n, attack, release)
    add(start_s, sig, pan, gain)


def saw_pluck(freq, dur=0.22):
    """Short low saw stab for the fast driving ostinato."""
    n = int(dur * SR)
    t = time_s(n)
    sig = sawtooth(2 * np.pi * freq * t) + 0.6 * np.sin(2 * np.pi * freq * t)
    sig = lowpass(sig, 700, order=2)
    return sig * np.exp(-t / (dur / 3.0))


def pad(start_s, midis, dur, gain):
    n = int(dur * SR)
    t = time_s(n)
    sig = np.zeros(n)
    for m in midis:
        f = mtof(m)
        sig += np.sin(2 * np.pi * f * t) * 0.6
        sig += sawtooth(2 * np.pi * f * t, width=0.5) * 0.35
        sig += np.sin(2 * np.pi * f * 1.004 * t) * 0.3
    sig *= env_ar(n, 1.4, 1.4)
    add(start_s, lowpass(sig, 1600, order=2), 0.0, gain)


# --- drone bed (continuous, breathes with the sections) --------------------

# per-section drone gain: quiet under plucks/poetic beat, huge at climax
SECTION_GAIN = [0.95, 0.55, 0.72, 0.62, 0.88, 0.78, 0.58, 1.05, 0.38, 1.1, 0.55]
BOUNDARIES = [0, 5, 11, 16, 22, 28, 34, 39, 45, 50, 55.5, 60.0]


def drone_gain_array():
    g = np.zeros(N)
    for i, (a, b) in enumerate(zip(BOUNDARIES[:-1], BOUNDARIES[1:])):
        g[int(a * SR):int(b * SR)] = SECTION_GAIN[i]
    # smooth the steps over ~0.8 s so sections crossfade, not click
    # (cumulative-sum moving average: O(N), not a direct convolution)
    w = int(0.8 * SR)
    pl, pr = w // 2, w - 1 - w // 2
    xp = np.pad(g, (pl, pr), mode="edge")
    cs = np.concatenate(([0.0], np.cumsum(xp)))
    g = (cs[w:] - cs[:-w]) / w
    g *= 0.75 + 0.25 * np.sin(2 * np.pi * 0.11 * T)  # slow breath LFO
    # enter over 1 s, leave cleanly in the final 2 s
    g[: SR] *= np.linspace(0, 1, SR)
    tail = int(2.0 * SR)
    g[-tail:] *= 0.5 + 0.5 * np.cos(np.pi * np.arange(tail) / tail)
    return g


def build_drone():
    f = mtof(D2)
    sig = (sawtooth(2 * np.pi * f * T) * 0.5
           + sawtooth(2 * np.pi * f * 1.002 * T) * 0.35
           + sawtooth(2 * np.pi * f * T, width=0.5) * 0.5
           + np.sin(2 * np.pi * f / 2 * T) * 0.9
           + np.sin(2 * np.pi * f * 1.5 * T) * 0.18)  # fifth shimmer
    sig = lowpass(sig, 420, order=4)
    return sig * drone_gain_array() * 0.55


# --- arrangement ------------------------------------------------------------

def arrange():
    # s01 0-5: ominous drone + slow heartbeat war-drum + crimson whoosh @2.5
    for t0, g in ((0.4, 0.8), (0.95, 0.45), (2.0, 0.85), (2.55, 0.5), (3.6, 1.0), (4.15, 0.55)):
        drum(t0, g, size=1.3)
    whoosh(2.5, 1.3, 0.55, center=520, pan=-0.3)
    whoosh(0.1, 4.6, 0.16, center=280, pan=0.2)  # faint wind bed

    # s02 5-11: warm ethereal đàn tranh pentatonic motif + soft echo
    melody = [(5.3, D5), (5.9, A4), (6.5, F4), (7.1, G4), (7.8, A4),
              (8.4, C5), (9.0, A4), (9.6, F4), (10.2, G4), (10.7, D4)]
    for t0, m in melody:
        add(t0, pluck(mtof(m), 1.4), pan=RNG.uniform(-0.35, 0.35), gain=0.5)
        add(t0 + 0.38, pluck(mtof(m), 1.0), pan=RNG.uniform(-0.5, 0.5), gain=0.18)
    pad(5.2, [D3, A3, F3], 5.4, 0.16)

    # s03 11-16: rising rhythmic pulse + sharp ribbon-whip whooshes
    t0, interval = 11.4, 0.5
    step = 0
    while t0 < 15.9:
        drum(t0, 0.45 + 0.012 * step, size=1.15, rim=0.4)
        t0 += interval
        interval = max(0.24, interval * 0.93)
        step += 1
    for t0, m in [(11.8, D3), (12.6, F3), (13.4, G3), (14.2, A3), (15.0, C4), (15.6, D4)]:
        add(t0, pluck(mtof(m), 0.8), pan=0.25, gain=0.34)
    whoosh(13.5, 0.38, 0.8, center=2400, pan=0.6)   # ribbon whip
    whoosh(15.15, 0.45, 0.85, center=2800, pan=-0.5)

    # s04 16-22: porcelain shatter + underwater sub-drop @18.5
    shatter(16.6, 0.9)
    drum(17.1, 0.7, size=1.2)
    sub_sweep(18.5, 85, 27, 1.5, 1.15)
    whoosh(18.4, 1.8, 0.5, center=300, pan=0.0)
    drum(18.5, 1.1, size=1.5)
    for t0, m in [(19.6, C5), (20.3, A4), (21.0, F4), (21.6, G4)]:  # droplet plucks
        add(t0, pluck(mtof(m), 1.6), pan=RNG.uniform(-0.6, 0.6), gain=0.3)
        add(t0 + 0.5, pluck(mtof(m), 1.2), pan=RNG.uniform(-0.6, 0.6), gain=0.1)
    whoosh(19.8, 1.8, 0.3, center=380, pan=-0.2)  # underwater wash

    # s05 22-28: majestic low brass swell + temple bell over the reveal
    brass(22.1, [D3, F3, A3, C4], 5.6, 0.5, attack=2.2, release=1.4)
    add(23.5, bell(mtof(D3), 4.2, 0.55), pan=0.0)
    add(26.0, bell(mtof(A2), 3.2, 0.35), pan=0.2)
    drum(22.2, 1.0, size=1.4)
    drum(24.2, 0.55, size=1.3)
    drum(26.4, 0.75, size=1.35)

    # s06 28-34: rushing wind/paper storm + urgent driving war-drums
    for i, t0 in enumerate((28.3, 29.4, 30.8, 32.0, 33.2)):
        whoosh(t0, 0.9, 0.55 + 0.06 * i, center=1000 + 350 * i, pan=(-1) ** i * 0.7)
    t0 = 28.2
    while t0 < 33.9:
        drum(t0, 0.62, size=1.1, rim=0.5)
        t0 += 0.42
    arp = [D4, F4, G4, A4, C5, D5, C5, A4]
    for i, m in enumerate(arp):
        add(31.0 + i * 0.34, pluck(mtof(m), 0.9), pan=(-1) ** i * 0.4, gain=0.32)

    # s07 34-39: taut ticking war-drum & plucked tension over the map
    t0 = 34.2
    i = 0
    while t0 < 38.9:
        drum(t0, 0.38, size=0.8, rim=1.0, pan=(-1) ** i * 0.45)
        t0 += 0.25
        i += 1
    tension = [(34.4, D3), (35.0, D3), (35.6, F3), (36.2, G3), (36.8, A3),
               (37.4, G3), (38.0, F3), (38.5, D3)]
    for t0, m in tension:
        add(t0, pluck(mtof(m), 0.7), pan=-0.2, gain=0.4)
    drum(34.3, 0.7, size=1.25)
    drum(37.8, 0.8, size=1.3)

    # s08 39-45: peak — chain clanks, heavy taiko, fast driving ostinato
    ostinato = [D2, D2, F2, D2, G2, D2, A2, C3]
    for i in range(60):  # 16ths @150bpm = 0.1 s steps over 6 s
        m = ostinato[(i // 2) % len(ostinato)] if i % 8 >= 6 else ostinato[i % len(ostinato)]
        add(39.1 + i * 0.1, saw_pluck(mtof(m)), pan=(-1) ** i * 0.15, gain=0.42)
    for t0 in (39.2, 40.2, 41.2, 42.2, 43.2, 44.2):
        drum(t0, 1.05, size=1.35)
    for t0 in (39.7, 40.7, 41.7, 42.7, 43.7, 44.7):
        drum(t0, 0.7, size=1.05, rim=0.6, pan=0.35)
    for i, t0 in enumerate((39.8, 41.3, 42.7, 44.2)):
        clank(t0, 0.8, pan=(-1) ** i * 0.55)

    # s09 45-50: poetic breath — still alive, not silent
    pad(45.2, [D3, F3, A3, C4], 4.8, 0.3)
    for t0, m in [(45.6, C5), (46.4, A4), (47.2, F4), (48.0, G4), (48.8, D5), (49.5, A4)]:
        add(t0, pluck(mtof(m), 1.8), pan=RNG.uniform(-0.5, 0.5), gain=0.34)
        add(t0 + 0.45, pluck(mtof(m), 1.2), pan=RNG.uniform(-0.5, 0.5), gain=0.11)
    add(47.5, bell(mtof(D4), 2.4, 0.16, bright=False), pan=0.15)
    whoosh(46.0, 3.6, 0.14, center=700, pan=-0.3)  # soft moonlight breeze

    # s10 50-55.5: colossal crescendo riser + rapid stings into the boom
    whoosh(50.2, 4.6, 0.7, center=1600, pan=0.0)
    whoosh(52.0, 3.2, 0.75, center=2600, pan=-0.4)
    sub_sweep(50.3, mtof(D3), mtof(D5), 4.4, 0.34)  # rising shepard-ish sine
    brass(51.0, [D3, F3, A3], 4.4, 0.4, attack=3.4, release=0.4, cutoff=1400)
    t0, interval = 52.0, 0.32
    while t0 < 55.45:  # accelerating drum roll
        drum(t0, 0.4 + (t0 - 52.0) * 0.09, size=1.0, rim=0.7, pan=RNG.uniform(-0.3, 0.3))
        t0 += interval
        interval = max(0.07, interval * 0.9)
    for t0 in (54.7, 54.95, 55.2, 55.45):  # rapid sting hits
        brass(t0, [D3, F3, A3, C4], 0.32, 0.75, attack=0.015, release=0.2, cutoff=2200)
        drum(t0, 1.0, size=1.2)
    # massive sub-boom @55.5
    sub_sweep(55.5, 62, 24, 2.2, 1.5)
    drum(55.5, 1.35, size=1.7)
    brass(55.5, [D2, D3, F3, A3], 1.8, 0.55, attack=0.02, release=1.2, cutoff=1600)

    # s11 55.5-60: dark tail + single distant bronze bell -> silence
    add(56.2, bell(mtof(D2) * 2, 4.0, 0.5, bright=False), pan=0.0)
    whoosh(56.0, 3.6, 0.2, center=240, pan=0.25)


def master_and_write():
    # fade the very end to true silence at exactly 60.0 s
    tail = int(0.6 * SR)
    fade = 0.5 + 0.5 * np.cos(np.pi * np.arange(tail) / tail)
    MIX[-tail:, 0] *= fade
    MIX[-tail:, 1] *= fade
    peak = np.max(np.abs(MIX))
    if peak > 0:
        MIX[:] *= 0.89 / peak  # -1 dBFS headroom before loudnorm
    pcm = (np.clip(MIX, -1, 1) * 32767).astype(np.int16)
    wavfile.write(str(RAW), SR, pcm)


def _measure(path):
    """ffmpeg loudnorm analysis pass; returns the JSON stats dict."""
    meas = subprocess.run(
        ["ffmpeg", "-y", "-i", str(path),
         "-af", "loudnorm=I=-13:TP=-1.5:LRA=6:print_format=json", "-f", "null", "-"],
        capture_output=True, text=True)
    txt = meas.stderr
    return json.loads(txt[txt.rfind("{"):txt.rfind("}") + 1])


def loudnorm_master():
    """Two-pass loudnorm to I=-13 TP=-1.5 LRA=6, with a true-peak guard.

    Linear two-pass loudnorm can overshoot the TP ceiling slightly, so the
    mastered file is re-measured; if its true peak is above -1.5 dBTP the
    pass is repeated with a stricter TP until it complies.
    """
    stats = _measure(RAW)
    for tp in (-1.5, -2.0, -2.6, -3.2):
        filt = (f"loudnorm=I=-13:TP={tp}:LRA=6:measured_I={stats['input_i']}"
                f":measured_TP={stats['input_tp']}:measured_LRA={stats['input_lra']}"
                f":measured_thresh={stats['input_thresh']}:offset={stats['target_offset']}:linear=true")
        r = subprocess.run(["ffmpeg", "-y", "-i", str(RAW), "-af", filt,
                            "-c:a", "pcm_s16le", "-ar", "48000", str(OUT)],
                           capture_output=True, text=True)
        if r.returncode != 0:  # fall back to single-pass dynamic loudnorm
            r = subprocess.run(["ffmpeg", "-y", "-i", str(RAW),
                                "-af", f"loudnorm=I=-13:TP={tp}:LRA=6",
                                "-c:a", "pcm_s16le", "-ar", "48000", str(OUT)],
                               capture_output=True, text=True)
        if r.returncode != 0:
            sys.stderr.write(r.stderr)
            raise SystemExit("ffmpeg loudnorm failed")
        out_stats = _measure(OUT)
        print(f"loudnorm TP={tp}: out I={out_stats['input_i']} LUFS "
              f"TP={out_stats['input_tp']} dBTP LRA={out_stats['input_lra']}")
        if float(out_stats["input_tp"]) <= -1.5:
            break
    RAW.unlink(missing_ok=True)
    print(f"measured raw input_i={stats['input_i']} -> mastered {OUT}")


def main():
    drone = build_drone()
    gl, gr = pan_gains(0.0)
    MIX[:, 0] += drone * gl
    MIX[:, 1] += drone * gr
    arrange()
    master_and_write()
    loudnorm_master()
    print(f"wrote {OUT} ({DUR:.1f}s, {SR} Hz stereo)")


if __name__ == "__main__":
    main()
