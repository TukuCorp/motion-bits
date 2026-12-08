"""Post helper for tgink-s02 shots the builder camera cannot express.
Modes:
  spiral (b05): progressive rotation+push about the vortex centre, plus a
    coin/joss-paper particle stream travelling the painted stream spine.
  whip (b07): fast horizontal pan (overscan scale) with directional motion
    smear and a small settle jitter at the snap.
Reads the builder mp4 frame by frame, writes a new mp4 + 5 keyframes.
Panel pixels only, transformed; coins/papers are overlay particles.
"""
import argparse, os, subprocess
import cv2, numpy as np

W, H = 1920, 1080
KEY_FRACS = [0.08, 0.30, 0.50, 0.70, 0.92]

def ss(a, b, x):
    if b <= a: return 1.0 if x >= b else 0.0
    t = min(1.0, max(0.0, (x - a) / (b - a)))
    return t * t * (3.0 - 2.0 * t)

def ease(t): return t * t * (3.0 - 2.0 * t)

# --- b05 builder camera (must match b05.config.json) ---
def b05_cam(frac):
    p = ease(frac)
    zoom = 1.08 + (1.28 - 1.08) * p
    cx, cy = 0.50 - 0.04 * p, 0.49 - 0.07 * p
    return zoom, cx, cy

def panel_to_src(px, py, frac):
    z, cx, cy = b05_cam(frac)
    return ((px - cx) * z + 0.5) * W, ((py - cy) * z + 0.5) * H

STREAM = [(0.185,0.30),(0.24,0.40),(0.30,0.55),(0.38,0.72),(0.48,0.86),(0.62,0.95),(0.80,1.00)]
def stream_point(s, frac):
    # s in [0,1] along polyline segments (uniform per segment, fine for particles)
    seg = s * (len(STREAM) - 1)
    i = min(int(seg), len(STREAM) - 2); t = seg - i
    (x0,y0),(x1,y1) = STREAM[i], STREAM[i+1]
    x, y = x0 + (x1-x0)*t, y0 + (y1-y0)*t
    dx, dy = x1-x0, y1-y0
    n = max((dx*dx+dy*dy) ** 0.5, 1e-6)
    return x, y, -dy/n, dx/n  # point + perpendicular

rng = np.random.default_rng(505)
COINS = []
for _ in range(54):
    COINS.append({
        "s0": float(rng.uniform(0, 1)), "lat": float(rng.uniform(-0.045, 0.045)),
        "size": float(rng.uniform(9, 24)), "speed": float(rng.uniform(0.8, 1.25)),
        "paper": bool(rng.uniform() < 0.28), "phase": float(rng.uniform(0, 6.28)),
        "spin": float(rng.uniform(-1.5, 1.5)),
    })

def draw_stream(frame, frac):
    col = np.zeros_like(frame); mask = np.zeros((H, W), np.uint8)
    for c in COINS:
        s = (c["s0"] + frac * 1.15 * c["speed"]) % 1.0
        x, y, nx, ny = stream_point(s, frac)
        x += nx * c["lat"]; y += ny * c["lat"]
        cxp, cyp = panel_to_src(x, y, frac)
        if not (-30 < cxp < W + 30 and -30 < cyp < H + 30): continue
        size = c["size"] * (0.75 + 0.55 * s)  # grow downstream
        ang = np.degrees(np.arctan2(ny, nx)) + c["phase"] * 20 + frac * 160 * c["spin"]
        if c["paper"]:
            ax = (int(size * 1.15), max(2, int(size * 0.6)))
            cv2.ellipse(col, (int(cxp), int(cyp)), ax, float(ang), 0, 360, (198,205,212), -1)
            cv2.ellipse(mask, (int(cxp), int(cyp)), ax, float(ang), 0, 360, 255, -1)
        else:
            tumble = abs(np.sin(c["phase"] + frac * 9.0 * c["spin"])) * 0.75 + 0.25
            ax = (int(size), max(2, int(size * 0.72 * tumble)))
            cv2.ellipse(col, (int(cxp), int(cyp)), ax, float(ang), 0, 360, (48,142,182), -1)
            cv2.ellipse(mask, (int(cxp), int(cyp)), ax, float(ang), 0, 360, 255, -1)
            ax2 = (max(1, int(ax[0]*0.62)), max(1, int(ax[1]*0.62)))
            cv2.ellipse(col, (int(cxp), int(cyp)), ax2, float(ang), 0, 360, (88,178,214), -1)
    col = cv2.GaussianBlur(col, (3,3), 0); mask = cv2.GaussianBlur(mask, (3,3), 0)
    a = (mask.astype(np.float32) / 255.0 * 0.75)[:, :, None]
    return (col.astype(np.float32) * a + frame.astype(np.float32) * (1 - a)).astype(np.uint8)

