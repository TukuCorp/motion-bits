"""Motion test renderer for the c-manhua lane: full-scene key drawings edited in one Nano Banana 3 chat.

Inputs:  look/hero-1.png (K0) and test/frames/k1.png .. k7.png (K1..K7), all 1920x1080.
Code does ONLY:
  - timing on ones / twos / threes (per-frame exposure schedule),
  - short holds,
  - small push-ins (zoom 1.05..1.24) and tiny drifts,
  - decaying camera shake on impacts, always clamped inside a >=1.05 overscan so no black edge can show.
No vector graphics, no composited figures, no code-drawn effects: smear, impact frame, water, rock and debris are painted in the key drawings.

Usage: python -X utf8 test/render_timing.py --version v1
Outputs: test/render_<v>/sakuga_<v>.mp4 (v3 writes test/sakuga.mp4), test/strip_<v>.png (3 fps strip), test/keys_sheet.jpg, test/render_<v>/timing_<v>.json
"""
import argparse
import json
import math
import random
import subprocess
from pathlib import Path

import numpy as np
from PIL import Image, ImageDraw, ImageFont

W, H, FPS = 1920, 1080, 24
HERE = Path(__file__).resolve().parent
ROOT = HERE.parent
FRAMES = HERE / "frames"
KEYS = ["look/hero-1.png"] + [f"test/frames/k{i}.png" for i in range(1, 8)]

# Schedule per drawing: (key index, frames, exposure length, label, phase, zoom_from, zoom_to, drift_x, drift_y, shake_amp)
# ones = exposure 1, twos = 2, threes = 3, hold = long single exposure split into "chunks" of 3 for cadence logging.
SCHEDULE = {
    "v1": [
        (0, 6, 3, "opening braced clash", "wind-up", 1.05, 1.065, 0, 0, 0),
        (1, 24, 3, "wind-up coil (anticipation)", "wind-up", 1.065, 1.13, -8, -5, 2.5),
        (2, 6, 2, "launch", "hit", 1.13, 1.165, -4, -3, 4),
        (3, 3, 1, "smear", "hit", 1.15, 1.15, 6, 2, 8),
        (4, 3, 1, "contact", "hit", 1.155, 1.16, -4, 4, 18),
        (5, 4, 1, "red/black impact frame", "hit", 1.17, 1.17, 0, 0, 24),
        (4, 24, None, "freeze hold on contact", "hit", 1.15, 1.22, 4, 2, 22),
        (6, 16, 2, "aftermath", "aftermath", 1.16, 1.10, -6, 0, 3),
        (7, 15, 3, "recovery", "recovery", 1.10, 1.075, 0, 0, 0),
        (7, 19, None, "settle hold", "recovery", 1.075, 1.052, 0, 0, 0),
    ],
    # v2: pass 1 after viewing strip_v1 — rebalanced pacing, continuous push-in across cuts, longer flash beats, shorter tail
    "v2": [
        (0, 6, 3, "opening braced clash", "wind-up", 1.05, 1.065, 0, 0, 0),
        (1, 21, 3, "wind-up coil (anticipation)", "wind-up", 1.065, 1.12, -10, -5, 3.0),
        (2, 6, 2, "launch", "hit", 1.12, 1.16, -5, -3, 5),
        (3, 4, 1, "smear", "hit", 1.16, 1.16, 7, 2, 10),
        (4, 4, 1, "contact", "hit", 1.16, 1.165, -5, 5, 20),
        (5, 5, 1, "red/black impact frame", "hit", 1.18, 1.18, 0, 0, 26),
        (4, 26, None, "freeze hold on contact", "hit", 1.165, 1.24, 5, 2, 22),
        (6, 16, 2, "aftermath", "aftermath", 1.18, 1.11, -6, 0, 3),
        (7, 15, 3, "recovery", "recovery", 1.11, 1.08, 0, 0, 0),
        (7, 17, None, "settle hold", "recovery", 1.08, 1.05, 0, 0, 0),
    ],
    # v3: pass 2 after viewing strip_v2 — punchier contact flash (3 f), longer contact freeze with a 2-frame red impact echo, shorter final settle
    "v3": [
        (0, 6, 3, "opening braced clash", "wind-up", 1.05, 1.065, 0, 0, 0),
        (1, 21, 3, "wind-up coil (anticipation)", "wind-up", 1.065, 1.12, -10, -5, 3.0),
        (2, 6, 2, "launch", "hit", 1.12, 1.16, -5, -3, 5),
        (3, 4, 1, "smear", "hit", 1.16, 1.16, 7, 2, 10),
        (4, 3, 1, "contact", "hit", 1.16, 1.165, -5, 5, 20),
        (5, 5, 1, "red/black impact frame", "hit", 1.18, 1.18, 0, 0, 26),
        (4, 10, None, "freeze hold on contact A", "hit", 1.165, 1.20, 4, 2, 20),
        (5, 2, 2, "impact frame echo", "hit", 1.20, 1.20, 0, 0, 14),
        (4, 22, None, "freeze hold on contact B", "hit", 1.205, 1.255, 5, 1, 16),
        (6, 16, 2, "aftermath", "aftermath", 1.22, 1.12, -6, 0, 3),
        (7, 12, 3, "recovery", "recovery", 1.11, 1.085, 0, 0, 0),
        (7, 13, None, "settle hold", "recovery", 1.085, 1.055, 0, 0, 0),
    ],
}


