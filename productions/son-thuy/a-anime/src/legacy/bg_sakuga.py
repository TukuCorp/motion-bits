"""Procedural giouache-style dusk background plate for test/sakuga.mp4.

Code-drawn (free) 1920x1080 plate: amber dusk bleeding into storm teal over the
Phong Chau delta. Uses only numpy + Pillow. Deterministic (seeded).
"""
import math
import random
from pathlib import Path

import numpy as np
from PIL import Image, ImageDraw, ImageFilter

W, H = 1920, 1080
OUT = Path(__file__).resolve().parent.parent / "test" / "bg_plate.png"
rng = random.Random(20261219)
nrng = np.random.default_rng(20261219)


def lerp(a, b, t):
    return a + (b - a) * t


def hex_rgb(h):
    h = h.lstrip("#")
    return np.array([int(h[i:i + 2], 16) for i in (0, 2, 4)], dtype=np.float32)


def vertical_gradient(stops):
    """stops: [(y_frac, '#hex'), ...] sorted by y."""
    ys = np.linspace(0, 1, H)
    out = np.zeros((H, 3), np.float32)
    for (y0, c0), (y1, c1) in zip(stops[:-1], stops[1:]):
        m = (ys >= y0) & (ys <= y1)
        t = (ys[m] - y0) / max(1e-6, y1 - y0)
        out[m] = (hex_rgb(c0)[None, :] * (1 - t[:, None]) + hex_rgb(c1)[None, :] * t[:, None])
    return np.repeat(out[:, None, :], W, axis=1)


