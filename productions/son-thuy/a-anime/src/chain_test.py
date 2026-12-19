"""test/sakuga.mp4 — 5.0 s, 1920x1080, 24 fps motion test built from a chain of full-scene
Nano Banana 3 key drawings (one exchange, both fighters, same camera and light).

Code does ONLY: timing on threes / twos / ones, short holds, small stepped push-ins and
camera shake, all with overscan so no black edge can ever show. No cut-outs, no vector
effects, no code-made background: every pixel of action is painted by the model.

Keys (see test/chain/timing.json):
  k1 wind-up  | k2 launch | k3 model-drawn smear | k4 contact | k5 two-colour impact frame
  k6 aftermath | k7 recovery
"""
import argparse
import json
import subprocess
from pathlib import Path

from PIL import Image

ROOT = Path(__file__).resolve().parent.parent
W, H, FPS = 1920, 1080, 24

# local frame count, base file, step (camera update cadence), description
KEYS = [
    ("k1", "windup", 24, 3, "wind-up, tense push-in on threes (8 x 3 f)"),
    ("k2", "launch", 12, 2, "launch, faster push-in on twos, spear streaks in"),
    ("k3", "smear", 2, 1, "model-drawn smear frame on ones"),
    ("k4", "contact", 6, 1, "contact, hit shake on ones then short hold"),
    ("k5", "impact", 2, 1, "model-painted two-colour impact frame, two frames"),
    ("k6", "aftermath", 18, 3, "aftermath, push-in on threes with settling shake"),
    ("k7", "recovery", 56, 3, "recovery guard, slow push-in on threes then hold"),
]


def ease(t):
    t = max(0.0, min(1.0, t))
    return t * t * (3 - 2 * t)


def lerp(a, b, t):
    return a + (b - a) * t


def safe_camera(z, cx, cy, dx, dy):
    """Clamp zoom/focus so the sampled source rectangle stays inside the frame (overscan,
    no black edge) for any shake offset."""
    # needed zoom so that focus + half-window fits
    hx, hy = W / 2 + abs(dx), H / 2 + abs(dy)
    zx = 1 + 2 * (abs(cx - W / 2) + 0) / W  # placeholder; solved below
    # require |cx - W/2| * z <= W*z/2 - hx  ->  hx <= z * (W/2 - |cx-W/2|)
    zmin_x = hx / max(1.0, (W / 2 - abs(cx - W / 2)))
    zmin_y = hy / max(1.0, (H / 2 - abs(cy - H / 2)))
    z = max(z, zmin_x, zmin_y, 1.06)
    # nudge focus back if still at the edge
    cx = max(W / (2 * z) + abs(dx) / z, min(W - W / (2 * z) - abs(dx) / z, cx))
    cy = max(H / (2 * z) + abs(dy) / z, min(H - H / (2 * z) - abs(dy) / z, cy))
    return z, cx, cy, dx, dy


