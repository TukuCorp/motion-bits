"""test/sakuga.mp4 — 5.0 s, 1080p24 free motion test, drawn frame-by-frame from a
Nano Banana 3 4x3 sprite grid (Sơn Tinh, 11 key poses) over a code-drawn gouache plate.

Timing uses threes (anticipation / settle), twos (blocks / holds) and ones
(lunges, smears, impact frames). All effects are drawn in code: speed lines,
water ribbon spear + splash, two-colour impact frames, debris cubes, dust, shake.

Usage:
  python sakuga.py --sheet look/sprite-grid-son-tinh.png --preview
  python sakuga.py --sheet look/sprite-grid-son-tinh.png --out test/sakuga.mp4 [--tag v3]
"""
import argparse
import json
import math
import random
import subprocess
import sys
from pathlib import Path

import numpy as np
from PIL import Image, ImageDraw, ImageFilter

ROOT = Path(__file__).resolve().parent.parent
W, H, FPS, NF = 1920, 1080, 24, 120
COLS, ROWS, COUNT = 4, 3, 11

# ---- tuning (adjusted after inspecting the real sprite grid; see NOTES.md)
CFG = {
    "bg": ROOT / "test" / "bg_plate.png",
    "fig_h": 780,          # pixel height of the guard pose incl. staff
    "base_x": 600,         # x of the guard pose foot anchor on stage
    "base_y": 1010,        # y of the foot baseline (on the causeway bank)
    "contact1": (1380, 610),   # where the water spear meets the staff tip (impact frames)
    "contact2": (1440, 630),   # where the counter thrust lands
    "offsets": {           # per-pose pixel offsets (dx, dy) from the foot anchor
        0: (0, 0), 1: (0, 0), 2: (0, 0), 3: (20, 0), 4: (60, 0),
        5: (0, 0), 6: (0, 0), 7: (20, 0), 8: (60, 0), 9: (120, 0), 10: (0, 0),
    },
}

AMBER = (240, 161, 60)
AMBER_HOT = (250, 200, 110)
ORANGE = (224, 122, 69)
INK = (20, 16, 14)
WHITE = (250, 247, 238)
CREAM = (246, 232, 204)
TEAL = (46, 130, 140)
TEAL_DARK = (18, 38, 46)
TEAL_LIGHT = (150, 214, 214)
VERMILION = (196, 70, 44)


# --------------------------------------------------------------------------- sprite sheet
def key_chroma(rgb):
    """Remove a flat #00FF00 chroma background; despill green edges. Returns RGBA uint8."""
    a = np.asarray(rgb.convert("RGB"), np.float32)
    key = np.array([0.0, 255.0, 0.0], np.float32)
    dist = np.linalg.norm(a - key, axis=2)
    alpha = np.clip((dist - 55.0) / 85.0, 0.0, 1.0)
    # pixels strongly green-dominant are background even if shaded
    gdom = np.clip((a[..., 1] - np.maximum(a[..., 0], a[..., 2]) - 12.0) / 30.0, 0, 1)
    alpha *= (1.0 - gdom)
    # despill: clamp green to max(r, b) + small slack
    lim = np.maximum(a[..., 0], a[..., 2]) + 10.0
    out = a.copy()
    out[..., 1] = np.minimum(out[..., 1], lim)
    # remove faint key tint on semi-transparent pixels
    k = np.maximum(alpha, 1e-3)[..., None]
    out = np.where(alpha[..., None] > 0.02, out, 0)
    rgba = np.dstack([np.clip(out, 0, 255), alpha * 255.0]).round().astype(np.uint8)
    im = Image.fromarray(rgba, "RGBA")
    # soften the alpha edge a touch
    al = im.getchannel("A").filter(ImageFilter.GaussianBlur(0.6))
    im.putalpha(al)
    return im


def slice_poses(sheet_path, preview=True):
    rgb = Image.open(sheet_path).convert("RGB")
    rgba = key_chroma(rgb)
    cw, ch = rgb.width / COLS, rgb.height / ROWS
    poses = []
    for i in range(COUNT):
        c, r = i % COLS, i // COLS
        cell = rgba.crop((round(c * cw), round(r * ch), round((c + 1) * cw), round((r + 1) * ch)))
        arr = np.asarray(cell)
        ys, xs = np.where(arr[..., 3] > 40)
        if len(xs) < 200:
            raise SystemExit(f"cell {i + 1}: empty after chroma key ({len(xs)} px) — check the sheet background")
        bbox = (int(xs.min()), int(ys.min()), int(xs.max()) + 1, int(ys.max()) + 1)
        fig = cell.crop(bbox)
        fa = np.asarray(fig)[..., 3].astype(np.float32)
        fh, fw = fa.shape
        band = fa[int(fh * 0.88):, :]
        xs_b = np.arange(fw)[None, :]
        foot_x = float((band * xs_b).sum() / max(1.0, band.sum()))
        poses.append({"idx": i, "img": fig, "foot_x": foot_x, "h": fh, "w": fw, "bbox": bbox, "cov": float((fa > 40).mean())})
    if preview:
        prev_dir = ROOT / "test" / "sakuga"
        prev_dir.mkdir(parents=True, exist_ok=True)
        sheet = Image.new("RGB", (4 * 420, 3 * 360), (30, 36, 44))
        d = ImageDraw.Draw(sheet)
        for p in poses:
            c, r = p["idx"] % 4, p["idx"] // 4
            im = p["img"].copy()
            k = min(400 / im.width, 320 / im.height)
            im = im.resize((max(1, round(im.width * k)), max(1, round(im.height * k))), Image.Resampling.LANCZOS)
            x0, y0 = c * 420 + (420 - im.width) // 2, r * 360 + (330 - im.height) // 2 + 10
            sheet.paste(im, (x0, y0), im)
            d.text((c * 420 + 12, r * 360 + 334), f"pose {p['idx'] + 1}: {p['w']}x{p['h']}  foot_x={p['foot_x']:.0f}  cov={p['cov']:.2f}",
                   fill=(240, 200, 120))
        sheet.save(prev_dir / "pose_preview.png")
        (prev_dir / "poses.json").write_text(json.dumps(
            [{"pose": p["idx"] + 1, "w": p["w"], "h": p["h"], "foot_x": round(p["foot_x"], 1), "bbox": p["bbox"], "coverage": round(p["cov"], 3)} for p in poses], indent=1))
    return poses


