"""Ink slash wipe: post-pass overlay on a shot built by build_shot.py.

build_shot.py has no wipe primitive, so the "ink slash wipe" of the fx
column is added here, over the intact panel frames: a narrow dark ink
band with a red core sweeps diagonally across the frame over the first
`--sweep` seconds, leaving the art untouched everywhere else. Everything
is a deterministic function of frame index (no randomness at runtime).

The pass rewrites the mp4 (same codec settings as the builder) and
regenerates the 5 keyframes from the final frames so stills match video.

Usage:
  python -X utf8 ink_slash.py --in b09a.mp4 --out b09a_wipe.mp4 \
      --keyframes ../../../runs/ink/shots --prefix b09a \
      --sweep 0.46 --angle -22 --peak 0.72
"""
import argparse
import os
import subprocess

import cv2
import numpy as np


def eased(p):
    p = float(min(1.0, max(0.0, p)))
    return p * p * (3.0 - 2.0 * p)


def band_profile(h, w, angle_deg, sigma):
    """Return (u, cut) arrays: diagonal coordinate and torn-edge gain."""
    a = np.deg2rad(angle_deg)
    nx, ny = -np.sin(a), np.cos(a)
    yy, xx = np.mgrid[0:h, 0:w].astype(np.float32)
    u = (xx * nx + yy * ny) / float(w)
    u -= u.min()
    u /= max(u.max(), 1e-6)
    rng = np.random.default_rng(4242)
    raw = rng.random(96).astype(np.float32)
    cut = cv2.GaussianBlur(raw.reshape(1, -1), (0, 0), 3.0).ravel()
    cut = 0.62 + 0.38 * (cut - cut.min()) / max(cut.max() - cut.min(), 1e-6)
    cut = cv2.resize(cut.reshape(1, -1), (w, 1),
                     interpolation=cv2.INTER_CUBIC).ravel()
    return u, cut


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--in", dest="inp", required=True)
    ap.add_argument("--out", required=True)
    ap.add_argument("--keyframes", default="")
    ap.add_argument("--prefix", default="")
    ap.add_argument("--sweep", type=float, default=0.46)
    ap.add_argument("--angle", type=float, default=-22.0)
    ap.add_argument("--peak", type=float, default=0.72)
    ap.add_argument("--sigma", type=float, default=0.052)
    ap.add_argument("--red", type=float, default=0.42)
    ap.add_argument("--u0", type=float, default=-0.12)
    ap.add_argument("--u1", type=float, default=1.16)
    args = ap.parse_args()

    cap = cv2.VideoCapture(args.inp)
    w = int(cap.get(cv2.CAP_PROP_FRAME_WIDTH))
    h = int(cap.get(cv2.CAP_PROP_FRAME_HEIGHT))
    fps = cap.get(cv2.CAP_PROP_FPS) or 30.0
    n = int(cap.get(cv2.CAP_PROP_FRAME_COUNT))
    if w <= 0 or n <= 0:
        raise SystemExit("cannot read " + args.inp)
    u_map, cut = band_profile(h, w, args.angle, args.sigma)

    n_frames = n
    key_frames = {int(round(f * (n_frames - 1))): i + 1
                  for i, f in enumerate([0.08, 0.30, 0.50, 0.70, 0.92])}

    dec = subprocess.Popen(["ffmpeg", "-v", "error", "-i", args.inp,
                            "-f", "rawvideo", "-pix_fmt", "bgr24", "-"],
                           stdout=subprocess.PIPE)
    enc = subprocess.Popen(["ffmpeg", "-y", "-v", "error", "-f", "rawvideo",
                            "-pix_fmt", "bgr24", "-s", "%dx%d" % (w, h),
                            "-r", "%.6f" % fps, "-i", "-", "-an",
                            "-c:v", "libx264", "-preset", "medium",
                            "-crf", "16", "-pix_fmt", "yuv420p",
                            "-movflags", "+faststart", args.out],
                           stdin=subprocess.PIPE)
    ink = np.array([18.0, 20.0, 23.0], dtype=np.float32)
    red = np.array([48.0, 46.0, 168.0], dtype=np.float32)
    frame_bytes = w * h * 3
    i = 0
    while i < n_frames:
        buf = dec.stdout.read(frame_bytes)
        if len(buf) < frame_bytes:
            break
        fr = np.frombuffer(buf, dtype=np.uint8).reshape(h, w, 3).astype(np.float32)
        t = i / fps
        if t <= args.sweep:
            p = eased(t / args.sweep)
            u_c = args.u0 + (args.u1 - args.u0) * p
            du = u_map - u_c
            a_ink = args.peak * np.exp(-(du / args.sigma) ** 2) * cut[None, :]
            a_red = args.red * np.exp(-(du / (args.sigma * 0.28)) ** 2)
            fr = fr * (1.0 - a_ink[:, :, None]) + ink * a_ink[:, :, None]
            fr = fr * (1.0 - a_red[:, :, None]) + red * a_red[:, :, None]
        out_u8 = np.clip(fr, 0, 255).astype(np.uint8)
        if args.keyframes and i in key_frames:
            os.makedirs(args.keyframes, exist_ok=True)
            cv2.imwrite(os.path.join(args.keyframes,
                                     "%s_k%d.png" % (args.prefix,
                                                     key_frames[i])), out_u8)
        enc.stdin.write(out_u8.tobytes())
        i += 1
        if i % 30 == 0:
            print("frame %d/%d" % (i, n_frames), flush=True)
    enc.stdin.close()
    dec.stdout.close()
    dec.wait()
    rc = enc.wait()
    if rc != 0:
        raise SystemExit("encode failed rc=%d" % rc)
    print("wrote", args.out, "frames", i)


if __name__ == "__main__":
    main()
