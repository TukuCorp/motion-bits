"""Sound for film E: score cut on its 2 s bars so its slams land on the picture, the takes' own rain and water, and effects on the contact frames -> film/final.mp4"""
import json, subprocess
from pathlib import Path
import numpy as np
E = Path(__file__).resolve().parents[1]; SFX = E.parents[1] / "tuong-gioi-storyboard/v11/audio/sfx"; SR = 48000
C = json.load(open(E / "film/cuts.json")); DUR = C["dur"]; N = int(DUR * SR); mix = np.zeros((N, 2)); db = lambda g: 10 ** (g / 20)
def load(p, ss=0, t=None):
    return np.frombuffer(subprocess.run(["ffmpeg", "-v", "error", "-ss", str(ss), *(["-t", str(t)] if t else []), "-i", str(p), "-ac", "2", "-ar", str(SR), "-f", "f32le", "-"], capture_output=True, check=True).stdout, np.float32).reshape(-1, 2).astype(float).copy()
def put(x, t, g=0.0, fi=0.005, fo=0.03):
    a, b = min(int(fi * SR), len(x)), min(int(fo * SR), len(x)); x[:a] *= np.linspace(0, 1, a)[:, None]; x[-b:] *= np.linspace(1, 0, b)[:, None]
    i = int(t * SR)
    if i < 0: x, i = x[-i:], 0
    x = x[: max(0, N - i)]; mix[i:i + len(x)] += x * db(g)
def at(clip, t):  # film time of a moment inside a take
    for c in C["cuts"]:
        if c["clip"] == clip and c["in"] - 1e-6 <= t <= c["in"] + c["len"] + 0.05: return c["at"] + t - c["in"]
    raise SystemExit(f"{clip} {t} is not in the cut")
smash, blast, catch, splash = at("s09", 2.7), at("s14", 2.25), at("s15", 1.67), at("s18", 3.2)
M = E / "audio" / ("score-1.wav" if (E / "audio/score-1.wav").exists() else "score-1.mp3")
# The score is 120 BPM: every piece is shifted by whole 2 s bars and joined on a bar line, so the beat never trips.
s0 = 31.5 - smash; LAND = [(31.5, smash), (56.0, 54.0 - s0), (77.0, 71.0 - s0)]; assert abs(54.0 - s0 - catch) < 0.05
joins = [0, 44.0 - s0, 58.0 - s0, DUR]
for (s, f), a, b in zip(LAND, joins, joins[1:]):
    a0 = max(0, a - 0.06); x0 = s - f + a0
    if x0 < 0: a0 -= x0; x0 = 0
    put(load(M, x0, b - a0 + 0.06), a0, 0, 0.12 if a else 0.3, 0.12 if b < DUR else 0.8)
QUIET = {"s12": -12, "s14": -5, "s01": -1, "s19": -8, "s15": 1}
for c in C["cuts"]: put(load(E / f"takes/{c['clip']}.mp4", c["in"], c["len"] + 0.08), c["at"], QUIET.get(c["clip"], -3), 0.04, 0.08)
def fx(name, t, g, ss=0, d=None): put(load(SFX / f"{name}.wav", ss, d), t, g)
fx("thunder", at("s01", 3.4), -8); fx("stomp", at("s02", 2.6), -6)
fx("riser", at("s03", 2.5) - 2.2, -14, 4.1, 2.2); fx("boom", at("s03", 2.6), -6); fx("thunder", at("s03", 2.9), -9)
fx("boom", at("s04", 2.3), -9)
fx("whoosh", at("s05", 1.05), -9, 0, 0.6); fx("stomp", at("s05", 1.33), -3); fx("boom", at("s05", 1.4), -8); fx("hit", at("s05", 3.33), -4); fx("boom", at("s05", 3.33), -5)
fx("stomp", at("s07", 1.9), -4); fx("boom", at("s07", 2.0), -5); fx("whoosh", at("s08", 0.3), -6)
fx("suckback", smash - 2.0, -11); fx("hit", smash, -2); fx("boom", smash, -2)
for i, t in enumerate((1.15, 1.5, 1.95)): fx("stomp", at("s10", t), -5 + i)
fx("boom", at("s10", 1.2), -7); fx("boom", at("s11", 1.1), -5); fx("stomp", at("s11", 1.6), -6)
fx("whoosh", at("s12", 1.2), -7, 0, 0.7); fx("thunder", at("s12", 2.5), -9)
fx("hit", at("s13a", 1.4), -5); fx("whoosh", at("s13a", 1.1), -8, 0, 0.6); fx("whoosh", at("s13a", 2.5), -8, 0, 0.6)
fx("hit", at("s13b", 0.17), -4); fx("hit", at("s13b", 1.1), -4); fx("whoosh", at("s13b", 2.3), -9, 0, 0.6)
fx("hit", at("s14", 1.0), -2); fx("stomp", at("s14", 1.0), -3); fx("boom", blast, 0); fx("gong", blast, -8); fx("hit", blast, -2)
fx("whoosh", at("s15", 1.2), -6, 0, 0.6); fx("hit", catch, -3); fx("stomp", catch, -3); fx("clap", at("s16", 0.75), -4); fx("hit", at("s16", 0.75), -4)
fx("stomp", at("s17", 1.0), -3); fx("boom", at("s17", 1.15), -5); fx("suckback", at("s17", 3.3) - 1.8, -12); fx("hit", at("s17", 3.3), -1); fx("boom", at("s17", 3.3), 0); fx("gong", at("s17", 3.3), -9)
fx("boom", splash, -2); fx("stomp", splash, -4)
wav = E / "film/mix_raw.wav"; x = mix / max(1, np.abs(mix).max() / 0.98)
subprocess.run(["ffmpeg", "-y", "-v", "error", "-f", "f32le", "-ar", str(SR), "-ac", "2", "-i", "-", str(wav)], input=x.astype(np.float32).tobytes(), check=True)
def lufs(p, af=""):
    m = subprocess.run(["ffmpeg", "-hide_banner", "-i", str(p), "-af", af + "ebur128=peak=true", "-f", "null", "-"], capture_output=True, text=True, encoding="utf-8").stderr.split("Summary:")[1]
    return float(m.split("I:")[1].split("LUFS")[0]), float(m.split("Peak:")[1].split("dBFS")[0])
g = -14 - lufs(wav)[0]
for _ in range(3):  # the limiter eats some level, so aim again until it reads -14
    af = f"volume={g:.2f}dB,alimiter=limit=0.80:level=false:attack=3:release=80,"; I, P = lufs(wav, af); g += -14 - I
subprocess.run(["ffmpeg", "-y", "-v", "error", "-i", str(E / "film/picture.mp4"), "-i", str(wav), "-af", f"volume={g:.2f}dB,alimiter=limit=0.80:level=false:attack=3:release=80,aresample=48000", "-map", "0:v", "-map", "1:a", "-c:v", "copy", "-c:a", "aac", "-b:a", "256k", "-movflags", "+faststart", str(E / "film/final.mp4")], check=True)
print("final LUFS/peak", lufs(E / "film/final.mp4"), {k: round(v, 2) for k, v in dict(smash=smash, blast=blast, catch=catch, splash=splash, dur=DUR).items()}, "score offsets", [round(s - f, 2) for s, f in LAND])
