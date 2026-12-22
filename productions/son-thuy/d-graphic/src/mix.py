"""Sound for the cut: score placed in three pieces, each clip's own sound, and effects on the contact frames -> film/final.mp4."""
import json, subprocess, sys
from pathlib import Path
import numpy as np
D = Path(__file__).resolve().parent.parent; SFX = D.parents[1] / "tuong-gioi-storyboard/v11/audio/sfx"; SR = 48000
C = json.load(open(D / "film/cuts.json")); N = int((C["dur"] + 0.01) * SR); mix = np.zeros((N, 2))
db = lambda g: 10 ** (g / 20)
def load(p, ss=0, t=None):
    return np.frombuffer(subprocess.run(["ffmpeg", "-loglevel", "error", "-ss", str(ss), *(["-t", str(t)] if t else []), "-i", str(p), "-ac", "2", "-ar", str(SR), "-f", "f32le", "-"], capture_output=True, check=True).stdout, np.float32).reshape(-1, 2).astype(float).copy()
def put(x, at, g=0.0, fi=0.005, fo=0.03):
    a, b = int(fi * SR), int(fo * SR); x[:a] *= np.linspace(0, 1, a)[:, None]; x[-b:] *= np.linspace(1, 0, b)[:, None]
    i = int(at * SR); 
    if i < 0: x, i = x[-i:], 0
    x = x[: N - i]; mix[i:i + len(x)] += x * db(g)
def at(clip, t):  # film time of a moment inside a clip
    for c in C["cuts"]:
        if c["clip"] == clip and c["in"] - 1e-6 <= t <= c["in"] + c["len"] + 0.05: return c["at"] + t - c["in"]
    raise SystemExit(f"{clip} {t} is not in the cut")
# Score: film time, score in, score out, fade out
M = D / "audio/score-1.wav"
stomp, palm, clash = at("a1", 6.17), at("b1", 4.3), at("g1", 1.59)
hit = 6.42; s0 = hit - stomp
put(load(M, s0, palm + 0.05), 0.0, -3, 0.3, 0.12)
back = at("b1", 5.85); put(load(M, 17.15 - (back - palm - 0.05), back - palm - 0.05), palm + 0.05, -1, 0.1, 0.01)
put(load(M, 17.15, clash - back + 0.5), back, -3, 0.004, 0.45)
sit = at("h1", 2.2); land = at("d1", 2.62); put(load(M, 38.0 - (sit - land), C["dur"] - land), land, -3, 0.25, 0.6)
# The clips' own sound
G = {"e1": 14, "a1": 9, "b1": 5, "c1": 4, "f1": 9, "g1": 1, "d1": 2, "h1": 10}
for c in C["cuts"]: put(load(D / f"takes/{c['clip']}.mp4", c["in"], min(c["len"], 1.17) if c["clip"] == "h1" and c["in"] > 1 else c["len"]), c["at"], G[c["clip"]], 0.03, 0.05)
# Effects
def fx(name, t, g, ss=0, d=None): put(load(SFX / f"{name}.wav", ss, d), t, g)
fx("stomp", stomp, 0); fx("boom", stomp, -7)
fx("hit", at("a1", 9.2), -3); fx("whoosh", at("a1", 8.75), -10, 0, 0.6)
for t, g in ((1.12, -9), (1.75, -8), (2.5, -4), (6.5, -4)): fx("hit", at("b1", t), g); fx("clap", at("b1", t), g - 4)
fx("whoosh", at("b1", 3.4), -6, 0, 0.5); fx("stomp", palm, -5); fx("whoosh", at("b1", 7.45), -8, 0, 0.6); fx("whoosh", at("b1", 7.95), -7, 0, 0.6); fx("stomp", at("b1", 9.05), -3)
fx("riser", at("c1", 3.1) - 2.6, -9, 3.7, 2.6); st = at("c1", 4.22); fx("stomp", st, 0); fx("boom", st, -5)
for i in range(6): fx("stomp", st + 0.1 + 0.13 * i, -5 - (i % 2) * 2)
for i in range(6): fx("stomp", at("f1", 0.2 + 0.36 * i), -9)
fx("suckback", clash - 2.1, -8); fx("hit", clash, 0); fx("boom", clash, 0); fx("gong", clash, -5)
fx("thunder", at("d1", 0.95), -3); fx("boom", at("d1", 1.75), -6); fx("stomp", land, -2); fx("stomp", sit, -2)
wav = D / "film/mix_raw.wav"; x = mix / max(1, np.abs(mix).max() / 0.98)
subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-f", "f32le", "-ar", str(SR), "-ac", "2", "-i", "-", str(wav)], input=x.astype(np.float32).tobytes(), check=True)
m = subprocess.run(["ffmpeg", "-hide_banner", "-i", str(wav), "-af", "ebur128", "-f", "null", "-"], capture_output=True, text=True).stderr
I = float(m.split("Integrated loudness:")[1].split("I:")[1].split("LUFS")[0]); g = -14 - I
subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-i", str(D / "film/picture.mp4"), "-i", str(wav), "-af", f"volume={g + 0.6}dB,alimiter=limit=0.84:level=false:attack=3:release=80,aresample=48000", "-map", "0:v", "-map", "1:a", "-c:v", "copy", "-c:a", "aac", "-b:a", "256k", "-movflags", "+faststart", str(D / "film/final.mp4")], check=True)
print("raw LUFS", I, "stomp", round(stomp, 2), "palm", round(palm, 2), "back", round(back, 2), "clash", round(clash, 2), "land", round(land, 2), "sit", round(sit, 2))
