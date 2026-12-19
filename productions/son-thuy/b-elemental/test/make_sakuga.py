"""Render the free motion test from 7 chained full-scene Nano Banana key drawings.

Code does only timing (ones, twos, threes), holds, small push-ins and impact shake,
all inside an overscan crop so no black edge ever shows. No painted elements are
drawn here; every pixel of action comes from the key drawings.
"""
import argparse
import math
from pathlib import Path
from PIL import Image

W, H, FPS, N = 1920, 1080, 24, 102  # 4.25 s (v3: trimmed opening/closing holds)

# start, end(excl), key number, zoom (start,end), pan x (start,end), pan y (start,end), shake amp, shake hz
PHASES = [
    (0, 12, 1, 1.020, 1.050, 0, 12, 0, 0, 0.0, 0.0),       # 1 contact/block, 12f (0.5 s) slow push-in to the clash
    (12, 24, 2, 1.045, 1.090, -6, -10, 2, 6, 1.4, 7.0),    # 2 wind-up grip, push-in + tension tremble on threes
    (24, 34, 3, 1.055, 1.095, 14, -8, -4, -10, 2.4, 6.5),  # 3 launch, push-in
    (34, 40, 4, 1.050, 1.075, 36, -52, 0, 10, 7.5, 9.0),   # 4 painted smear, 6 frames on ones, fast whip-pan left
    (40, 43, 5, 1.200, 1.120, -4, 14, 0, 4, 30.0, 5.0),    # 5 impact frame, 3 frames on ones, hard zoom-punch + shake
    (43, 67, 6, 1.100, 1.026, 12, -14, 4, 0, 17.0, 4.2),   # 6 aftermath, 24f pull-out, shake decays over 10 frames
    (67, 87, 7, 1.020, 1.080, -6, 36, 2, 20, 0.0, 0.0),    # 7 recovery, 20f push-in toward the ice hand at right
    (87, 102, 7, 1.080, 1.100, 36, 42, 20, 24, 0.0, 0.0),  # 7 settle hold, 15f very slow drift (0.625 s)
]


def lerp(a, b, t):
    return a + (b - a) * t


def ease(t):
    return t * t * (3 - 2 * t)


def camera(f):
    for seg in PHASES:
        s, e, key, z0, z1, px0, px1, py0, py1, shake, hz = seg
        if s <= f < e:
            t = (f - s) / max(1, e - s)
            te = ease(t) if key in (1, 6, 7) else t
            zoom = lerp(z0, z1, te)
            px = lerp(px0, px1, te)
            py = lerp(py0, py1, te)
            if shake > 0:
                local = f - s
                amp = shake
                if key == 6:
                    amp = shake * max(0.0, 1.0 - local / 10.0)
                elif key == 5:
                    amp = shake * max(0.55, 1.0 - local * 0.16)
                px += math.sin(f * 2 * math.pi * hz / FPS * 0.37 + 0.5) * amp
                py += math.cos(f * 2 * math.pi * hz / FPS * 0.41 + 1.1) * amp * 0.8
            return key, zoom, px, py
    return PHASES[-1][2], PHASES[-1][4], 0, 0


def render(keys, out_dir, frames_needed=None):
    out_dir.mkdir(parents=True, exist_ok=True)
    for old in out_dir.glob("f*.png"):
        old.unlink()
    for f in range(N if frames_needed is None else frames_needed):
        key, zoom, px, py = camera(f)
        src = keys[key]
        sw, sh = src.size
        vw, vh = W / zoom, H / zoom
        cx = sw / 2 + px
        cy = sh / 2 + py
        # clamp the crop inside the source frame: overscan guarantees no black edge
        cx = max(vw / 2, min(sw - vw / 2, cx))
        cy = max(vh / 2, min(sh - vh / 2, cy))
        box = (cx - vw / 2, cy - vh / 2, cx + vw / 2, cy + vh / 2)
        frame = src.resize((W, H), Image.BICUBIC, box=box)
        frame.save(out_dir / f"f{f:03d}.png", compress_level=1)
    return N if frames_needed is None else frames_needed


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--keys-dir", default="test/keys")
    ap.add_argument("--frames-dir", default="_scratch/sakuga_frames")
    ap.add_argument("--still", type=int, default=None)
    ap.add_argument("--still-out", default="_scratch/test_still.png")
    a = ap.parse_args()
    root = Path(__file__).resolve().parent.parent
    kd = root / a.keys_dir
    keys = {}
    for i in range(1, 8):
        p = kd / f"{i:02d}.png"
        if not p.exists():
            raise SystemExit(f"missing key drawing {p}")
        keys[i] = Image.open(p).convert("RGB")
    if a.still is not None:
        out = root / "_scratch" / "sakuga_frames"
        # render only up to the requested frame
        for f in range(a.still + 1):
            key, zoom, px, py = camera(f)
            src = keys[key]
            sw, sh = src.size
            vw, vh = W / zoom, H / zoom
            cx = max(vw / 2, min(sw - vw / 2, sw / 2 + px))
            cy = max(vh / 2, min(sh - vh / 2, sh / 2 + py))
            frame = src.resize((W, H), Image.BICUBIC, box=(cx - vw / 2, cy - vh / 2, cx + vw / 2, cy + vh / 2))
            if f == a.still:
                frame.save(root / a.still_out)
        print("wrote", root / a.still_out)
        return
    n = render(keys, root / a.frames_dir)
    print(f"rendered {n} frames to {root / a.frames_dir}")


if __name__ == "__main__":
    main()