# --------------------------------------------------------------------------- timeline
# (start_frame, length, kind, arg)   kinds: pose (idx), smear (kind), impact (style)
SEG = [
    (0, 12, "pose", 0),      # guard, held on threes (4 x 3f)
    (12, 6, "pose", 1),      # anticipation 1, twos
    (18, 12, "pose", 2),     # deep wind-up, threes (4 x 3f) — anticipation hold
    (30, 2, "pose", 3),      # launch
    (32, 1, "smear", "launch"),   # smear on ones
    (33, 1, "smear", "launch2"),
    (34, 4, "pose", 4),      # thrust, on ones (keys every frame)
    (38, 1, "impact", 0),    # two-colour impact frame 1
    (39, 2, "impact", 1),    # two-colour impact frame 2 (held 2)
    (41, 12, "pose", 5),     # high block / recoil, twos (6 x 2f)
    (53, 8, "pose", 6),      # stone catch, twos
    (61, 4, "pose", 7),      # pivot sweep wind-up, twos
    (65, 2, "smear", "sweep"),    # sweep smear
    (67, 2, "pose", 8),      # rising strike, ones
    (69, 2, "smear", "rise"),     # rising smear
    (71, 16, "pose", 9),     # follow-through + 6f hitstop hold, then settle
    (87, 10, "pose", 10),    # recover to guard, threes -> twos
    (97, 23, "pose", 10),    # final hold, slow pull-back + fade
]


def seg_at(f):
    for start, length, kind, arg in SEG:
        if start <= f < start + length:
            return start, length, kind, arg, f - start
    raise ValueError(f)


def ease(t):
    t = max(0.0, min(1.0, t))
    return t * t * (3 - 2 * t)


def lerp(a, b, t):
    return a + (b - a) * t


def interp_piece(f, keys):
    """keys: [(frame, value)], piecewise linear, holds before/after."""
    if f <= keys[0][0]:
        return keys[0][1]
    for (f0, v0), (f1, v1) in zip(keys[:-1], keys[1:]):
        if f0 <= f <= f1:
            return lerp(v0, v1, (f - f0) / max(1, f1 - f0))
    return keys[-1][1]


# --------------------------------------------------------------------------- drawing helpers
def taper_stroke(draw, pts, w0, w1, fill):
    """Draw a ribbon polygon along a polyline with width w0 -> w1 (tapered stroke)."""
    if len(pts) < 2:
        return
    left, right = [], []
    n = len(pts)
    for i, (x, y) in enumerate(pts):
        t = i / (n - 1)
        w = lerp(w0, w1, t) * 0.5
        if i == 0:
            dx, dy = pts[1][0] - x, pts[1][1] - y
        elif i == n - 1:
            dx, dy = x - pts[i - 1][0], y - pts[i - 1][1]
        else:
            dx, dy = pts[i + 1][0] - pts[i - 1][0], pts[i + 1][1] - pts[i - 1][1]
        L = math.hypot(dx, dy) or 1.0
        nx, ny = -dy / L, dx / L
        left.append((x + nx * w, y + ny * w))
        right.append((x - nx * w, y - ny * w))
    draw.polygon(left + right[::-1], fill=fill)


def arc_pts(cx, cy, rx, ry, a0, a1, n=28):
    return [(cx + rx * math.cos(math.radians(lerp(a0, a1, i / (n - 1)))),
             cy + ry * math.sin(math.radians(lerp(a0, a1, i / (n - 1))))) for i in range(n)]


def star_poly(cx, cy, r_out, r_in, n, rot=0.0):
    pts = []
    for i in range(n * 2):
        a = rot + i * math.pi / n
        r = r_out if i % 2 == 0 else r_in
        pts.append((cx + r * math.cos(a), cy + r * math.sin(a)))
    return pts


def speed_lines(draw, n, x0, x1, y0, y1, seed, color=WHITE, wmin=2, wmax=7, alpha=210, horizontal=True, taper=True):
    r = random.Random(seed)
    for _ in range(n):
        y = r.uniform(y0, y1)
        xa = r.uniform(x0, x1 * 0.45 + x0 * 0.55) if horizontal else r.uniform(x0, x1)
        ln = r.uniform(120, 520)
        xb = min(x1, xa + ln)
        w = r.uniform(wmin, wmax)
        col = (*color, alpha)
        if horizontal:
            draw.line([(xa, y), (xb, y)], fill=col, width=max(1, int(w)))
        else:
            x = r.uniform(x0, x1)
            draw.line([(x, y), (x, min(y1, y + ln))], fill=col, width=max(1, int(w)))


def tinted(pose_img, color):
    """Solid-colour silhouette of a sprite pose using its alpha."""
    sil = Image.new("RGBA", pose_img.size, (*color, 0))
    sil.putalpha(pose_img.getchannel("A"))
    return sil


def pasted(stage, pose, cfg, scale, ghost_alpha=None, dx=0, dy=0, dscale=1.0, tint=None, stretch_x=1.0):
    im = pose["img"]
    s = scale * dscale
    sw, sh = max(1, round(im.width * s * stretch_x)), max(1, round(im.height * s))
    if abs(stretch_x - 1.0) > 1e-3 or abs(s - scale) > 1e-4:
        im2 = im.resize((sw, sh), Image.Resampling.LANCZOS)
    else:
        im2 = im.resize((sw, sh), Image.Resampling.LANCZOS)
    if tint is not None:
        im2 = tinted(im2, tint)
    if ghost_alpha is not None:
        a = im2.getchannel("A").point(lambda v: int(v * ghost_alpha))
        im2.putalpha(a)
    x = cfg["base_x"] + cfg["offsets"].get(pose["idx"], (0, 0))[0] - pose["foot_x"] * s * stretch_x + dx
    y = cfg["base_y"] + cfg["offsets"].get(pose["idx"], (0, 0))[1] - sh + dy
    stage.alpha_composite(im2, (round(x), round(y)))
    return (round(x), round(y), sw, sh)


