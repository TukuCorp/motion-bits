"""Intact-panel ink shot builder (tgink-s04 helper, replaces cutout builder).

Per caller amendment: panel kept whole as ONE layer. No polygon cutouts,
no inpainted plate, no per-subject parallax on panel pixels. Motion = camera
move on the whole crop-cover panel + overlay sprites (ignite / puff /
burnoff), drifting mist bands & puff layers, ink particles, and a subtle
brightness/wash grade move. Overlay parallax applies only to mist/particle
overlays, never to panel subjects.

Usage:
  python -X utf8 build_intact.py --config <shot>.config.json --out <shot>.mp4 --keyframes <dir> --keyframe-prefix <beat>

Config coords are fractions of the ORIGINAL panel; helper converts through
the crop-cover transform. Camera centres are clamped to the legal range so
no black border can be sampled.
"""
import argparse
import json
import os
import subprocess

import cv2
import numpy as np


def smoothstep(a, b, x):
    if b <= a:
        return 1.0 if x >= b else 0.0
    t = float(min(1.0, max(0.0, (x - a) / (b - a))))
    return t * t * (3.0 - 2.0 * t)


def ease_in_out(t):
    return t * t * (3.0 - 2.0 * t)


def radial_sprite(size, color_bgr, seed=None):
    r = size // 2
    y, x = np.mgrid[0:size, 0:size]
    d = np.sqrt((x - r) ** 2 + (y - r) ** 2) / max(r, 1)
    fall = np.clip(1.0 - d, 0.0, 1.0) ** 2.2
    if seed is not None:
        rng = np.random.default_rng(int(seed))
        noise = rng.random((12, 12)).astype(np.float32)
        noise = cv2.resize(noise, (size, size), interpolation=cv2.INTER_CUBIC)
        noise = cv2.GaussianBlur(noise, (0, 0), max(2, size // 40))
        noise = noise / (noise.max() + 1e-6)
        fall = fall * (0.45 + 0.55 * noise)
    sprite = np.zeros((size, size, 4), dtype=np.float32)
    sprite[:, :, 0], sprite[:, :, 1], sprite[:, :, 2] = color_bgr
    sprite[:, :, 3] = fall * 255.0
    return sprite


def paste_add(canvas, sprite, cx, cy, alpha_scale):
    size = sprite.shape[0]
    r = size // 2
    x0, y0 = int(cx - r), int(cy - r)
    x1, y1 = x0 + size, y0 + size
    h, w = canvas.shape[:2]
    sx0, sy0 = max(0, -x0), max(0, -y0)
    sx1, sy1 = size - max(0, x1 - w), size - max(0, y1 - h)
    dx0, dy0 = max(0, x0), max(0, y0)
    dx1, dy1 = dx0 + (sx1 - sx0), dy0 + (sy1 - sy0)
    if sx1 <= sx0 or sy1 <= sy0 or dx1 <= dx0 or dy1 <= dy0:
        return
    spr = sprite[sy0:sy1, sx0:sx1]
    a = (spr[:, :, 3:4] / 255.0) * float(alpha_scale)
    region = canvas[dy0:dy1, dx0:dx1].astype(np.float32)
    canvas[dy0:dy1, dx0:dx1] = (spr[:, :, :3] * a + region * (1.0 - a)).astype(np.uint8)


def mist_band(w, h, y_center, band_h, alpha, rng):
    low = rng.random((10, 60)).astype(np.float32)
    low = cv2.GaussianBlur(low, (0, 0), 3)
    noise = cv2.resize(low, (w, band_h), interpolation=cv2.INTER_CUBIC)
    noise = cv2.GaussianBlur(noise, (0, 0), 6)
    noise = noise / (noise.max() + 1e-6)
    env_x = np.sin(np.linspace(0, np.pi, w)) ** 0.7
    env_y = np.sin(np.linspace(0, np.pi, band_h)) ** 1.4
    a = noise * env_x[None, :] * env_y[:, None] * alpha
    band = np.ones((band_h, w, 3), dtype=np.float32) * np.array([238.0, 240.0, 242.0], dtype=np.float32)
    out = np.zeros((h, w, 4), dtype=np.float32)
    y0 = int(y_center * h - band_h / 2)
    y0 = max(0, min(h - band_h, y0))
    out[y0:y0 + band_h, :, :3] = band
    out[y0:y0 + band_h, :, 3] = a * 255.0
    return out


def mist_puff_layer(w, h, md, rng):
    mask = np.zeros((h, w), dtype=np.float32)
    cy = float(md["y"]) * h
    band_h = float(md.get("height_px", 160))
    for _ in range(int(md.get("puffs", 26))):
        cx = rng.uniform(-0.05, 1.05) * w
        cyy = cy + rng.uniform(-band_h / 2, band_h / 2)
        rx = int(rng.uniform(140, 380))
        ry = int(rng.uniform(22, 64))
        cv2.ellipse(mask, (int(cx), int(cyy)), (rx, ry), 0, 0, 360, 1.0, -1)
    mask = cv2.GaussianBlur(mask, (0, 0), 18)
    alpha = np.clip(mask * float(md.get("alpha", 0.4)) * 1.5, 0, 1)
    env_x = np.sin(np.linspace(0, np.pi, w)) ** 0.5
    alpha = alpha * env_x[None, :]
    tint = np.array(md.get("tint_bgr", [214, 220, 224]), dtype=np.float32)
    out = np.zeros((h, w, 4), dtype=np.float32)
    out[:, :, :3] = tint
    out[:, :, 3] = alpha * 255.0
    return out


def sprite_alpha(sp, frac):
    mode = sp.get("mode", "ignite")
    start = float(sp.get("start", 0.1))
    end = float(sp.get("end", 0.6))
    peak = float(sp.get("peak_alpha", 0.8))
    base = float(sp.get("base_alpha", 0.0))
    if mode == "burnoff":
        return peak * (1.0 - smoothstep(start, end, frac)) + base * smoothstep(start, end, frac)
    if mode == "puff":
        rise_end = start + 0.35 * max(end - start, 1e-6)
        bump = smoothstep(start, rise_end, frac) * (1.0 - smoothstep(rise_end, end, frac))
        return peak * bump + base
    ign = smoothstep(start, end, frac)
    return base + (peak - base) * ign, ign


def build(cfg_path, out_path, keyframe_dir, keyframe_prefix):
    with open(cfg_path, encoding="utf-8") as f:
        cfg = json.load(f)
    sb_root = os.path.abspath(os.path.join(os.path.dirname(cfg_path), cfg.get("root_rel_to_config", "../../..")))
    panel_path = cfg["panel"]
    if not os.path.isabs(panel_path):
        panel_path = os.path.join(sb_root, panel_path)
    panel = cv2.imread(panel_path, cv2.IMREAD_COLOR)
    if panel is None:
        raise SystemExit("panel not found: " + panel_path)
    ph, pw = panel.shape[:2]
    W = int(cfg.get("width", 1920))
    H = int(cfg.get("height", 1080))
    fps = int(cfg.get("fps", 30))
    dur = float(cfg["duration"])
    n_frames = int(round(dur * fps))

    # Crop-cover: scale to fill 1920x1080, centre-crop (no stretch, no black bars).
    scale = max(W / pw, H / ph)
    sw, sh = int(round(pw * scale)), int(round(ph * scale))
    resized = cv2.resize(panel, (sw, sh), interpolation=cv2.INTER_LANCZOS4)
    cx0, cy0 = (sw - W) // 2, (sh - H) // 2
    panel_big = resized[cy0:cy0 + H, cx0:cx0 + W].copy()

    def to_canvas(x, y):
        return (float(x) * sw - cx0, float(y) * sh - cy0)

    # Overlays (drawn on the intact panel, before camera warp).
    rng = np.random.default_rng(int(cfg.get("seed", 6)))
    mists = []
    for md in cfg.get("mist_bands", []):
        band = mist_band(W, H, float(md["y"]), int(md["height_px"]), float(md["alpha"]), rng)
        mists.append((band, float(md.get("depth", 0.7)), float(md.get("drift_x_px", 0.0)), float(md.get("drift_y_px", 0.0))))
    mist_layers = []
    for md in cfg.get("mist_layers", []):
        mrng = np.random.default_rng(int(md.get("seed", 21)))
        layer = mist_puff_layer(W, H, md, mrng)
        mist_layers.append((layer, float(md.get("depth", 0.8)), float(md.get("drift_x_px", 0.0)), float(md.get("drift_y_px", 0.0))))

    # Sprites. Feature-attached sprites keep depth 0 (panel moves as one).
    sprites = []
    for sp in cfg.get("sprites", []):
        r_px = int(sp["radius_px"])
        seed = sp.get("seed")
        main = radial_sprite(r_px * 2, tuple(sp["color_bgr"]), seed)
        halo = None
        hs = float(sp.get("halo_scale", 0) or 0)
        if hs > 1.0:
            halo = radial_sprite(int(r_px * 2 * hs), tuple(sp["color_bgr"]), seed)
        dim = None
        if float(sp.get("dim_alpha", 0.0)) > 0:
            dim = radial_sprite(r_px * 2, tuple(sp.get("dim_color_bgr", [26, 34, 32])), None)
        sprites.append((sp, main, halo, dim))

    particles = []
    pcfg = cfg.get("particles", {}) or {}
    if pcfg:
        prng = np.random.default_rng(int(cfg.get("seed", 6)) + 1)
        for _ in range(int(pcfg.get("count", 0))):
            particles.append((float(prng.uniform(0.03, 0.97)), float(prng.uniform(0.35, 0.85)),
                              float(prng.uniform(1.0, 3.2)), float(prng.uniform(-14, 20)), float(prng.uniform(-26, -6))))

    grain_rng = np.random.default_rng(11)
    grain = (0.965 + grain_rng.random((H, W, 1)).astype(np.float32) * 0.06)
    yy, xx = np.mgrid[0:H, 0:W]
    dist = np.sqrt(((xx - W / 2) / (W / 2)) ** 2 + ((yy - H / 2) / (H / 2)) ** 2)
    vig = 1.0 - float(cfg.get("vignette", 0.16)) * np.clip(dist - 0.55, 0, None) ** 1.6
    vig = vig[:, :, None].astype(np.float32)

    cam = cfg["camera"]
    par = cfg.get("parallax", {"dx_px": -12.0, "dy_px": 12.0})
    grade = cfg.get("grade", {}) or {}
    key_fracs = [0.08, 0.30, 0.50, 0.70, 0.92]
    key_frames = {int(round(f * (n_frames - 1))) for f in key_fracs}
    if keyframe_dir:
        os.makedirs(keyframe_dir, exist_ok=True)
    os.makedirs(os.path.dirname(os.path.abspath(out_path)), exist_ok=True)
    cmd = ["ffmpeg", "-y", "-v", "error", "-f", "rawvideo", "-pix_fmt", "bgr24",
           "-s", "%dx%d" % (W, H), "-r", str(fps), "-i", "-",
           "-an", "-c:v", "libx264", "-preset", "medium", "-crf", "16",
           "-pix_fmt", "yuv420p", "-movflags", "+faststart", out_path]
    proc = subprocess.Popen(cmd, stdin=subprocess.PIPE)

    def warp_translate(img, dx, dy):
        m = np.float32([[1, 0, dx], [0, 1, dy]])
        return cv2.warpAffine(img, m, (W, H), flags=cv2.INTER_LINEAR,
                              borderMode=cv2.BORDER_CONSTANT, borderValue=(0, 0, 0, 0))

    for frame in range(n_frames):
        frac = frame / max(n_frames - 1, 1)
        p = ease_in_out(frac)
        comp = panel_big.astype(np.float32)
        for band, depth, drift_x, drift_y in mists:
            dx = float(par["dx_px"]) * depth * p + drift_x * frac
            dy = float(par["dy_px"]) * depth * p + drift_y * frac
            shifted = warp_translate(band, dx, dy)
            a = shifted[:, :, 3:4] / 255.0
            comp = shifted[:, :, :3] * a + comp * (1.0 - a)
        for layer_rgba, depth, drift_x, drift_y in mist_layers:
            dx = float(par["dx_px"]) * depth * p + drift_x * frac
            dy = float(par["dy_px"]) * depth * p + drift_y * frac
            shifted = warp_translate(layer_rgba, dx, dy)
            a = shifted[:, :, 3:4] / 255.0
            comp = shifted[:, :, :3] * a + comp * (1.0 - a)
        comp_u8 = np.clip(comp, 0, 255).astype(np.uint8)

        for sp, main, halo, dim in sprites:
            mode = sp.get("mode", "ignite")
            res = sprite_alpha(sp, frac)
            if mode == "ignite":
                alpha, ign = res
                dim_a = float(sp.get("dim_alpha", 0.0)) * (1.0 - ign)
            else:
                alpha, dim_a = res, 0.0
            if alpha <= 0.003 and dim_a <= 0.003:
                continue
            x = float(sp["x"])
            y = float(sp["y"])
            if "x1" in sp or "y1" in sp:
                mv = smoothstep(float(sp.get("start", 0.1)), float(sp.get("end", 0.6)), frac)
                x += (float(sp.get("x1", x)) - x) * mv
                y += (float(sp.get("y1", y)) - y) * mv
            cx, cy = to_canvas(x, y)
            depth = float(sp.get("depth", 0.0))
            cx += float(par["dx_px"]) * depth * p
            cy += float(par["dy_px"]) * depth * p
            if dim is not None and dim_a > 0.01:
                paste_add(comp_u8, dim, cx, cy, dim_a)
            if halo is not None:
                paste_add(comp_u8, halo, cx, cy, alpha * float(sp.get("halo_alpha", 0.45)))
            paste_add(comp_u8, main, cx, cy, alpha)

        if particles:
            overlay = np.zeros((H, W, 3), dtype=np.uint8)
            for (px, py, rad, vx, vy) in particles:
                ccx = int((px * W + vx * frac) % W)
                ccy = int(py * H + vy * frac)
                if 0 <= ccy < H:
                    cv2.circle(overlay, (ccx, ccy), max(1, int(rad)), (38, 36, 34), -1, cv2.LINE_AA)
            blur = cv2.GaussianBlur(overlay, (5, 5), 0)
            maskp = (blur.max(axis=2, keepdims=True).astype(np.float32) / 255.0) * 0.35
            comp_u8 = (blur.astype(np.float32) * maskp + comp_u8.astype(np.float32) * (1.0 - maskp)).astype(np.uint8)

        # Camera on the whole intact panel; centre clamped to legal range.
        zoom = float(cam["zoom0"]) + (float(cam["zoom1"]) - float(cam["zoom0"])) * p
        cx_n = float(cam["center0"][0]) + (float(cam["center1"][0]) - float(cam["center0"][0])) * p
        cy_n = float(cam["center0"][1]) + (float(cam["center1"][1]) - float(cam["center0"][1])) * p
        src_cx, src_cy = to_canvas(cx_n, cy_n)
        half = 0.5 / zoom
        src_cx = min(max(src_cx, half * W), (1.0 - half) * W) if zoom > 1.0 else W / 2.0
        src_cy = min(max(src_cy, half * H), (1.0 - half) * H) if zoom > 1.0 else H / 2.0
        m = np.float32([[zoom, 0, W / 2 - zoom * src_cx], [0, zoom, H / 2 - zoom * src_cy]])
        frame_bgr = cv2.warpAffine(comp_u8, m, (W, H), flags=cv2.INTER_LINEAR,
                                   borderMode=cv2.BORDER_CONSTANT, borderValue=(0, 0, 0, 0))
        # Grade move (screen space): brightness + wash fade.
        if grade:
            gp = smoothstep(float(grade.get("start", 0.0)), float(grade.get("end", 0.6)), frac)
            bright = float(grade.get("brightness_from", 1.0)) + (float(grade.get("brightness_to", 1.0)) - float(grade.get("brightness_from", 1.0))) * gp
            wash_a = float(grade.get("wash_alpha_from", 0.0)) + (float(grade.get("wash_alpha_to", 0.0)) - float(grade.get("wash_alpha_from", 0.0))) * gp
            wash_col = np.array(grade.get("wash_color_bgr", [185, 190, 193]), dtype=np.float32)
            fb = frame_bgr.astype(np.float32) * bright
            frame_bgr = (fb * (1.0 - wash_a) + wash_col * wash_a)
        frame_bgr = (frame_bgr.astype(np.float32) * grain * vig)
        frame_bgr = np.clip(frame_bgr, 0, 255).astype(np.uint8)
        if frame in key_frames and keyframe_dir:
            idx = sorted(key_frames).index(frame) + 1
            kp = os.path.join(keyframe_dir, "%s_k%d.png" % (keyframe_prefix, idx))
            cv2.imwrite(kp, frame_bgr)
        proc.stdin.write(frame_bgr.tobytes())
        if frame % 30 == 0:
            print("frame %d/%d" % (frame + 1, n_frames), flush=True)
    proc.stdin.close()
    rc = proc.wait()
    if rc != 0:
        raise SystemExit("ffmpeg encode failed rc=%d" % rc)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--config", required=True)
    ap.add_argument("--out", required=True)
    ap.add_argument("--keyframes", default="")
    ap.add_argument("--keyframe-prefix", default="b00")
    args = ap.parse_args()
    build(args.config, args.out, args.keyframes or None, args.keyframe_prefix)
    print("wrote", args.out)


if __name__ == "__main__":
    main()