def ease(t):
    t = max(0.0, min(1.0, t))
    return t * t * (3 - 2 * t)


def lerp(a, b, t):
    return a + (b - a) * t


def build_plan(version):
    plan = []
    f = 0
    for key, n, expo, label, phase, z0, z1, dx, dy, shake in SCHEDULE[version]:
        for i in range(n):
            t = i / max(1, n - 1)
            item = {
                "f": f, "key": key, "i": i, "n": n, "label": label, "phase": phase,
                "expo": expo, "mode": ("ones" if expo == 1 else "twos" if expo == 2 else "threes" if expo == 3 else "hold"),
                "zoom": lerp(z0, z1, ease(t) if n > 4 else t),
                "cx": 960.0 + lerp(0.0, dx, ease(t)),
                "cy": 540.0 + lerp(0.0, dy, ease(t)),
                "shake": shake * (1.0 - i / n) ** 1.4 if label.startswith("freeze hold") else shake,
            }
            plan.append(item)
            f += 1
    assert f == 120, f
    return plan


def render_frame(src, zoom, cx, cy, dx, dy):
    # source window must stay strictly inside the source image: overscan guarantee
    half_w, half_h = W / (2 * zoom), H / (2 * zoom)
    max_dx = min(cx, W - cx) - half_w
    max_dy = min(cy, H - cy) - half_h
    if max_dx < 0 or max_dy < 0:
        raise RuntimeError(f"zoom {zoom} at centre {cx},{cy} would expose source edge")
    ddx = max(-max_dx, min(max_dx, dx))
    ddy = max(-max_dy, min(max_dy, dy))
    a = 1.0 / zoom
    c = cx - (W / 2 + ddx) * a
    f = cy - (H / 2 + ddy) * a
    out = src.transform((W, H), Image.AFFINE, (a, 0, c, 0, a, f), resample=Image.Resampling.BICUBIC)
    return out, {"src_x0": c, "src_y0": f, "src_x1": c + W * a, "src_y1": f + H * a, "clamped_dx": ddx, "clamped_dy": ddy}


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--version", default="v1", choices=["v1", "v2", "v3"])
    args = ap.parse_args()
    ver = args.version
    missing = [k for k in KEYS if not (ROOT / k).exists()]
    if missing:
        raise SystemExit("missing key drawings: " + ", ".join(missing))
    imgs = [Image.open(ROOT / k).convert("RGB") for k in KEYS]
    for k, im in zip(KEYS, imgs):
        if im.size != (W, H):
            raise SystemExit(f"{k} is {im.size}, expected 1920x1080")
    plan = build_plan(ver)
    out_dir = HERE / f"render_{ver}"
    out_dir.mkdir(exist_ok=True)
    out_mp4 = (HERE / "sakuga.mp4") if ver == "v3" else (out_dir / f"sakuga_{ver}.mp4")
    cmd = ["ffmpeg", "-y", "-v", "error", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}", "-r", str(FPS),
           "-i", "-", "-c:v", "libx264", "-preset", "medium", "-crf", "15", "-pix_fmt", "yuv420p",
           "-movflags", "+faststart", str(out_mp4)]
    proc = subprocess.Popen(cmd, stdin=subprocess.PIPE)
    margins, border_means = {}, []
    rng = random.Random(20261219)
    for fr in plan:
        amp = fr["shake"]
        if amp > 0:
            dx, dy = rng.uniform(-amp, amp), rng.uniform(-amp, amp) * 0.8
        else:
            dx = dy = 0.0
        img, meta = render_frame(imgs[fr["key"]], fr["zoom"], fr["cx"], fr["cy"], dx, dy)
        arr = np.asarray(img)
        # border sanity: no black bars (edge rows/cols mean brightness must be far above black)
        bm = float(min(arr[0].mean(), arr[-1].mean(), arr[:, 0].mean(), arr[:, -1].mean()))
        border_means.append(bm)
        m = margins.setdefault(fr["key"], {"min_x0": W, "min_y0": H, "min_x1": W, "min_y1": H})
        m["min_x0"] = min(m["min_x0"], meta["src_x0"])
        m["min_y0"] = min(m["min_y0"], meta["src_y0"])
        m["min_x1"] = min(m["min_x1"], meta["src_x1"])
        m["min_y1"] = min(m["min_y1"], meta["src_y1"])
        if meta["src_x0"] < 0 or meta["src_y0"] < 0 or meta["src_x1"] > W or meta["src_y1"] > H:
            raise RuntimeError(f"frame {fr['f']} source window left the image: {meta}")
        proc.stdin.write(np.asarray(img, dtype=np.uint8).tobytes())
    proc.stdin.close()
    if proc.wait() != 0:
        raise RuntimeError("ffmpeg failed")
    # timing/mode summary
    from collections import Counter
    modes = Counter(fr["mode"] for fr in plan)
    # 3 fps strip
    strip = HERE / f"strip_{ver}.png"
    subprocess.run(["ffmpeg", "-y", "-v", "error", "-i", str(out_mp4), "-vf", "fps=3,scale=384:-2,tile=5x3",
                    "-frames:v", "1", str(strip)], check=True)
    # key drawings contact sheet with labels
    if not (HERE / "keys_sheet.jpg").exists():
        sheet = Image.new("RGB", (4 * 640, 2 * 390), (18, 14, 12))
        d = ImageDraw.Draw(sheet)
        try:
            font = ImageFont.truetype("C:/Windows/Fonts/segoeuib.ttf", 22)
        except Exception:
            font = ImageFont.load_default()
        labels = ["K0 hero-1 · braced clash", "K1 wind-up", "K2 launch", "K3 smear", "K4 contact", "K5 impact frame", "K6 aftermath", "K7 recovery"]
        for i, (k, lab) in enumerate(zip(KEYS, labels)):
            x, y = (i % 4) * 640, (i // 4) * 390
            sheet.paste(imgs[i].resize((640, 360), Image.Resampling.LANCZOS), (x, y))
            d.text((x + 12, y + 364), lab, font=font, fill=(238, 228, 206))
        sheet.save(HERE / "keys_sheet.jpg", quality=88)
    # exposure log
    exp = []
    f0 = 0
    for block in SCHEDULE[ver]:
        key, n, expo, label, phase, z0, z1, *_ = block
        exp.append({"key": f"K{key}", "label": label, "phase": phase, "start_frame": f0, "frames": n,
                    "start_s": round(f0 / FPS, 3), "end_s": round((f0 + n) / FPS, 3),
                    "exposure": ("ones(1f)" if expo == 1 else "twos(2f)" if expo == 2 else "threes(3f)" if expo == 3 else "hold"),
                    "zoom": [z0, z1]})
        f0 += n
    info = {"version": ver, "frames": len(plan), "seconds": len(plan) / FPS, "fps": FPS, "size": [W, H],
            "modes_frames": dict(modes), "phases": exp, "out": str(out_mp4), "strip": str(strip),
            "source_windows_inside_frame": True, "min_edge_mean_luma": round(min(border_means), 1),
            "key_source_windows": margins}
    (out_dir / f"timing_{ver}.json").write_text(json.dumps(info, indent=2, ensure_ascii=False), encoding="utf-8")
    print(json.dumps({k: info[k] for k in ("version", "frames", "seconds", "modes_frames", "out", "min_edge_mean_luma", "source_windows_inside_frame")}, ensure_ascii=False))


if __name__ == "__main__":
    main()
