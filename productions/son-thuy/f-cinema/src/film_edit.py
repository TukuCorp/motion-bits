"""Join takes into a cut with score and effects. python -X utf8 film_edit.py duel   reads cut_duel.json, writes film/duel.mp4 (1080p24)
cut file: {"score": {"file", "at": second in the track, "on": shot id, "db"}, "freeze": shot id or null, "shots": [...]}
shot: {"id", "take", "a": first frame, "n": frames, "g": take sound dB, "shake": [[frame, pixels]], "fx": [[name, second in shot, dB, start?, length?]]}
speed: "map": [[frame in shot, frame in take], ...] instead of "a" plays the take along these points (fast into a hit, slow on it); a take named V.. lies in takes3"""
import hashlib, json, subprocess, sys
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path
import cv2
import numpy as np
F = Path(__file__).resolve().parents[1]; O = F / "film"; O.mkdir(exist_ok=True)
SFX = F.parents[1] / "tuong-gioi-storyboard/v11/audio/sfx"
SR, W, H, FPS = 48000, 1920, 1080, 24
NAME = sys.argv[1]; CUT = json.loads((F / f"src/cut_{NAME}.json").read_text(encoding="utf-8")); SHOTS = CUT["shots"]

path = lambda take: F / ("takes3" if take[0] == "V" else "takes2") / f"{take}.mp4"
YY, XX = np.mgrid[0:H, 0:W].astype(np.float32)
def between(a, b, t):  # draws the picture at t (0..1) between two take frames, so any speed plays evenly
    dis = cv2.DISOpticalFlow_create(cv2.DISOPTICAL_FLOW_PRESET_MEDIUM)  # one per call: it is not safe to share between threads
    t = float(t); small = [cv2.cvtColor(cv2.resize(i, (W // 2, H // 2), interpolation=cv2.INTER_AREA), cv2.COLOR_RGB2GRAY) for i in (a, b)]
    move = lambda i, fl, k: cv2.remap(i, XX - fl[..., 0] * k, YY - fl[..., 1] * k, cv2.INTER_LINEAR, borderMode=cv2.BORDER_REPLICATE)
    fa, fb = (cv2.resize(dis.calc(*q, None), (W, H)) * 2 for q in (small, small[::-1]))
    return cv2.addWeighted(move(a, fa, t), 1 - t, move(b, fb, 1 - t), t, 0)
def frames(s):
    n = s["n"]; m = s.get("map") or [[0, s["a"]], [n, s["a"] + n]]
    want = np.interp(np.arange(n), [q[0] for q in m], [q[1] for q in m]); assert (np.diff(want) >= 0).all(), s["id"]
    want = [round(v) if abs(v - round(v)) < 0.13 else v for v in want]; first, last = int(want[0]), int(np.ceil(want[-1]))
    p = subprocess.Popen(["ffmpeg", "-v", "error", "-i", str(path(s["take"])), "-vf", f"fps={FPS},trim=start_frame={first}:end_frame={last+1},setpts=PTS-STARTPTS,scale={W}:{H}:flags=lanczos", "-f", "rawvideo", "-pix_fmt", "rgb24", "-"], stdout=subprocess.PIPE)
    k, left, prev = first, list(want), None
    while len(b := p.stdout.read(W * H * 3)) == W * H * 3:
        cur = np.frombuffer(b, np.uint8).reshape(H, W, 3)
        while left and left[0] <= k:
            v = left.pop(0); yield cur if v == k else between(prev, cur, v - (k - 1))
        k += 1; prev = cur
    p.wait(); assert not left, f"{s['id']}: take ends before frame {left[0]}"
def shake(x, amp, f):
    d = amp * (1 - f / 9) ** 2; z = 1 + 2.4 * amp / W
    dx, dy = int(d * (1, -0.8, 0.6, -1)[f % 4]), int(d * (-0.9, 1, -0.6, 0.7)[f % 4])
    w, h = int(W / z), int(H / z); l, t = max(0, min(W - w, (W - w) // 2 + dx)), max(0, min(H - h, (H - h) // 2 + dy))
    yi = (np.arange(H) * h / H + t).astype(int); xi = (np.arange(W) * w / W + l).astype(int); return x[yi][:, xi]

DUR = sum(s["n"] for s in SHOTS) / FPS; at0 = {}; n = 0; pic = O / f"{NAME}_picture.mp4"
PIECES = O / "pieces"; PIECES.mkdir(exist_ok=True)
def piece(s):  # one finished shot; kept, so a new edit only renders the shots that changed
    src = path(s["take"]); key = json.dumps([s["take"], src.stat().st_mtime, s["n"], s.get("map") or s["a"], s.get("shake", [])]); out = PIECES / f"{s['id']}-{hashlib.md5(key.encode()).hexdigest()[:10]}.mp4"
    if out.exists(): return out
    tmp = out.with_suffix(".part.mp4")
    enc = subprocess.Popen(["ffmpeg", "-y", "-v", "error", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}", "-r", str(FPS), "-i", "-", "-c:v", "libx264", "-crf", "16", "-preset", "fast", "-threads", "3", "-pix_fmt", "yuv420p", str(tmp)], stdin=subprocess.PIPE)
    for i, fr in enumerate(frames(s)):
        for f0, amp in s.get("shake", []):
            if 0 <= i - f0 < 9: fr = shake(fr, amp, i - f0)
        enc.stdin.write(fr.tobytes())
    enc.stdin.close(); assert enc.wait() == 0; tmp.replace(out); return out
for s in SHOTS: at0[s["id"]] = n / FPS; n += s["n"]
with ThreadPoolExecutor(2) as ex: done = list(ex.map(piece, SHOTS))
lst = O / f"{NAME}_list.txt"; lst.write_text("".join(f"file 'pieces/{d.name}'\n" for d in done), encoding="utf-8")
subprocess.run(["ffmpeg", "-y", "-v", "error", "-f", "concat", "-i", str(lst), "-c", "copy", str(pic)], check=True); lst.unlink()

N = int(DUR * SR); mix = np.zeros((N, 2)); db = lambda g: 10 ** (g / 20)
def load(p, ss=0, t=None, tempo=1):
    return np.frombuffer(subprocess.run(["ffmpeg", "-v", "error", "-ss", str(ss), *(["-t", str(t)] if t else []), "-i", str(p), *(["-af", f"atempo={max(0.5, tempo):.4f}"] if abs(tempo - 1) > 0.01 else []), "-ac", "2", "-ar", str(SR), "-f", "f32le", "-"], capture_output=True, check=True).stdout, np.float32).reshape(-1, 2).astype(float).copy()
def put(x, t, g=0.0, fi=0.005, fo=0.03):
    a, b = min(int(fi * SR), len(x)), min(int(fo * SR), len(x)); x[:a] *= np.linspace(0, 1, a)[:, None]; x[-b:] *= np.linspace(1, 0, b)[:, None]
    i = int(t * SR)
    if i < 0: x, i = x[-i:], 0
    x = x[: max(0, N - i)]; mix[i:i + len(x)] += x * db(g)
def muffle(x, k=60):  # moving average: a cheap low-pass for the frozen moment
    c = np.cumsum(np.vstack([np.zeros((k, 2)), x]), 0); return (c[k:] - c[:-k]) / k
sc = CUT["score"]; start = sc["at"] - at0[sc["on"]] - sc.get("off", 0); late = max(0, -start)  # "off": seconds into that shot; late: the picture opens before the music
m = load(F.parent / sc["file"], max(0, start), DUR + 0.2 - late) * db(sc["db"])
if CUT.get("freeze"):  # the score drops under water while time is frozen
    k = next(s for s in SHOTS if s["id"] == CUT["freeze"]); a = int(at0[k["id"]] * SR); b = a + int(k["n"] / FPS * SR); low = muffle(muffle(m)); r = int(0.05 * SR)
    env = np.zeros(len(m)); env[a:b] = 1; env = np.convolve(env, np.ones(r) / r, "same")[:, None]; m = m * (1 - env) + low * env * 0.6
put(m, late, 0, 0.05, 0.4)
for s in SHOTS:
    m = s.get("map") or [[0, s["a"]], [s["n"], s["a"] + s["n"]]]
    for (o0, a0), (o1, a1) in zip(m, m[1:]):  # the take's own sound follows the speed, piece by piece
        k = (a1 - a0) / (o1 - o0); put(load(path(s["take"]), a0 / FPS, (a1 - a0) / FPS, k), at0[s["id"]] + o0 / FPS, s.get("g", -4), 0.03, 0.05)
    for name, t, g, *cut in s.get("fx", []): put(load(SFX / f"{name}.wav", *cut), at0[s["id"]] + t, g)
wav = O / f"{NAME}_raw.wav"; x = mix / max(1, np.abs(mix).max() / 0.98)
subprocess.run(["ffmpeg", "-y", "-v", "error", "-f", "f32le", "-ar", str(SR), "-ac", "2", "-i", "-", str(wav)], input=x.astype(np.float32).tobytes(), check=True)
def lufs(p, af=""):
    q = subprocess.run(["ffmpeg", "-hide_banner", "-i", str(p), "-af", af + "ebur128=peak=true", "-f", "null", "-"], capture_output=True, text=True, encoding="utf-8").stderr.split("Summary:")[1]
    return float(q.split("I:")[1].split("LUFS")[0]), float(q.split("Peak:")[1].split("dBFS")[0])
LIM = "alimiter=limit=0.80:level=false:attack=3:release=80"; g = -14 - lufs(wav)[0]
for _ in range(3): g += -14 - lufs(wav, f"volume={g:.2f}dB,{LIM},")[0]
out = O / f"{NAME}.mp4"
subprocess.run(["ffmpeg", "-y", "-v", "error", "-i", str(pic), "-i", str(wav), "-af", f"volume={g:.2f}dB,{LIM},aresample=48000", "-map", "0:v", "-map", "1:a", "-c:v", "copy", "-c:a", "aac", "-b:a", "256k", "-movflags", "+faststart", str(out)], check=True)
wav.unlink(); pic.unlink()
print("LUFS/peak", lufs(out), "dur", round(DUR, 2), {k: round(v, 2) for k, v in at0.items()})