def spiral_warp(frame, frac):
    frame = draw_stream(frame, frac)
    # Pivot midway between vortex and Linh (panel 0.42,0.38) so both stay in
    # frame while the shot spirals. End scale 1.37 covers the corners at
    # 12 degrees (needs cos+sin*16/9 = 1.35); r1 at 20deg about the vortex
    # streaked the corners and swung Linh out of frame.
    px, py = panel_to_src(0.42, 0.38, frac)
    e = ease(frac)
    M = cv2.getRotationMatrix2D((float(px), float(py)), -12.0 * e, 1.05 + 0.32 * e)
    return cv2.warpAffine(frame, M, (W, H), flags=cv2.INTER_LINEAR, borderMode=cv2.BORDER_REPLICATE)

def whip_pan(frac):
    return -240.0 * ss(0.06, 0.34, frac) + 22.0 * ss(0.34, 0.50, frac)

def whip_warp(frame, frac):
    pan = whip_pan(frac)
    jitter = 3.5 * np.sin((frac - 0.5) * 90.0) * np.exp(-(frac - 0.5) * 10.0) if frac > 0.5 else 0.0
    vel = abs(whip_pan(min(1.0, frac + 1/119.0)) - pan)
    if vel > 2.0:
        k = int(min(31, max(3, vel * 2.2)))
        if k % 2 == 0: k += 1
        blurred = cv2.blur(frame, (k, 1))
        wgt = min(0.5, vel * 0.10)
        frame = (blurred.astype(np.float32) * wgt + frame.astype(np.float32) * (1 - wgt)).astype(np.uint8)
    scale = 1.16 + 0.20 * ss(0.06, 0.34, frac)
    M = cv2.getRotationMatrix2D((W/2, H/2), 0.0, float(scale))
    M[0, 2] += pan + jitter
    return cv2.warpAffine(frame, M, (W, H), flags=cv2.INTER_LINEAR, borderMode=cv2.BORDER_REPLICATE)

def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--mode", required=True, choices=["spiral", "whip"])
    ap.add_argument("--inp", required=True); ap.add_argument("--out", required=True)
    ap.add_argument("--keyframes", default=""); ap.add_argument("--prefix", required=True)
    a = ap.parse_args()
    cap = cv2.VideoCapture(a.inp)
    n = int(cap.get(cv2.CAP_PROP_FRAME_COUNT)); fps = cap.get(cv2.CAP_PROP_FPS) or 30
    print("input frames", n, "fps", fps)
    key_idx = {int(round(f * (n - 1))): i + 1 for i, f in enumerate(KEY_FRACS)}
    cmd = ["ffmpeg", "-y", "-v", "error", "-f", "rawvideo", "-pix_fmt", "bgr24", "-s", f"{W}x{H}",
           "-r", "30", "-i", "-", "-an", "-c:v", "libx264", "-preset", "medium", "-crf", "16",
           "-pix_fmt", "yuv420p", "-movflags", "+faststart", a.out]
    proc = subprocess.Popen(cmd, stdin=subprocess.PIPE)
    fn = spiral_warp if a.mode == "spiral" else whip_warp
    i = 0
    while True:
        ok, frame = cap.read()
        if not ok: break
        frac = i / max(n - 1, 1)
        out = fn(frame, frac)
        if a.keyframes and i in key_idx:
            kp = os.path.join(a.keyframes, f"{a.prefix}_k{key_idx[i]}.png")
            cv2.imwrite(kp, out); print("keyframe", kp)
        proc.stdin.write(out.tobytes()); i += 1
    cap.release(); proc.stdin.close(); rc = proc.wait()
    print("wrote", a.out, "frames", i, "rc", rc)
    if rc != 0: raise SystemExit("ffmpeg failed")

if __name__ == "__main__":
    main()