def camera(key_idx, local, length, step):
    """Stepped camera for a key: returns (zoom, focus_x, focus_y, shake_x, shake_y)."""
    s = local - (local % step)           # camera advances in threes / twos / ones
    t = s / max(1, length - 1)
    if key_idx == 0:      # k1 wind-up: slow tense push-in, tiny tremble on threes at the end
        z = lerp(1.06, 1.125, ease(t))
        cx, cy = lerp(940, 965, t), lerp(575, 565, t)
        dx = dy = 0.0
        if s >= length - 9:
            k = (s - (length - 9)) // 3
            dx, dy = (1.5 if k % 2 == 0 else -1.5), (-1.0 if k % 2 == 0 else 1.0)
    elif key_idx == 1:    # k2 launch: quicker push-in on twos, shake rising
        z = lerp(1.13, 1.195, ease(t))
        cx, cy = lerp(970, 1000, ease(t)), 565
        amp = 3.0 * t
        dx, dy = (amp if (s // 2) % 2 == 0 else -amp), (-amp * 0.7 if (s // 2) % 2 else amp * 0.7)
    elif key_idx == 2:    # k3 smear: punch zoom + hard lateral jolt on ones
        z = 1.20 + 0.025 * local
        cx, cy = 1010, 565
        dx, dy = (13.0 if local == 0 else -11.0), (-7.0 if local == 0 else 6.0)
    elif key_idx == 3:    # k4 contact: heavy decaying hit shake on ones
        seq = [(16, -11), (-13, 10), (10, -8), (-7, 6), (5, -3), (-3, 2)]
        dx, dy = seq[local]
        z = 1.26 + 0.006 * local
        cx, cy = 1025, 560
    elif key_idx == 4:    # k5 impact frame: bigger jolt on ones
        z = 1.30 + 0.015 * local
        cx, cy = 1020, 555
        dx, dy = ((10, -8) if local == 0 else (-9, 7))
    elif key_idx == 5:    # k6 aftermath: push-in on threes closing toward the fighters, settling shake
        z = lerp(1.10, 1.18, ease(t))
        cx, cy = lerp(955, 945, t), 565
        if s < 8:
            amp = 6.0 * (1 - s / 8.0)
            j = s // 2
            dx, dy = (amp if j % 2 == 0 else -amp), (-amp * 0.6 if j % 2 else amp * 0.6)
        else:
            dx = dy = 0.0
    else:                 # k7 recovery: slow push-in on threes for 10 steps, then clean hold
        h = min(s, 30) / 30.0
        z = lerp(1.10, 1.20, ease(h))
        cx, cy = lerp(912, 896, h), lerp(560, 565, h)
        dx = dy = 0.0
    return safe_camera(z, cx, cy, dx, dy)


def render_affine(img, cam):
    z, cx, cy, dx, dy = cam
    a = 1.0 / z
    c = cx - W / (2 * z) - dx / z
    f = cy - H / (2 * z) - dy / z
    return img.transform((W, H), Image.AFFINE, (a, 0, c, 0, a, f), resample=Image.Resampling.BICUBIC)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--contact", default="", help="optional override image for k4 contact (e.g. look/hero-1.png)")
    ap.add_argument("--out", default=str(ROOT / "test" / "sakuga.mp4"))
    ap.add_argument("--crf", default="15")
    a = ap.parse_args()

    keys = []
    for i, (kid, slug, length, step, desc) in enumerate(KEYS):
        if kid == "k4" and a.contact:
            p = Path(a.contact)
        else:
            p = ROOT / "test" / "chain" / f"{kid}-{slug}.png"
        im = Image.open(p).convert("RGB")
        if im.size != (W, H):
            im = im.resize((W, H), Image.Resampling.LANCZOS)
        try:
            rel = str(p.resolve().relative_to(ROOT))
        except ValueError:
            rel = str(p)
        keys.append({"id": kid, "slug": slug, "length": length, "step": step, "desc": desc, "img": im, "path": rel})

    schedule = []
    for i, k in enumerate(keys):
        for local in range(k["length"]):
            schedule.append((i, local))
    total = len(schedule)

    # timing manifest for the notes
    manifest, f = [], 0
    for k in keys:
        manifest.append({"key": k["id"], "phase": k["slug"], "start_frame": f, "frames": k["length"],
                         "seconds": round(k["length"] / FPS, 3), "camera_step": k["step"],
                         "note": k["desc"], "source": k["path"]})
        f += k["length"]

    out = Path(a.out)
    out.parent.mkdir(parents=True, exist_ok=True)
    cmd = ["ffmpeg", "-y", "-v", "error", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}", "-r", str(FPS),
           "-i", "-", "-c:v", "libx264", "-pix_fmt", "yuv420p", "-crf", str(a.crf), "-preset", "medium",
           "-movflags", "+faststart", str(out)]
    proc = subprocess.Popen(cmd, stdin=subprocess.PIPE)
    for fidx, (ki, local) in enumerate(schedule):
        k = keys[ki]
        cam = camera(ki, local, k["length"], k["step"])
        # hard overscan guard: the sampled source rectangle must sit fully inside the key
        z, cx, cy, dx, dy = cam
        sx0, sy0 = cx - W / (2 * z) - dx / z, cy - H / (2 * z) - dy / z
        if sx0 < -0.01 or sy0 < -0.01 or sx0 + W / z > W + 0.01 or sy0 + H / z > H + 0.01:
            raise SystemExit(f"overscan violated at frame {fidx}: {cam}")
        fr = render_affine(k["img"], cam)
        proc.stdin.write(fr.tobytes())
    proc.stdin.close()
    rc = proc.wait()
    if rc != 0:
        raise SystemExit(f"ffmpeg failed: {rc}")
    (ROOT / "test" / "chain" / "timing.json").write_text(json.dumps(
        {"fps": FPS, "frames": total, "duration": total / FPS, "keys": manifest}, indent=1), encoding="utf-8")
    print(f"wrote {out}: {total} frames, {total / FPS:.3f} s, {len(keys)} keys")


if __name__ == "__main__":
    main()