# --------------------------------------------------------------------------- particles (deterministic)
def make_particles(seed, n, origin, speed, spread_deg, grav=900.0):
    r = random.Random(seed)
    out = []
    for _ in range(n):
        ang = math.radians(r.uniform(-spread_deg, spread_deg))
        sp = r.uniform(*speed)
        out.append({"vx": math.cos(ang) * sp * (1 if r.random() < 0.5 else -1), "vy": -abs(math.sin(ang) * sp),
                    "x": origin[0] + r.uniform(-30, 30), "y": origin[1] + r.uniform(-20, 20),
                    "size": r.uniform(4, 15), "life": r.uniform(0.45, 1.1), "rot": r.uniform(0, 6.28),
                    "vr": r.uniform(-6, 6), "kind": r.choice(["drop", "drop", "cube"])})
    return out, grav


DROPS_IMPACT, G_IMPACT = make_particles(101, 46, CFG["contact1"], (420, 1350), 78, 1350.0)
DROPS_LAUNCH, G_LAUNCH = make_particles(77, 22, (560, 990), (180, 520), 65, 1100.0)
DROPS_COUNTER, G_COUNTER = make_particles(303, 54, CFG["contact2"], (380, 1450), 80, 1400.0)
DEBRIS = []
_r = random.Random(555)
for _ in range(18):
    DEBRIS.append({"x": _r.uniform(780, 1720), "y": 1005, "vx": _r.uniform(-160, 420), "vy": _r.uniform(-1250, -560),
                   "s": _r.uniform(16, 52), "rot": _r.uniform(0, 6.28), "vr": _r.uniform(-7, 7), "f0": 71})


def draw_particles(layer, f, f0, particles, grav, colors, fade_frames=22):
    t = (f - f0) / FPS
    if f < f0 or t > 1.6:
        return
    d = ImageDraw.Draw(layer, "RGBA")
    fade = max(0.0, 1.0 - (f - f0) / fade_frames)
    for p in particles:
        if t > p["life"]:
            continue
        x = p["x"] + p["vx"] * t
        y = p["y"] + p["vy"] * t + 0.5 * grav * t * t
        if y > H + 40:
            continue
        s = p["size"] * (1.0 if p["kind"] == "drop" else 1.15)
        col = colors[_hash(p) % len(colors)]
        al = int(235 * fade)
        if p["kind"] == "cube":
            ang = p["rot"] + p["vr"] * t * 6
            pts = [(x + s * math.cos(ang + k * math.pi / 2), y + s * math.sin(ang + k * math.pi / 2)) for k in range(4)]
            d.polygon(pts, fill=(*col[0], al), outline=(*INK, min(255, al)))
            # lit top facet
            d.polygon([pts[0], pts[1], ((pts[0][0] + pts[1][0]) / 2 - s * 0.25, (pts[0][1] + pts[1][1]) / 2 - s * 0.25),
                       ((pts[3][0] + pts[2][0]) / 2 - s * 0.25, (pts[3][1] + pts[2][1]) / 2 - s * 0.25)], fill=(*col[1], al))
        else:
            tl = 1.0 + min(1.8, math.hypot(p["vx"], p["vy"] + grav * t) / 900.0)
            rx, ry = s * 0.62 * tl, s * 0.5 / min(1.5, tl)
            d.ellipse([x - rx, y - ry, x + rx, y + ry], fill=(*col[0], al), outline=(*INK, min(255, al)), width=2)


def _hash(p):
    return int(abs(p["x"] * 7.13 + p["y"] * 3.71 + p["size"] * 17.3)) % 997


DROP_COLS = [((250, 247, 238), INK), ((240, 161, 60), INK), ((150, 214, 214), INK), ((224, 122, 69), INK)]
CUBE_COLS = [((217, 165, 91), (232, 217, 195)), ((176, 119, 58), (217, 165, 91)), ((95, 116, 113), (184, 196, 194))]


# --------------------------------------------------------------------------- water spear
def draw_water_spear(layer, f, cfg):
    """Thủy Tinh's water spear streaks right-to-left from off-screen right, f24..f37."""
    if not (24 <= f <= 37):
        return
    d = ImageDraw.Draw(layer, "RGBA")
    p = (f - 24) / 13.0
    hx = lerp(2080, cfg["contact1"][0] + 20, p ** 1.25)
    hy = lerp(560, cfg["contact1"][1], p ** 1.25)
    # trailing body to the right edge with a gentle S curve
    n = 26
    pts = []
    for i in range(n):
        t = i / (n - 1)
        x = lerp(hx, 2100, t)
        y = hy + math.sin(t * 5.0 + f * 0.6) * 26 * t + (t ** 2) * 46
        pts.append((x, y))
    # thick outer ribbon (teal dark), inner body (teal), white core, foam head
    taper_stroke(d, pts, 96, 150, (*TEAL_DARK, 235))
    taper_stroke(d, pts, 66, 108, (*TEAL, 245))
    taper_stroke(d, pts, 26, 46, (*TEAL_LIGHT, 235))
    taper_stroke(d, pts, 10, 18, (*WHITE, 250))
    # spear head: foam mass with jagged shards pointing left
    r = random.Random(900 + f)
    for k in range(9):
        a = math.radians(r.uniform(140, 220))
        ln = r.uniform(70, 190)
        bx, by = hx + 30, hy + r.uniform(-24, 24)
        tip = (bx + math.cos(a) * ln, by + math.sin(a) * ln)
        sink = (bx - math.sin(a) * 34, by + math.cos(a) * 34)
        raise_ = (bx + math.sin(a) * 34, by - math.cos(a) * 34)
        d.polygon([tip, sink, (bx + 30, by), raise_], fill=(*(CREAM if k % 2 else WHITE), 245), outline=(*INK, 220))
    d.ellipse([hx - 62, hy - 58, hx + 70, hy + 62], fill=(*CREAM, 250), outline=(*INK, 245), width=4)
    d.ellipse([hx - 34, hy - 30, hx + 22, hy + 26], fill=(*WHITE, 255))
    # spray flecks trailing off
    for k in range(16):
        t = r.uniform(0.02, 0.75)
        x = lerp(hx, 2000, t) + r.uniform(-30, 30)
        y = hy + math.sin(t * 5 + f * 0.6) * 26 * t + r.uniform(-70, 70) + 60 * t
        s = r.uniform(4, 13)
        d.ellipse([x - s, y - s, x + s, y + s], fill=(*WHITE, 230), outline=(*INK, 200), width=2)
    return hx, hy