def value_noise(h, w, scale, seed=0):
    r = np.random.default_rng(seed)
    gh, gw = max(2, h // scale + 2), max(2, w // scale + 2)
    g = r.random((gh, gw)).astype(np.float32)
    img = Image.fromarray((g * 255).astype(np.uint8)).resize((w, h), Image.Resampling.BICUBIC)
    return np.asarray(img, np.float32) / 255.0


def fbm(h, w, seed=0, octaves=5, base=180):
    acc = np.zeros((h, w), np.float32)
    amp, tot = 1.0, 0.0
    for o in range(octaves):
        acc += amp * value_noise(h, w, max(4, base >> o), seed + o * 17)
        tot += amp
        amp *= 0.55
    return acc / tot


def smoothstep(e0, e1, x):
    t = np.clip((x - e0) / (e1 - e0), 0, 1)
    return t * t * (3 - 2 * t)


def main():
    OUT.parent.mkdir(parents=True, exist_ok=True)
    # --- sky: amber dusk on the left, storm teal climbing on the right
    sky = vertical_gradient([
        (0.00, "#241a26"), (0.16, "#3a2430"), (0.30, "#6b3b34"),
        (0.42, "#c0623a"), (0.50, "#f0a13c"), (0.56, "#f7c268"),
        (0.60, "#e98f45"), (1.00, "#1d3a42"),
    ])
    yy, xx = np.mgrid[0:H, 0:W].astype(np.float32)
    u = xx / W
    v = yy / H
    # storm-teal wash sweeping in from right/top
    teal_mask = smoothstep(0.30, 0.98, u * 0.85 + (1 - v) * 0.45)
    teal_mask = np.clip(teal_mask * 1.15, 0, 1)
    storm = vertical_gradient([(0.0, "#0c1a22"), (0.25, "#12262e"), (0.5, "#1d3a42"), (1.0, "#0e2028")])
    # gouache cloud texture
    n1 = fbm(H, W, seed=3, octaves=5, base=240)
    n2 = fbm(H, W, seed=11, octaves=4, base=90)
    cloud_tex = 0.72 + 0.55 * (n1 - 0.5) + 0.25 * (n2 - 0.5)
    sky = sky * (1 - teal_mask[..., None]) + (storm * cloud_tex[..., None]) * teal_mask[..., None]
    # warm cloud streaks on the left sky
    warm_bank = smoothstep(0.46, 0.34, v) * smoothstep(1.0, 0.15, u)
    sky += np.array([70, 26, 10], np.float32) * (warm_bank * (n1 ** 1.8) * 1.1)[..., None]
    sky = np.clip(sky, 0, 255)

    # --- sun low on the left, behind the ridge gap
    sx, sy, sr = 0.235 * W, 0.50 * H, 92
    d = np.sqrt((xx - sx) ** 2 + (yy - sy) ** 2)
    glow = np.exp(-(d / (sr * 3.4)) ** 2)[..., None] * np.array([255, 190, 95], np.float32) * 0.62
    img = np.clip(sky + glow, 0, 255)
    disc = smoothstep(sr + 3, sr - 3, d)[..., None]
    img = img * (1 - disc) + np.array([255, 240, 200], np.float32) * disc

    # --- painted cloud bars
    cloud = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    cd = ImageDraw.Draw(cloud, "RGBA")
    for i in range(26):
        cx = rng.uniform(-0.05, 1.05) * W
        cy = rng.uniform(0.03, 0.42) * H
        cw = rng.uniform(220, 720)
        chh = rng.uniform(16, 54)
        warm = cx < 0.48 * W and cy > 0.16 * H
        if warm:
            col = rng.choice([(250, 165, 92), (224, 122, 69), (120, 66, 58)])
            a = rng.randint(60, 130)
        else:
            col = rng.choice([(20, 44, 54), (13, 30, 38), (95, 116, 113)])
            a = rng.randint(90, 170)
        for k in range(4):
            ox = rng.uniform(-cw * 0.3, cw * 0.3)
            oy = rng.uniform(-chh * 0.5, chh * 0.5)
            cd.ellipse([cx - cw / 2 + ox, cy - chh / 2 + oy, cx + cw / 2 + ox, cy + chh / 2 + oy],
                       fill=(*col, max(20, a - k * 18)))
    cloud = cloud.filter(ImageFilter.GaussianBlur(9))
    img = Image.alpha_composite(Image.fromarray(img.astype(np.uint8), "RGB").convert("RGBA"), cloud)

    # --- lightning fork in the teal right sky
    bolt = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    bd = ImageDraw.Draw(bolt, "RGBA")
    px, py = 0.80 * W, 0.0
    pts = [(px, py)]
    while py < 0.47 * H:
        px += rng.uniform(-46, 30)
        py += rng.uniform(26, 58)
        pts.append((px, py))
    bd.line(pts, fill=(235, 246, 250, 235), width=7, joint="curve")
    branch = [pts[4]]
    bx, by = pts[4]
    for _ in range(6):
        bx += rng.uniform(24, 70)
        by += rng.uniform(18, 44)
        branch.append((bx, by))
    bd.line(branch, fill=(215, 240, 246, 200), width=3, joint="curve")
    halo = bolt.filter(ImageFilter.GaussianBlur(16))
    img = Image.alpha_composite(img, halo)
    img = Image.alpha_composite(img, bolt)

    # --- karst ridge silhouettes (three depth layers)
    def ridge_layer(img_in, base_y, amp, seed, col_far, col_near, spikes, u0=0.0, u1=1.0, blur=0.8):
        layer = Image.new("RGBA", (W, H), (0, 0, 0, 0))
        ld = ImageDraw.Draw(layer, "RGBA")
        r = random.Random(seed)
        pts = [(u0 * W, H)]
        x = u0 * W
        while x <= u1 * W + 40:
            x += r.uniform(55, 135)
            if r.random() < spikes:
                h = amp * r.uniform(1.3, 2.4)
                w = r.uniform(40, 120)
                pts += [(x, base_y - h * 0.55), (x + w * 0.18, base_y - h), (x + w * 0.72, base_y - h * 0.94),
                        (x + w, base_y - h * 0.42)]
            else:
                pts.append((x, base_y - r.uniform(0, amp * 0.55)))
        pts += [(u1 * W, H)]
        ld.polygon(pts, fill=col_far)
        # lit rim facets on left faces of the karst towers
        for k in range(2, len(pts) - 1, 4):
            if k + 2 < len(pts):
                x0, y0 = pts[k]
                x1, y1 = pts[k + 1]
                x2, y2 = pts[k + 2]
                if y0 < base_y - amp * 0.35 and x0 < 0.62 * W:
                    ld.polygon([(x0, y0), (x1, y1), (x1 + 14, (y1 + y2) / 2 + 26), (x0 + 12, base_y)], fill=col_near)
        layer = layer.filter(ImageFilter.GaussianBlur(blur))
        return Image.alpha_composite(img_in, layer)

    img = ridge_layer(img, 0.585 * H, 120, 5, (52, 72, 82, 225), (150, 92, 64, 150), 0.34, 0.0, 1.0, blur=3.2)
    img = ridge_layer(img, 0.63 * H, 100, 9, (30, 52, 60, 240), (196, 116, 64, 140), 0.30, 0.0, 0.74, blur=1.9)
    img = ridge_layer(img, 0.685 * H, 70, 13, (18, 34, 42, 250), (215, 128, 68, 120), 0.22, 0.0, 0.52, blur=0.9)
    img = ridge_layer(img, 0.675 * H, 52, 17, (16, 32, 40, 250), (70, 104, 108, 80), 0.16, 0.52, 1.0, blur=2.4)

    # --- flooded delta water: lower third, mirror gradient + ripple strips
    base = np.asarray(img.convert("RGB"), np.float32)
    wy = int(0.69 * H)
    water = base.copy()
    xs_idx = np.arange(W)
    dark = np.array([10, 24, 32], np.float32)
    # mirrored reflection of the ridge and sky, wobbling horizontally row by row
    for y in range(wy, H):
        t = (y - wy) / (H - wy)
        src_y = int(max(0, wy - 10 - (y - wy) * 0.9))
        wob = (np.sin(y * 0.11 + np.sin(y * 0.037) * 2.2) * (4 + 30 * t)).astype(np.int32)
        refl = base[src_y][np.clip(xs_idx + wob, 0, W - 1)]
        water[y] = refl * 0.78 * (1 - 0.5 * t) + dark * (0.30 + 0.34 * t)
    # ripple strips: horizontal noise bands
    rows = np.repeat(nrng.random((H - wy, 1)).astype(np.float32), W, axis=1)
    ripple = fbm(H - wy, W, seed=41, octaves=3, base=26)
    bands = (np.sin((np.arange(H - wy)[:, None] * 0.55) + ripple * 9.0) * 0.5 + 0.5) * ripple
    water[wy:] += (bands[..., None] * np.array([70, 96, 96], np.float32)) * 0.55
    water[wy:wy + 4] = water[wy:wy + 4] * 0.4 + np.array([240, 190, 130], np.float32) * 0.15
    img = Image.fromarray(np.clip(water, 0, 255).astype(np.uint8), "RGB")

    # --- foreground silhouette: bamboo stakes + a thatched stilt roof at far left
    fg = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    fd = ImageDraw.Draw(fg, "RGBA")
    fd.polygon([(0, 0.86 * H), (70, 0.755 * H), (330, 0.72 * H), (410, 0.79 * H), (455, 0.86 * H)], fill=(16, 22, 26, 255))
    for i in range(7):
        x0 = 40 + i * 62
        fd.line([(x0, 0.725 * H), (x0 + 6, 0.66 * H)], fill=(16, 22, 26, 255), width=9)
    fd.rectangle([70, 0.80 * H, 330, 0.86 * H], fill=(20, 26, 28, 255))
    # fence stakes breaking the water right side
    for i in range(10):
        x0 = rng.uniform(0.62, 0.98) * W
        y0 = rng.uniform(0.80, 0.9) * H
        fd.line([(x0, y0), (x0 + rng.uniform(-14, 14), y0 - rng.uniform(45, 95))], fill=(14, 26, 30, 235), width=7)
    fg = fg.filter(ImageFilter.GaussianBlur(0.6))
    img = Image.alpha_composite(img.convert("RGBA"), fg)

    # --- foreground rocky causeway bank where Son Tinh stands (top edge ~y=1000)
    bank = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    bk = ImageDraw.Draw(bank, "RGBA")
    r = random.Random(909)
    top_pts = []
    x = -20
    while x <= W + 20:
        top_pts.append((x, 1012 + r.uniform(-8, 8) - 10 * math.sin(x / 260.0)))
        x += r.uniform(70, 140)
    bk.polygon(top_pts + [(W + 20, H + 10), (-20, H + 10)], fill=(44, 34, 26, 255))
    for i in range(len(top_pts) - 1):
        (x0, y0), (x1, y1) = top_pts[i], top_pts[i + 1]
        uu = (x0 + x1) / 2 / W
        col = (217, 165, 91) if uu < 0.45 else ((120, 104, 88) if uu < 0.7 else (78, 106, 112))
        bk.polygon([(x0, y0), (x1, y1), (x1, y1 + 12), (x0, y0 + 12)], fill=(*col, 235))
    for i in range(46):
        sx0 = r.uniform(0, W)
        sy0 = r.uniform(1026, H - 10)
        sw = r.uniform(40, 130)
        sh = r.uniform(10, 26)
        pts = [(sx0, sy0), (sx0 + sw * 0.7, sy0 - sh * 0.4), (sx0 + sw, sy0 + sh * 0.4), (sx0 + sw * 0.3, sy0 + sh * 0.8)]
        lit = sy0 < 1062 and sx0 < W * 0.55
        col = (58, 46, 34, 170) if not lit else (92, 68, 42, 170)
        bk.polygon(pts, fill=col, outline=(20, 22, 24, 170))
    for i in range(80):
        gx = r.uniform(0, W)
        gy = 1012 - 10 * math.sin(gx / 260.0) + r.uniform(-5, 4)
        for k in range(4):
            dxx = r.uniform(-12, 12)
            hgt = r.uniform(10, 34)
            col = (86, 108, 66) if gx < 0.5 * W else (50, 82, 86)
            bk.polygon([(gx + dxx - 3, gy + 2), (gx + dxx + dxx * 0.3, gy - hgt), (gx + dxx + 3, gy + 2)], fill=(*col, 235))
    bank = bank.filter(ImageFilter.GaussianBlur(0.5))
    img = Image.alpha_composite(img.convert("RGBA"), bank)

    # --- low mist ribbon across the mountain foot + brushy gouache modulation
    arr = np.asarray(img.convert("RGB"), np.float32)
    mist_band = np.exp(-((yy - 0.665 * H) / (0.028 * H)) ** 2) * (0.45 + 0.55 * fbm(H, W, seed=57, octaves=3, base=120))
    mist_col = np.array([170, 186, 182], np.float32) * np.array([0.95, 0.9, 0.92], np.float32)
    arr = arr * (1 - 0.30 * mist_band[..., None]) + mist_col * (0.30 * mist_band[..., None])
    brush = fbm(H, W, seed=21, octaves=4, base=110)
    brush2 = fbm(H, W, seed=33, octaves=3, base=34)
    arr *= (0.86 + 0.26 * brush + 0.10 * brush2)[..., None]
    # sun bloom on the left, kept out of the bank strip
    d_sun = np.sqrt((xx - sx) ** 2 + (yy - sy) ** 2)
    bloom = np.exp(-(d_sun / (sr * 2.8)) ** 2) * (1 - smoothstep(0.35, 0.95, u)) * smoothstep(1020, 930, yy)
    arr += bloom[..., None] * np.array([120, 68, 20], np.float32) * 0.5

    # --- subtle paper grain + vignette
    img = Image.fromarray(np.clip(arr, 0, 255).astype(np.uint8), "RGB")
    grain = fbm(H, W, seed=77, octaves=2, base=5) - 0.5
    arr = np.asarray(img, np.float32) + grain[..., None] * 12
    vx = (xx / W - 0.5) * 2
    vy = (yy / H - 0.5) * 2
    vig = 1 - 0.28 * np.clip((vx ** 2 + vy ** 2) ** 1.2, 0, 1)
    arr *= vig[..., None]
    Image.fromarray(np.clip(arr, 0, 255).astype(np.uint8), "RGB").save(OUT)
    print(OUT, Image.open(OUT).size)


if __name__ == "__main__":
    main()
