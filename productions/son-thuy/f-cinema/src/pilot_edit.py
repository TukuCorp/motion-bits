"""Join the pilot: takes -> film/pilot.mp4 (1080p24 with sound). Shots are listed in frames of 24 fps; sound cues sit on moments inside a shot."""
import json, subprocess
from pathlib import Path
import numpy as np
F = Path(__file__).resolve().parents[1]; T = F / "takes"; O = F / "film"; O.mkdir(exist_ok=True)
SFX = F.parents[1] / "tuong-gioi-storyboard/v11/audio/sfx"; SCORE = F.parent / "e-ink/audio/score-1.mp3"
SR, W, H, FPS = 48000, 1920, 1080, 24
# id, take, first frame, frames, take-sound gain dB, shakes [(frame in shot, pixels)]
SHOTS = json.loads((F / "src/pilot_shots.json").read_text(encoding="utf-8"))
GHOST = {"c13"}  # the painter left a second Thuy Tinh in the mist: cover it with the sea just left of it

def frames(take, a, n):
    raw = subprocess.run(["ffmpeg", "-v", "error", "-i", str(T / f"{take}.mp4"), "-vf", f"fps={FPS},trim=start_frame={a}:end_frame={a+n},setpts=PTS-STARTPTS,scale={W}:{H}", "-f", "rawvideo", "-pix_fmt", "rgb24", "-"], capture_output=True, check=True).stdout
    x = np.frombuffer(raw, np.uint8).reshape(-1, H, W, 3)
    assert len(x) == n, f"{take}: wanted {n} frames from {a}, got {len(x)}"
    return x
def ghost(x):  # row by row, blend from the mist left of the figure to the mist right of it
    x = x.copy(); x0, x1, y0, y1 = 170, 545, 330, 612; k = 40
    def side(a, b):
        c = x[y0:y1, a:b].astype(float).mean(1); p = np.pad(c, ((12, 12), (0, 0)), "edge"); q = np.cumsum(np.vstack([np.zeros((1, 3)), p]), 0); return (q[25:] - q[:-25]) / 25
    L = side(130, 170); R = np.minimum(side(528, 548), L + 14);  # foam reaches the right edge late in the shot: do not smear it
    u = np.linspace(0, 1, x1 - x0)[None, :, None]; u = u * u * (3 - 2 * u)
    fog = L[:, None] * (1 - u) + R[:, None] * u
    m = np.ones((y1 - y0, x1 - x0)); r = np.linspace(0, 1, k); m[:k] *= r[:, None]; m[-24:] *= np.linspace(1, 0, 24)[:, None]; m[:, :k] *= r[None]; m[:, -20:] *= np.linspace(1, 0, 20)[None]
    m = m[..., None]; x[y0:y1, x0:x1] = (x[y0:y1, x0:x1] * (1 - m) + fog * m).astype(np.uint8); return x
def shake(x, amp, f):
    d = amp * (1 - f / 9) ** 2; z = 1 + 2.4 * amp / W
    dx, dy = int(d * (1, -0.8, 0.6, -1)[f % 4]), int(d * (-0.9, 1, -0.6, 0.7)[f % 4])
    w, h = int(W / z), int(H / z); l, t = (W - w) // 2 + dx, (H - h) // 2 + dy; l, t = max(0, min(W - w, l)), max(0, min(H - h, t))
    yi = (np.arange(H) * h / H + t).astype(int); xi = (np.arange(W) * w / W + l).astype(int); return x[yi][:, xi]