def draw_splash(layer, f, cfg):
    """Aftermath water burst from the first collision: foam star + smooth fan of water ribbons, f41..f56."""
    if not (41 <= f <= 56):
        return
    d = ImageDraw.Draw(layer, "RGBA")
    age = f - 41
    cx, cy = cfg["contact1"]
    fade = max(0.0, 1.0 - age / 17.0)
    # foam burst star right at the contact point (replaces the hidden impact frame)
    if age < 8:
        bump = 1.0 + 0.10 * ((age % 3) - 1)
        d.polygon(star_poly(cx, cy, 200 * bump, 84 * bump, 14, rot=0.25 + 0.18 * age), fill=(*CREAM, int(250 * fade)), outline=(*INK, 245))
        d.polygon(star_poly(cx, cy, 118 * bump, 50 * bump, 10, rot=0.55 + 0.12 * age), fill=(*WHITE, 255))
    # smooth fan of thick drawn water ribbons thrown up-left / up / up-right out of the collision
    fan = [(-192, -36, 98), (-162, -28, 88), (-131, -22, 76), (-101, -16, 66), (-74, -12, 56)]
    if age >= 1:
        for a_deg, spread, w0 in fan:
            reach = 180 + age * 21
            pts = []
            for k in range(14):
                t = k / 13.0
                ang = math.radians(a_deg + spread * t)
                r_ = 52 + reach * t
                pts.append((cx + math.cos(ang) * r_, cy + math.sin(ang) * r_ * 0.74))
            wcur = w0 * (0.35 + 0.65 * fade)
            taper_stroke(d, pts, wcur, 16, (*INK, int(210 * fade)))
            taper_stroke(d, pts, wcur * 0.90, 12, (*TEAL, int(232 * fade)))
            taper_stroke(d, pts, wcur * 0.56, 8, (*TEAL_LIGHT, int(240 * fade)))
            taper_stroke(d, pts, wcur * 0.26, 4, (*WHITE, int(250 * fade)))
            # foam beads along the ribbon tip
            tip = pts[-1]
            for q in range(3):
                rr = 7 + 4 * ((q + age) % 3)
                ox = (q - 1) * 22 + math.cos(math.radians(a_deg)) * 18
                oy = (1 - (q % 2)) * 16 + math.sin(math.radians(a_deg)) * 12
                d.ellipse([tip[0] + ox - rr, tip[1] + oy - rr, tip[0] + ox + rr, tip[1] + oy + rr],
                          fill=(*WHITE, int(240 * fade)), outline=(*INK, int(210 * fade)), width=3)
        # curved foam crest where the wave head hit the shield
        crest = arc_pts(cx - 20, cy + 40, 112 + age * 16, 86 + age * 10, 185, 355, 22)
        taper_stroke(d, crest, 44 * fade + 6, 8, (*WHITE, int(232 * fade)))
        taper_stroke(d, [(x, y + 15) for x, y in crest], 24 * fade + 4, 4, (*TEAL_LIGHT, int(212 * fade)))
        # ground ripple rings, short lived
        if age < 11:
            rr = 110 + age * 26
            d.ellipse([cx - rr * 1.1, cfg["base_y"] - 34 - rr * 0.22, cx + rr * 1.1, cfg["base_y"] - 34 + rr * 0.22],
                      outline=(*WHITE, int(200 * (1 - age / 11.0))), width=6)
            d.ellipse([cx - rr * 0.72, cfg["base_y"] - 30 - rr * 0.16, cx + rr * 0.72, cfg["base_y"] - 30 + rr * 0.16],
                      outline=(*TEAL_LIGHT, int(170 * (1 - age / 11.0))), width=3)


def draw_cubes_phase(layer, f, cfg):
    """Debris cubes: small chips during counter wind-up, big cubes erupting on the follow-through."""
    d = ImageDraw.Draw(layer, "RGBA")
    # wind-up chips f61..f70 from the ground at Son Tinh's feet
    if 61 <= f <= 76:
        r = random.Random(610)
        for k in range(9):
            t0 = r.uniform(61, 68)
            vx = r.uniform(-80, 260)
            vy = r.uniform(-520, -220)
            x0 = cfg["base_x"] + r.uniform(-60, 220)
            s = r.uniform(9, 22)
            dt = (f - t0) / FPS
            if dt < 0:
                continue
            x = x0 + vx * dt
            y = 1000 + vy * dt + 0.5 * 1300 * dt * dt
            if y > 1010:
                continue
            ang = r.uniform(0, 6)
            pts = [(x + s * math.cos(ang + q * math.pi / 2), y + s * math.sin(ang + q * math.pi / 2)) for q in range(4)]
            d.polygon(pts, fill=(*CUBE_COLS[0][0], 245), outline=(*INK, 255))
            d.polygon([pts[0], pts[1], (pts[0][0] + 3, pts[0][1] - 4), (pts[3][0] + 3, pts[3][1] - 4)], fill=(*CUBE_COLS[0][1], 255))
    # big cubes f71..f89 (shorter life so they land before the settle)
    if 71 <= f <= 89:
        for i, b in enumerate(DEBRIS):
            dt = (f - 71) / FPS
            x = b["x"] + b["vx"] * dt
            y = b["y"] + b["vy"] * dt + 0.5 * 1500 * dt * dt
            if y > 1040:
                continue
            ang = b["rot"] + b["vr"] * dt
            s = b["s"]
            pts = [(x + s * math.cos(ang + q * math.pi / 2), y + s * math.sin(ang + q * math.pi / 2)) for q in range(4)]
            c0, c1 = CUBE_COLS[i % len(CUBE_COLS)]
            d.polygon(pts, fill=(*c0, 250), outline=(*INK, 255))
            d.polygon([pts[0], pts[1], ((pts[0][0] + pts[1][0]) / 2 - s * 0.26, (pts[0][1] + pts[1][1]) / 2 - s * 0.26),
                       ((pts[3][0] + pts[2][0]) / 2 - s * 0.26, (pts[3][1] + pts[2][1]) / 2 - s * 0.26)], fill=(*c1, 250))
            # dark side facet
            d.polygon([pts[1], pts[2], ((pts[1][0] + pts[2][0]) / 2, (pts[1][1] + pts[2][1]) / 2)], fill=(14, 18, 20, 230))


def draw_ground_dust(layer, f, cfg):
    """Hard-edged dust puffs at feet on launch, block and settle."""
    d = ImageDraw.Draw(layer, "RGBA")
    puffs = []
    if 30 <= f <= 44:
        puffs.append((f - 30, (cfg["base_x"] + 60, 995), 4))
    if 53 <= f <= 64:
        puffs.append((f - 53, (cfg["base_x"] + 30, 1005), 3))
    if 70 <= f <= 92:
        puffs.append((f - 70, (cfg["contact2"][0] - 40, 1006), 4))
    for age, (ox, oy), n in puffs:
        r = random.Random(4242 + ox)
        fade = max(0.0, 1.0 - age / 20.0)
        for k in range(n * 2):
            dirx = r.choice([-1, 1]) * r.uniform(20, 190)
            dx = dirx * (age * 0.9 + 1)
            rad = r.uniform(22, 50) * (1 + age * 0.05)
            x = ox + r.uniform(-70, 70) + dx * 0.6
            y = oy + r.uniform(-16, 12) - age * r.uniform(0.2, 1.4)
            col = (232, 217, 195) if k % 3 else (240, 161, 60)
            d.ellipse([x - rad, y - rad * 0.6, x + rad, y + rad * 0.6], fill=(*col, int(200 * fade)), outline=(*INK, int(190 * fade)), width=3)
            d.arc([x - rad * 0.86, y - rad * 0.44, x + rad * 0.86, y + rad * 0.74], start=18, end=162,
                  fill=(*INK, int(150 * fade)), width=4)