total = sum(s["n"] for s in SHOTS); DUR = total / FPS; at0 = {}; n = 0
enc = subprocess.Popen(["ffmpeg", "-y", "-v", "error", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}", "-r", str(FPS), "-i", "-", "-c:v", "libx264", "-crf", "16", "-preset", "medium", "-pix_fmt", "yuv420p", str(O / "pilot_picture.mp4")], stdin=subprocess.PIPE)
for s in SHOTS:
    at0[s["id"]] = n / FPS; x = frames(s["take"], s["a"], s["n"])
    for i, fr in enumerate(x):
        if s["id"] in GHOST: fr = ghost(fr)
        for f0, amp in s.get("shake", []):
            if 0 <= i - f0 < 9: fr = shake(fr, amp, i - f0)
        enc.stdin.write(fr.tobytes())
    n += s["n"]
enc.stdin.close(); assert enc.wait() == 0

N = int(DUR * SR); mix = np.zeros((N, 2)); db = lambda g: 10 ** (g / 20)
def load(p, ss=0, t=None):
    return np.frombuffer(subprocess.run(["ffmpeg", "-v", "error", "-ss", str(ss), *(["-t", str(t)] if t else []), "-i", str(p), "-ac", "2", "-ar", str(SR), "-f", "f32le", "-"], capture_output=True, check=True).stdout, np.float32).reshape(-1, 2).astype(float).copy()
def put(x, t, g=0.0, fi=0.005, fo=0.03):
    a, b = min(int(fi * SR), len(x)), min(int(fo * SR), len(x)); x[:a] *= np.linspace(0, 1, a)[:, None]; x[-b:] *= np.linspace(1, 0, b)[:, None]
    i = int(t * SR)
    if i < 0: x, i = x[-i:], 0
    x = x[: max(0, N - i)]; mix[i:i + len(x)] += x * db(g)
def muffle(x, k=60):  # moving average: a cheap low-pass for the frozen moment
    c = np.cumsum(np.vstack([np.zeros((k, 2)), x]), 0); return (c[k:] - c[:-k]) / k
at = lambda i, t: at0[i] + t
hit, blast = at("c34", SHOTS[[s["id"] for s in SHOTS].index("c34")]["hit"]), at0["c33"]
# score: its big slam (31.5 s in the track) lands on the blast; it drops under water while time is frozen
sc = load(SCORE, 31.5 - blast, DUR + 0.2) * db(-3); a, b = int(at0["c34"] * SR), int(blast * SR); low = muffle(muffle(sc)); env = np.zeros(len(sc)); r = int(0.05 * SR); env[a:b] = 1; env = np.convolve(env, np.ones(r) / r, "same")[:, None]
put(sc * (1 - env) + low * env * 0.6, 0, 0, 0.05, 0.02)
for s in SHOTS: put(load(T / f"{s['take']}.mp4", s["a"] / FPS, s["n"] / FPS + 0.05), at0[s["id"]], s.get("g", -4), 0.03, 0.05)
def fx(name, t, g, ss=0, d=None): put(load(SFX / f"{name}.wav", ss, d), t, g)
fx("thunder", at("c11", 0), -9); fx("stomp", at("c12", 0.36), -1); fx("boom", at("c12", 0.38), -4); fx("boom", at("c13", 0.05), -7); fx("suckback", at("c21", 0) - 1.0, -9, 0.8, 1.0)
for i in range(4): fx("stomp", at("c21", 0.08 + 0.25 * i), -5 + i * 0.7)
fx("whoosh", at("c22", 0), -6); fx("stomp", at("c22", 0.55), -3); fx("hit", at("c22", 0.62), -5); fx("boom", at("c23", 0), -5); fx("whoosh", at("c23", 0.2), -6)
fx("whoosh", at("c31", 0.1), -4, 0, 0.6); fx("suckback", at0["c34"] - 0.5, -8, 1.2, 0.7); fx("hit", hit, 2); fx("stomp", hit, 1); fx("gong", hit, -4)
fx("boom", blast, 1); fx("hit", blast, 0); fx("stomp", blast, -1); fx("thunder", blast + 0.25, -8)
fx("whoosh", at("c41", 0), -6); fx("boom", at("c43", 0.05), -3); fx("thunder", at("c43", 0.3), -6); fx("stomp", DUR - 0.25, -4)
put(np.zeros((1, 2)), 0)
wav = O / "pilot_raw.wav"; x = mix / max(1, np.abs(mix).max() / 0.98)
subprocess.run(["ffmpeg", "-y", "-v", "error", "-f", "f32le", "-ar", str(SR), "-ac", "2", "-i", "-", str(wav)], input=x.astype(np.float32).tobytes(), check=True)
def lufs(p, af=""):
    m = subprocess.run(["ffmpeg", "-hide_banner", "-i", str(p), "-af", af + "ebur128=peak=true", "-f", "null", "-"], capture_output=True, text=True, encoding="utf-8").stderr.split("Summary:")[1]
    return float(m.split("I:")[1].split("LUFS")[0]), float(m.split("Peak:")[1].split("dBFS")[0])
g = -14 - lufs(wav)[0]
for _ in range(3): af = f"volume={g:.2f}dB,alimiter=limit=0.80:level=false:attack=3:release=80,"; g += -14 - lufs(wav, af)[0]
out = O / "pilot.mp4"
subprocess.run(["ffmpeg", "-y", "-v", "error", "-i", str(O / "pilot_picture.mp4"), "-i", str(wav), "-af", f"volume={g:.2f}dB,alimiter=limit=0.80:level=false:attack=3:release=80,aresample=48000", "-map", "0:v", "-map", "1:a", "-c:v", "copy", "-c:a", "aac", "-b:a", "256k", "-movflags", "+faststart", str(out)], check=True)
wav.unlink(); (O / "pilot_picture.mp4").unlink()
print("LUFS/peak", lufs(out), "dur", round(DUR, 2), "hit", round(hit, 2), "blast", round(blast, 2), {k: round(v, 2) for k, v in at0.items()})