def draw_motion_lines(layer, f, cfg, seed):
    """Ink speed lines and wind streaks behind the action."""
    d = ImageDraw.Draw(layer, "RGBA")
    if 0 <= f <= 29:
        speed_lines(d, 10, 0, W, 120, 980, seed=f + 10, color=CREAM, wmin=1, wmax=3, alpha=70 + (f // 3) * 4)
    if 30 <= f <= 41:
        speed_lines(d, 26, 0, W, 100, 1020, seed=f * 7 + 1, color=WHITE, wmin=3, wmax=10, alpha=235)
        speed_lines(d, 10, 0, W, 100, 1020, seed=f * 7 + 2, color=AMBER, wmin=2, wmax=6, alpha=220)
    if 61 <= f <= 70:
        k = (f - 61) / 9.0
        speed_lines(d, int(8 + 18 * k), 0, W, 100, 1020, seed=f * 5 + 3, color=CREAM, wmin=2, wmax=8, alpha=int(140 + 90 * k))
    if 71 <= f <= 80:
        speed_lines(d, 30, 0, W, 100, 1020, seed=f * 11 + 5, color=WHITE, wmin=3, wmax=11, alpha=235)
        speed_lines(d, 12, 0, W, 100, 1020, seed=f * 11 + 6, color=AMBER, wmin=2, wmax=6, alpha=220)


def draw_ring(layer, cx, cy, r, w, color, alpha, n=3):
    d = ImageDraw.Draw(layer, "RGBA")
    for k in range(n):
        rr = r * (1 + k * 0.18)
        ww = max(1, int(w * (1 - k * 0.22)))
        d.ellipse([cx - rr, cy - rr * 0.78, cx + rr, cy + rr * 0.78], outline=(*color, int(alpha * (1 - k * 0.25))), width=ww)


def draw_contact_shadow(layer, f, cfg):
    """Soft ground shadow on the causeway bank under the fighter."""
    d = ImageDraw.Draw(layer, "RGBA")
    sx = cfg["base_x"] + 80
    sy = cfg["base_y"] + 8
    d.ellipse([sx - 230, sy - 30, sx + 230, sy + 34], fill=(12, 14, 16, 110))


def draw_ambient(layer, f, cfg):
    """Drifting wind streaks during the calm beats and amber motes in the settle."""
    d = ImageDraw.Draw(layer, "RGBA")
    if f < 30 or f > 60:
        r = random.Random(191)
        for k in range(9):
            base = r.uniform(0, W)
            y = r.uniform(160, 900)
            ln = r.uniform(130, 380)
            x = (base + f * r.uniform(14, 30)) % (W + ln) - ln
            d.line([(x, y), (x + ln, y - r.uniform(4, 30))], fill=(*CREAM, 58), width=r.choice([2, 2, 3]))
    if f > 90:
        r = random.Random(303)
        for k in range(16):
            bx = r.uniform(0, W)
            by = r.uniform(280, 980)
            ph = r.uniform(0, 6.28)
            x = bx + 30 * math.sin(f * 0.08 + ph)
            y = by - ((f - 90) * r.uniform(1.6, 4.2) + ph * 14)
            s = r.uniform(2.5, 6.5)
            d.ellipse([x - s, y - s, x + s, y + s], fill=(*AMBER, 190), outline=(*INK, 140))


def draw_counter_impact(layer, f, cfg):
    """Counter blow (f70..f90): jagged impact star + partial shock arcs + erupting rock slabs."""
    if not (70 <= f <= 90):
        return
    d = ImageDraw.Draw(layer, "RGBA")
    cx, cy = cfg["contact2"]
    # erupting rock slabs driven up by the staff strike
    slabs = [(-175, 150, 60, -46), (25, 235, 30, 40), (185, 175, 55, 62)]
    for gx, hmax, peak_dx, lean in slabs:
        grow = ease(min(1.0, max(0.0, (f - 70) / 6.0)))
        h = hmax * grow
        if h < 8:
            continue
        bx = cx + gx
        base_y = 1020
        pL = (bx - 105, base_y)
        pR = (bx + 95, base_y)
        peak = (bx + peak_dx + lean, base_y - h)
        shR = (bx + peak_dx + 96 + lean * 0.6, base_y - h * 0.52)
        shL = (bx + peak_dx - 74, base_y - h * 0.40)
        d.polygon([pL, shL, peak, pR], fill=(*AMBER_HOT, 250), outline=(*INK, 255))
        d.polygon([peak, shR, pR], fill=(122, 82, 44, 250), outline=(*INK, 255))
        d.line([shL, peak, shR], fill=(*INK, 255), width=6)
        d.line([pL, shL, peak], fill=(*CREAM, 235), width=5)
    age = f - 71
    if 0 <= age <= 8:
        bump = 1.0 + 0.12 * (age % 2) + 0.04 * age
        # jagged two-colour impact star at the staff tip
        d.polygon(star_poly(cx, cy, 226 * bump, 96 * bump, 16, rot=0.2 + 0.1 * age), fill=(*AMBER, 250), outline=(*INK, 255))
        d.polygon(star_poly(cx, cy, 140 * bump, 60 * bump, 12, rot=0.5 + 0.08 * age), fill=(*WHITE, 255))
        d.polygon(star_poly(cx, cy, 72 * bump, 30 * bump, 8, rot=0.1), fill=(*CREAM, 255), outline=(*INK, 255))
        # radial speed wedges behind the star
        r = random.Random(717 + age)
        for i in range(18):
            a = r.uniform(-1.15, 1.15)
            r0 = r.uniform(230, 420) * bump
            r1 = r0 + r.uniform(150, 520)
            w = math.radians(r.uniform(1.2, 4.0))
            d.polygon([(cx + math.cos(a - w) * r0, cy + math.sin(a - w) * r0),
                       (cx + math.cos(a + w) * r0, cy + math.sin(a + w) * r0),
                       (cx + math.cos(a) * r1, cy + math.sin(a) * r1)], fill=(*(WHITE if i % 2 else AMBER), 230))
        # partial shock arcs (not closed rings)
        for k in range(2):
            rr = 150 + age * 42 + k * 60
            al = max(0, 235 - age * 28 - k * 40)
            if al > 10:
                d.arc([cx - rr, cy - rr * 0.7, cx + rr, cy + rr * 0.7], start=205 + k * 25, end=338 - k * 20,
                      fill=(*(WHITE if k == 0 else AMBER), al), width=22 - age * 2 - k * 4)


# --------------------------------------------------------------------------- camera
def camera(f, seg_start, kind, arg, local):
    """Returns (zoom, cx, cy, dx, dy) for the final affine pass."""
    z = 1.0
    cx, cy = W / 2, H / 2
    dx = dy = 0.0
    if f < 12:
        z = lerp(1.0, 1.05, ease(f / 12))
        cx, cy = 900, 600
    elif f < 30:
        t = (f - 12) / 18
        z = lerp(1.05, 1.14, ease(t))
        cx, cy = 900, 600
        if f >= 18 and f % 2 == 0:   # threes/twos tension shake
            amp = 1.5 + 4.0 * ((f - 18) / 12)
            dx, dy = math.sin(f * 2.1) * amp, math.cos(f * 1.7) * amp * 0.7
    elif f < 38:
        t = (f - 30) / 8
        z = lerp(1.16, 1.22, t)
        cx, cy = lerp(940, 1000, ease(t)), 590
        dx, dy = math.sin(f * 3.3) * 3, math.cos(f * 2.7) * 2
    elif f < 41:
        z = 1.34 if arg == 0 else 1.28
        cx, cy = CFG["contact1"]
        z *= 1.06 if local == 0 else 1.0
    elif f < 53:
        t = (f - 41) / 12
        z = lerp(1.24, 1.13, ease(t))
        cx, cy = lerp(1000, 930, ease(t)), 600
        amp = 24.0 * (1 - t) ** 2
        if f % 2 == 0:
            dx, dy = math.sin(f * 1.9) * amp, math.cos(f * 2.3) * amp * 0.85
    elif f < 61:
        t = (f - 53) / 8
        z = lerp(1.10, 1.15, ease(t))
        cx, cy = 930, 610
    elif f < 71:
        t = (f - 61) / 10
        z = lerp(1.15, 1.20, ease(t))
        cx, cy = 960, 600
        if f >= 65:
            amp = lerp(2, 8, (f - 65) / 5)
            dx, dy = math.sin(f * 2.6) * amp, math.cos(f * 2.0) * amp * 0.7
    elif f < 87:
        t = (f - 71) / 16
        z = lerp(1.26, 1.16, ease(min(1, t * 2)))
        cx, cy = lerp(1050, 980, ease(min(1, t * 2))), 590
        amp = 20.0 * max(0.0, 1 - t) ** 2
        if f < 77 or f % 2 == 0:
            dx, dy = math.sin(f * 2.1) * amp, math.cos(f * 2.5) * amp * 0.8
    elif f < 97:
        t = (f - 87) / 10
        z = lerp(1.14, 1.06, ease(t))
        cx, cy = 940, 600
    else:
        t = (f - 97) / 23
        z = lerp(1.06, 1.00, ease(t))
        cx, cy = 930, 600
    return z, cx, cy, dx, dy


def apply_camera(img, z, cx, cy, dx, dy, interior):
    if abs(z - 1.0) < 1e-4 and abs(dx) < 0.01 and abs(dy) < 0.01:
        return img
    # output (x,y) -> source coords
    a = 1.0 / z
    ox = cx - (W / 2) * a - dx
    oy = cy - (H / 2) * a - dy
    return img.transform((W, H), Image.AFFINE, (a, 0, ox, 0, a, oy), resample=Image.Resampling.BICUBIC)


# --------------------------------------------------------------------------- smears
def draw_smear_back(layer, f, kind, poses, cfg, scale):
    """Ghosted poses behind the main figure during smear frames."""
    d = ImageDraw.Draw(layer, "RGBA")
    if kind in ("launch", "launch2"):
        pasted(layer, poses[3], cfg, scale, ghost_alpha=0.38, dx=-90, dy=4)
        pasted(layer, poses[4], cfg, scale, ghost_alpha=0.50, dx=95, dy=0)
        if kind == "launch2":
            pasted(layer, poses[4], cfg, scale, ghost_alpha=0.32, dx=170, dy=-4)
    elif kind == "sweep":
        pasted(layer, poses[6], cfg, scale, ghost_alpha=0.42, dx=-50, dy=6)
        pasted(layer, poses[7], cfg, scale, ghost_alpha=0.52, dx=70, dy=2)
    elif kind == "rise":
        pasted(layer, poses[7], cfg, scale, ghost_alpha=0.40, dx=-40, dy=8)
        pasted(layer, poses[8], cfg, scale, ghost_alpha=0.52, dx=80, dy=-8)
        pasted(layer, poses[8], cfg, scale, ghost_alpha=0.30, dx=150, dy=-22)


def draw_smear_front(layer, f, kind, local, poses, cfg, scale):
    """The drawn smear strokes in front of the figure (crescents + streak band)."""
    d = ImageDraw.Draw(layer, "RGBA")
    bx, by = cfg["base_x"] + 180, cfg["base_y"] - 420
    if kind in ("launch", "launch2"):
        off = local * 46
        # big horizontal smear crescent sweeping toward the contact point
        cx1, cy1 = cfg["contact1"][0] - 60 + off, cfg["contact1"][1] - 70
        pts = arc_pts(cx1 - 330, cy1 + 250, 560 - off, 300, 285, 352, 26)
        taper_stroke(d, pts, 130 - local * 30, 14, (*WHITE, 235))
        taper_stroke(d, pts, 62 - local * 16, 6, (*AMBER, 235))
        pts2 = arc_pts(cx1 - 360, cy1 + 300, 500 - off, 250, 292, 345, 24)
        taper_stroke(d, pts2, 52, 8, (*CREAM, 215))
        # ink streak wedges along the thrust line
        r = random.Random(88 + local)
        for k in range(7):
            y = cy1 + r.uniform(-120, 150)
            x0 = r.uniform(140, 520) - off
            x1 = x0 + r.uniform(330, 780)
            taper_stroke(d, [(x0, y), (x1, y + r.uniform(-10, 10))], r.uniform(14, 34), 2, (*INK, 200))
    elif kind == "sweep":
        off = local * 40
        # low wide arc sweep from right front around the figure to the left
        pts = arc_pts(cfg["base_x"] + 220, cfg["base_y"] - 190, 500 - off, 190, 12, 168, 30)
        taper_stroke(d, pts, 110 - local * 24, 16, (*WHITE, 232))
        taper_stroke(d, pts, 56, 8, (*AMBER, 230))
        pts2 = arc_pts(cfg["base_x"] + 240, cfg["base_y"] - 150, 560 - off, 150, 20, 155, 28)
        taper_stroke(d, pts2, 40, 6, (*CREAM, 210))
    elif kind == "rise":
        off = local * 40
        # rising slash arc from low front to high right
        cx1, cy1 = cfg["base_x"] + 420 + off, cfg["base_y"] - 300
        pts = arc_pts(cx1, cy1, 430 - off, 430, 96, 14, 26)
        taper_stroke(d, pts, 118 - local * 26, 12, (*WHITE, 236))
        taper_stroke(d, pts, 58, 6, (*AMBER, 232))
        pts2 = arc_pts(cx1 - 30, cy1 + 40, 480 - off, 380, 100, 20, 24)
        taper_stroke(d, pts2, 42, 6, (*CREAM, 214))


# --------------------------------------------------------------------------- impact frames
def impact_frame(style, local, poses, cfg, scale):
    """Two-colour theatrical impact frames. style 0: ink bg / white + amber figure.
    style 1: white bg / ink + amber + teal splash (boiling on local=0,1)."""
    cx, cy = cfg["contact1"]
    bump = 1.0 + 0.14 * local
    im = Image.new("RGBA", (W, H), (*INK, 255) if style == 0 else (*WHITE, 255))
    d = ImageDraw.Draw(im, "RGBA")
    # radial burst rays from the contact point
    r = random.Random(300 + style * 10 + local)
    n_rays = 26 if style == 0 else 30
    for i in range(n_rays):
        a = r.uniform(0, 6.283)
        r0 = r.uniform(160, 420) * bump
        r1 = r.uniform(700, 1500) * bump
        w = math.radians(r.uniform(1.2, 5.0))
        p1 = (cx + math.cos(a - w) * r0, cy + math.sin(a - w) * r0)
        p2 = (cx + math.cos(a + w) * r0, cy + math.sin(a + w) * r0)
        p3 = (cx + math.cos(a) * r1, cy + math.sin(a) * r1)
        col = (AMBER if i % 3 else (WHITE if style == 0 else INK))
        d.polygon([p1, p2, p3], fill=(*col, 240))
    # background horizontal band shards
    for i in range(9):
        y = r.uniform(60, H - 60)
        h = r.uniform(8, 46)
        x0 = r.uniform(-100, W * 0.4)
        x1 = r.uniform(W * 0.55, W + 100)
        col = (AMBER if style == 0 else TEAL)
        d.polygon([(x0, y), (x1, y + r.uniform(-20, 20)), (x1, y + h), (x0, y + h + r.uniform(-16, 16))],
                  fill=(*col, 60 if style == 0 else 90))
    # big jagged impact star behind the figure
    star_col = AMBER if style == 0 else AMBER
    core_col = WHITE if style == 0 else INK
    d.polygon(star_poly(cx, cy, 360 * bump, 150 * bump, 16, rot=0.2 + local * 0.4), fill=(*star_col, 255))
    d.polygon(star_poly(cx, cy, 210 * bump, 92 * bump, 12, rot=0.45 + local * 0.3), fill=(*core_col, 255))
    # splash shard silhouettes (hard shapes)
    for i in range(22):
        a = r.uniform(-3.4, 0.4)
        dist = r.uniform(230, 760) * bump
        x, y = cx + math.cos(a) * dist, cy + math.sin(a) * dist * 0.72
        s = r.uniform(14, 56)
        rot = r.uniform(0, 6.3)
        kind = i % 3
        if kind == 0:  # droplet
            pts = [(x + s * 1.25 * math.cos(rot), y + s * 0.8 * math.sin(rot)),
                   (x + s * 0.5 * math.cos(rot + 1.2), y + s * 1.1 * math.sin(rot + 1.2)),
                   (x + s * 1.25 * math.cos(rot + 3.14), y + s * 0.8 * math.sin(rot + 3.14)),
                   (x + s * 0.5 * math.cos(rot - 1.2), y + s * 1.1 * math.sin(rot - 1.2))]
        elif kind == 1:  # cube shard
            pts = [(x + s * math.cos(rot + q * math.pi / 2), y + s * math.sin(rot + q * math.pi / 2)) for q in range(4)]
        else:  # splash spike
            pts = [(x + s * 2.0 * math.cos(rot), y + s * 0.9 * math.sin(rot)),
                   (x - s * 0.6 * math.cos(rot) - s * 0.9 * math.sin(rot), y - s * 0.6 * math.sin(rot) + s * 0.9 * math.cos(rot)),
                   (x - s * 0.6 * math.cos(rot) + s * 0.9 * math.sin(rot), y - s * 0.6 * math.sin(rot) - s * 0.9 * math.cos(rot))]
        fill = [AMBER, WHITE if style == 0 else TEAL, TEAL if style == 0 else INK][i % 3]
        d.polygon(pts, fill=(*fill, 250), outline=(*INK, 250))
    # silhouette of Son Tinh (thrust pose) in the opposite ink
    sil = pasted(im, poses[4], cfg, scale, tint=(WHITE if style == 0 else INK))
    # re-outline: paste a slightly larger bright offset behind? keep flat two-colour silhouette
    # white/ink flash band across the impact point
    band = [(cx - 900, cy - 26), (cx + 900, cy + 18), (cx + 900, cy + 54), (cx - 900, cy + 6)]
    if style == 0:
        d.polygon(band, fill=(*WHITE, 235))
        d.polygon([(cx - 900, cy - 60), (cx + 900, cy - 14), (cx + 900, cy - 30), (cx - 900, cy - 76)], fill=(*AMBER, 235))
    else:
        d.polygon(band, fill=(*INK, 235))
        d.polygon([(cx - 900, cy - 60), (cx + 900, cy - 14), (cx + 900, cy - 30), (cx - 900, cy - 76)], fill=(*AMBER, 235))
    return im


# --------------------------------------------------------------------------- frame renderer
def render_frame(f, poses, bg, cfg, scale):
    start, length, kind, arg, local = seg_at(f)
    if kind == "impact":
        img = impact_frame(arg, local, poses, cfg, scale)
        cam = camera(f, start, kind, arg, local)
        img = apply_camera(img.convert("RGB"), *cam, None).convert("RGBA")
        return img.convert("RGB")

    stage = bg.copy().convert("RGBA")
    # 0) drifting wind streaks / amber motes
    draw_ambient(stage, f, cfg)
    # 1) speed / wind lines behind everything
    draw_motion_lines(stage, f, cfg, seed=f)

    # 2) water spear and splash behind figure
    head = draw_water_spear(stage, f, cfg)
    draw_splash(stage, f, cfg)
    draw_contact_shadow(stage, f, cfg)

    # 3) smear ghosts behind figure
    if kind == "smear":
        draw_smear_back(stage, f, arg, poses, cfg, scale)

    # 4) the figure
    if kind == "pose":
        dx = dy = 0
        if f >= 34 and f < 38:  # thrust on ones: 1-2 px vibration
            dx = [-3, 2, -1, 3][f - 34]
            dy = [2, -2, 1, -1][f - 34]
        if f in (67, 68):  # rising strike on ones: two distinct lunge drawings
            dx, dy = ((12, -7) if f == 67 else (-5, 3))
        pasted(stage, poses[arg], cfg, scale, dx=dx, dy=dy)

    # 5) smears in front of the figure
    if kind == "smear":
        draw_smear_front(stage, f, arg, local, poses, cfg, scale)

    # 6) front effects
    draw_ground_dust(stage, f, cfg)
    draw_counter_impact(stage, f, cfg)
    draw_cubes_phase(stage, f, cfg)
    draw_particles(stage, f, 41, DROPS_IMPACT, G_IMPACT, DROP_COLS, fade_frames=18)
    draw_particles(stage, f, 30, DROPS_LAUNCH, G_LAUNCH, DROP_COLS, fade_frames=14)
    draw_particles(stage, f, 71, DROPS_COUNTER, G_COUNTER, DROP_COLS, fade_frames=20)

    # 7) camera + subtle warm/cool colour grade across the exchange
    cam = camera(f, start, kind, arg, local)
    out = apply_camera(stage.convert("RGB"), *cam, None)
    grade = np.asarray(out, np.float32)
    if f < 38:
        grade = grade * np.array([1.05, 1.00, 0.93], np.float32)       # amber dusk heat
    elif f < 53:
        grade = grade * np.array([0.97, 1.01, 1.05], np.float32)       # storm teal after the clash
    else:
        grade = grade * np.array([1.00, 1.01, 1.02], np.float32)
    out = Image.fromarray(np.clip(grade, 0, 255).astype(np.uint8), "RGB")

    # 8) fade in (first frames) and fade out at the very end
    if f < 3:
        k = [0.55, 0.82, 1.0][f]
        out = Image.fromarray((np.asarray(out, np.float32) * k).astype(np.uint8), "RGB")
    if f >= 114:
        k = max(0.0, 1.0 - (f - 113) / 7.0)
        arr = (np.asarray(out, np.float32) * k).astype(np.uint8)
        out = Image.fromarray(arr, "RGB")
    return out


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--sheet", default=str(ROOT / "look" / "sprite-grid-son-tinh.png"))
    ap.add_argument("--out", default=str(ROOT / "test" / "sakuga.mp4"))
    ap.add_argument("--preview", action="store_true", help="only write the pose preview sheet")
    ap.add_argument("--stills", default="", help="comma list of frame numbers to write as PNG")
    ap.add_argument("--crf", default="15")
    a = ap.parse_args()

    poses = slice_poses(a.sheet, preview=True)
    print("poses:", [(p["idx"] + 1, p["w"], p["h"], round(p["foot_x"])) for p in poses])
    if a.preview:
        return
    bg = Image.open(CFG["bg"]).convert("RGB")
    if bg.size != (W, H):
        bg = bg.resize((W, H), Image.Resampling.LANCZOS)
    # darken the plate a little so the cel figure and effects read cleanly
    bg = Image.fromarray((np.asarray(bg, np.float32) * 0.86).clip(0, 255).astype(np.uint8), "RGB")
    # scale from the guard pose height
    scale = CFG["fig_h"] / poses[0]["h"]

    stills_dir = ROOT / "test" / "sakuga"
    stills_dir.mkdir(parents=True, exist_ok=True)
    if a.stills:
        for s in [int(x) for x in a.stills.split(",") if x.strip()]:
            render_frame(s, poses, bg, CFG, scale).save(stills_dir / f"still-{s:03d}.png")
            print("still", s)

    out = Path(a.out)
    out.parent.mkdir(parents=True, exist_ok=True)
    cmd = ["ffmpeg", "-y", "-v", "error", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}", "-r", str(FPS),
           "-i", "-", "-c:v", "libx264", "-pix_fmt", "yuv420p", "-crf", str(a.crf), "-preset", "medium",
           "-movflags", "+faststart", str(out)]
    proc = subprocess.Popen(cmd, stdin=subprocess.PIPE)
    for f in range(NF):
        fr = render_frame(f, poses, bg, CFG, scale)
        proc.stdin.write(fr.tobytes())
    proc.stdin.close()
    rc = proc.wait()
    if rc != 0:
        raise SystemExit(f"ffmpeg failed: {rc}")
    print("wrote", out, "frames", NF, "dur", NF / FPS)


if __name__ == "__main__":
    main()
