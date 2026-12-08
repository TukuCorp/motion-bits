"""Intact-panel shot renderer (tgink-s05 helper).

build_shot.py lacks: (a) intact-panel mode with no cutout/inpaint plate,
(b) moving tear highlight + reflection ripple rings + focus-pull rack on the
eye reflection, (c) brush-stroke sweep reveal. This helper implements those
as overlays/scripts-only; the panel is never cut, warped by parallax, or
inpainted. Camera (clamped zoom/pan) is applied to the composited frame,
exactly as in build_shot.py. Reads the per-shot configs in runs/ink/shots/.
"""
import argparse, json, os, subprocess
import cv2
import numpy as np


def smoothstep(a, b, x):
    if b <= a:
        return 1.0 if x >= b else 0.0
    t = float(min(1.0, max(0.0, (x - a) / (b - a))))
    return t * t * (3.0 - 2.0 * t)


def ease(t):
    return t * t * (3.0 - 2.0 * t)


def radial_sprite(size, bgr, peak=1.0):
    r = size // 2
    y, x = np.mgrid[0:size, 0:size]
    d = np.sqrt((x - r) ** 2 + (y - r) ** 2) / max(r, 1)
    fall = np.clip(1.0 - d, 0.0, 1.0) ** 2.2
    s = np.zeros((size, size, 4), dtype=np.float32)
    s[:, :, 0], s[:, :, 1], s[:, :, 2] = bgr
    s[:, :, 3] = fall * peak * 255.0
    return s


def paste(canvas, sprite, cx, cy, scale):
    size = sprite.shape[0]; r = size // 2
    x0, y0 = int(cx - r), int(cy - r); x1, y1 = x0 + size, y0 + size
    h, w = canvas.shape[:2]
    sx0, sy0 = max(0, -x0), max(0, -y0)
    sx1, sy1 = size - max(0, x1 - w), size - max(0, y1 - h)
    dx0, dy0 = max(0, x0), max(0, y0)
    dx1, dy1 = dx0 + (sx1 - sx0), dy0 + (sy1 - sy0)
    if sx1 <= sx0 or sy1 <= sy0 or dx1 <= dx0 or dy1 <= dy0:
        return
    spr = sprite[sy0:sy1, sx0:sx1]
    a = (spr[:, :, 3:4] / 255.0) * float(scale)
    reg = canvas[dy0:dy1, dx0:dx1].astype(np.float32)
    canvas[dy0:dy1, dx0:dx1] = (spr[:, :, :3] * a + reg * (1.0 - a)).astype(np.uint8)


def mist_puff_layer(W, H, md, rng):
    mask = np.zeros((H, W), dtype=np.float32)
    cy = float(md["y"]) * H; bh = float(md.get("height_px", 160))
    for _ in range(int(md.get("puffs", 26))):
        cx = rng.uniform(-0.05, 1.05) * W
        cyy = cy + rng.uniform(-bh / 2, bh / 2)
        rx = int(rng.uniform(140, 380)); ry = int(rng.uniform(22, 64))
        cv2.ellipse(mask, (int(cx), int(cyy)), (rx, ry), 0, 0, 360, 1.0, -1)
    mask = cv2.GaussianBlur(mask, (0, 0), 18)
    alpha = np.clip(mask * float(md.get("alpha", 0.4)) * 1.5, 0, 1)
    env_x = np.sin(np.linspace(0, np.pi, W)) ** 0.5
    alpha = alpha * env_x[None, :]
    tint = np.array(md.get("tint_bgr", [214, 220, 224]), dtype=np.float32)
    out = np.zeros((H, W, 4), dtype=np.float32)
    out[:, :, :3] = tint; out[:, :, 3] = alpha * 255.0
    return out


def warp(img, dx, dy):
    m = np.float32([[1, 0, dx], [0, 1, dy]])
    return cv2.warpAffine(img, m, (img.shape[1], img.shape[0]),
                          flags=cv2.INTER_LINEAR, borderMode=cv2.BORDER_CONSTANT,
                          borderValue=(0, 0, 0, 0))


def composite_rgba(comp_f, rgba):
    a = rgba[:, :, 3:4] / 255.0
    return rgba[:, :, :3] * a + comp_f * (1.0 - a)


def ellipse_sprite(rx, ry, bgr):
    sx, sy = rx * 2, ry * 2
    yy, xx = np.mgrid[0:sy, 0:sx]
    d = np.sqrt(((xx - rx) / max(rx, 1)) ** 2 + ((yy - ry) / max(ry, 1)) ** 2)
    fall = np.clip(1.0 - d, 0.0, 1.0) ** 1.8
    s = np.zeros((sy, sx, 4), dtype=np.float32)
    s[:, :, 0], s[:, :, 1], s[:, :, 2] = bgr
    s[:, :, 3] = fall * 255.0
    return s


def paste_rect(canvas, sprite, cx, cy, scale):
    # sprite is (h,w,4) float; canvas uint8
    sh, sw = sprite.shape[:2]
    x0, y0 = int(cx - sw // 2), int(cy - sh // 2)
    x1, y1 = x0 + sw, y0 + sh
    h, w = canvas.shape[:2]
    sx0, sy0 = max(0, -x0), max(0, -y0)
    sx1, sy1 = sw - max(0, x1 - w), sh - max(0, y1 - h)
    dx0, dy0 = max(0, x0), max(0, y0)
    dx1, dy1 = dx0 + (sx1 - sx0), dy0 + (sy1 - sy0)
    if sx1 <= sx0 or sy1 <= sy0 or dx1 <= dx0 or dy1 <= dy0:
        return
    spr = sprite[sy0:sy1, sx0:sx1]
    a = (spr[:, :, 3:4] / 255.0) * float(scale)
    reg = canvas[dy0:dy1, dx0:dx1].astype(np.float32)
    canvas[dy0:dy1, dx0:dx1] = (spr[:, :, :3] * a + reg * (1.0 - a)).astype(np.uint8)


def build_brush(W, H, bs, rng):
    """Dry-brush sweep: several tapered, wavy horizontal strokes (no rectangle)."""
    bh = int(bs["height_px"]); cy = int(float(bs["y_frac"]) * H)
    x0 = int(float(bs["x0_frac"]) * W); x1 = int(float(bs["x1_frac"]) * W)
    yy, xx = np.mgrid[0:H, 0:W].astype(np.float32)
    alpha = np.zeros((H, W), dtype=np.float32)
    span = float(x1 - x0)
    for _ in range(4):
        scy = cy + float(rng.uniform(-0.55, 0.55)) * bh
        thick = float(rng.uniform(18, 85))
        sx = x0 + float(rng.uniform(0.0, 0.10)) * span
        ex = x1 - float(rng.uniform(0.0, 0.14)) * span
        cx = (sx + ex) / 2.0; half = max((ex - sx) / 2.0, 1.0)
        phase = float(rng.uniform(0, 6.28)); amp = float(rng.uniform(18, 42))
        wl = float(rng.uniform(200, 420))
        wave = amp * np.sin(xx / wl * 6.283 + phase) + amp * 0.5 * np.sin(xx / (wl * 0.37) + phase * 2.0)
        dxn = (xx - cx) / half
        dyn = (yy - scy - wave) / thick
        prof = np.clip(1.0 - dxn ** 2, 0.0, None) ** 0.7 * np.exp(-dyn ** 2 * 1.8)
        alpha += prof * float(rng.uniform(0.45, 0.8))
    # dry-brush streak texture (elongated horizontally)
    low = rng.random((24, 120)).astype(np.float32)
    tex = cv2.resize(low, (W, H), interpolation=cv2.INTER_CUBIC)
    tex = cv2.GaussianBlur(tex, (51, 15), 0)
    tex = np.clip(0.55 + 0.60 * (tex / (tex.max() + 1e-6)), 0.0, 1.0)
    a = np.clip(alpha, 0.0, 1.0) * tex
    out = np.zeros((H, W, 4), dtype=np.float32)
    out[:, :, :3] = np.array(bs["color_bgr"], dtype=np.float32)
    out[:, :, 3] = a * 255.0
    return out, x0, x1


def render(cfg_path, out_path, key_dir, prefix):
    with open(cfg_path, encoding="utf-8") as f:
        cfg = json.load(f)
    root = os.path.abspath(os.path.join(os.path.dirname(cfg_path), cfg.get("root_rel_to_config", "../../..")))
    panel_path = cfg["panel"] if os.path.isabs(cfg["panel"]) else os.path.join(root, cfg["panel"])
    panel = cv2.imread(panel_path, cv2.IMREAD_COLOR)
    if panel is None:
        raise SystemExit("panel not found: " + panel_path)
    W, H = int(cfg.get("width", 1920)), int(cfg.get("height", 1080))
    fps = int(cfg.get("fps", 30)); dur = float(cfg["duration"])
    n = int(round(dur * fps))
    base = cv2.resize(panel, (W, H), interpolation=cv2.INTER_LANCZOS4)
    fx = cfg.get("intact_fx", {})

    mist_layers = []
    for md in cfg.get("mist_layers", []):
        mrng = np.random.default_rng(int(md.get("seed", 21)))
        mist_layers.append((mist_puff_layer(W, H, md, mrng),
                            float(md.get("drift_x_px", 0.0)), float(md.get("drift_y_px", 0.0))))

    eyes = cfg.get("eye_glows", [])
    eye_sprites = []
    for e in eyes:
        r = int(e["radius_px"]); hs = float(e.get("halo_scale", 2.2))
        eye_sprites.append((radial_sprite(r * 2, tuple(e["color_bgr"])),
                            radial_sprite(r + 8, tuple(e.get("core_color_bgr", e["color_bgr"]))),
                            radial_sprite(int(r * 2 * hs), tuple(e["color_bgr"]))))

    particles = []
    pcfg = cfg.get("particles", {})
    if pcfg:
        prng = np.random.default_rng(int(cfg.get("seed", 6)) + 1)
        for _ in range(int(pcfg.get("count", 0))):
            particles.append((float(prng.uniform(0.03, 0.97)), float(prng.uniform(0.15, 0.9)),
                              float(prng.uniform(1.0, 3.0)), float(prng.uniform(-16, 22)),
                              float(prng.uniform(-24, -5))))

    # focus-pull: blurred copy of the SAME panel, feathered iris mask, alpha decays
    focus = None
    if "focus_pull" in fx:
        fp = fx["focus_pull"]
        mask = np.zeros((H, W), dtype=np.float32)
        cv2.ellipse(mask, (int(fp["x"] * W), int(fp["y"] * H)),
                    (int(fp["rx_px"]), int(fp["ry_px"])), 0, 0, 360, 1.0, -1)
        mask = cv2.GaussianBlur(mask, (0, 0), float(fp.get("feather_sigma", 40.0)))
        blurred = cv2.GaussianBlur(base, (0, 0), float(fp.get("blur_sigma", 7.0)))
        focus = (mask[:, :, None], blurred, fp)

    tear_spr = None
    if "tear_fall" in fx:
        tf = fx["tear_fall"]
        tear_spr = ellipse_sprite(int(tf["rx_px"]), int(tf["ry_px"]), tuple(tf["color_bgr"]))

    brush = None
    if "brush_sweep" in fx:
        bs = fx["brush_sweep"]
        brng = np.random.default_rng(int(bs.get("seed", 61)))
        layer, bx0, bx1 = build_brush(W, H, bs, brng)
        brush = (layer, bx0, bx1, bs)

    grain_rng = np.random.default_rng(11)
    grain = (0.965 + grain_rng.random((H, W, 1)).astype(np.float32) * 0.06)
    yy, xx = np.mgrid[0:H, 0:W]
    dist = np.sqrt(((xx - W / 2) / (W / 2)) ** 2 + ((yy - H / 2) / (H / 2)) ** 2)
    vig = (1.0 - float(cfg.get("vignette", 0.15)) * np.clip(dist - 0.55, 0, None) ** 1.6)[:, :, None].astype(np.float32)

    cam = cfg["camera"]
    for zkey, ckey in [("zoom0", "center0"), ("zoom1", "center1")]:
        z = float(cam[zkey]); c = cam[ckey]; lo = 0.5 / z
        assert lo - 1e-9 <= c[0] <= 1 - lo + 1e-9 and lo - 1e-9 <= c[1] <= 1 - lo + 1e-9, "camera clamp violated"

    grade = cfg.get("grade", {})
    key_fracs = [0.08, 0.30, 0.50, 0.70, 0.92]
    key_frames = {int(round(f * (n - 1))) for f in key_fracs}
    if key_dir:
        os.makedirs(key_dir, exist_ok=True)
    os.makedirs(os.path.dirname(os.path.abspath(out_path)), exist_ok=True)
    cmd = ["ffmpeg", "-y", "-v", "error", "-f", "rawvideo", "-pix_fmt", "bgr24",
           "-s", "%dx%d" % (W, H), "-r", str(fps), "-i", "-", "-an",
           "-c:v", "libx264", "-preset", "medium", "-crf", "16",
           "-pix_fmt", "yuv420p", "-movflags", "+faststart", out_path]
    proc = subprocess.Popen(cmd, stdin=subprocess.PIPE)
    xs = np.arange(W, dtype=np.float32)

    for frame in range(n):
        frac = frame / max(n - 1, 1)
        p = ease(frac)
        comp = base.astype(np.float32)
        # focus pull (same pixels, blurred) over reflection only
        if focus is not None:
            mask, blurred, fp = focus
            fa = float(fp["start_alpha"]) * (1.0 - smoothstep(float(fp["start"]), float(fp["end"]), frac))
            if fa > 0.005:
                comp = blurred.astype(np.float32) * (mask * fa) + comp * (1.0 - mask * fa)
        comp = np.clip(comp, 0, 255).astype(np.uint8)
        comp_f = comp.astype(np.float32)

        # brush sweep: reveal left->right, then fade out
        if brush is not None:
            layer, bx0, bx1, bs = brush
            rev = bx0 + (bx1 - bx0) * smoothstep(float(bs["reveal_start"]), float(bs["reveal_end"]), frac)
            fade = 1.0 - smoothstep(float(bs["fade_start"]), float(bs["fade_end"]), frac)
            reveal = np.clip((rev - xs) / 120.0 + 0.5, 0.0, 1.0)
            a = (layer[:, :, 3:4] / 255.0) * reveal[None, :, None] * float(bs["peak_alpha"]) * fade
            a = np.clip(a, 0, 1)
            comp_f = layer[:, :, :3] * a + comp_f * (1.0 - a)

        # ripples around reflection
        if "ripples" in fx:
            rp = fx["ripples"]
            overlay = np.zeros((H, W, 3), dtype=np.float32)
            amax = 0.0
            for ring in rp["rings"]:
                pr = smoothstep(float(ring["start"]), float(ring["end"]), frac)
                fade_in = smoothstep(float(ring["start"]), float(ring["start"]) + 0.08, frac)
                rxr = int(50 + (float(ring["max_rx_px"]) - 50) * pr)
                ryr = int(rxr * float(rp.get("aspect", 0.62)))
                cv2.ellipse(overlay, (int(rp["x"] * W), int(rp["y"] * H)), (rxr, ryr),
                            0, 0, 360, (185.0, 205.0, 200.0), 9)
                amax = max(amax, float(ring["peak_alpha"]) * fade_in * (1.0 - 0.55 * pr))
            if amax > 0.003:
                overlay = cv2.GaussianBlur(overlay, (0, 0), 4.5)
                m = (overlay.max(axis=2, keepdims=True) / 255.0) * amax
                comp_f = overlay * m + comp_f * (1.0 - m)

        # mist puff layers drift
        for layer_rgba, dx_total, dy_total in mist_layers:
            shifted = warp(layer_rgba, dx_total * frac, dy_total * frac)
            comp_f = composite_rgba(comp_f, shifted)
        comp = np.clip(comp_f, 0, 255).astype(np.uint8)

        # moving tear highlight
        if tear_spr is not None:
            tf = fx["tear_fall"]
            pf = smoothstep(float(tf["fall_start"]), float(tf["fall_end"]), frac)
            alpha = float(tf["peak_alpha"]) * smoothstep(float(tf["fall_start"]), float(tf["fall_start"]) + 0.12, frac) * (1.0 - smoothstep(0.88, 1.0, frac))
            if alpha > 0.003:
                cx = (float(tf["x0"]) + (float(tf["x1"]) - float(tf["x0"])) * pf) * W
                cy = (float(tf["y0"]) + (float(tf["y1"]) - float(tf["y0"])) * pf) * H
                paste_rect(comp, tear_spr, cx, cy, alpha)

        # glow sprites (locked to panel pixels: depth 0)
        for e, (glow, core, halo) in zip(eyes, eye_sprites):
            ign = smoothstep(float(e.get("ignite_start", 0.3)), float(e.get("ignite_end", 0.7)), frac)
            alpha = float(e.get("base_alpha", 0.15)) + (float(e.get("peak_alpha", 0.8)) - float(e.get("base_alpha", 0.15))) * ign
            cx, cy = float(e["x"]) * W, float(e["y"]) * H
            paste(comp, halo, cx, cy, alpha * float(e.get("halo_alpha", 0.4)))
            paste(comp, glow, cx, cy, alpha)
            paste(comp, core, cx, cy, alpha * 0.55)

        # ink motes
        if particles:
            overlay = np.zeros((H, W, 3), dtype=np.uint8)
            for (px, py, rad, vx, vy) in particles:
                cx = int((px * W + vx * frac) % W); cy = int(py * H + vy * frac)
                if 0 <= cy < H:
                    cv2.circle(overlay, (cx, cy), max(1, int(rad)), (38, 36, 34), -1, cv2.LINE_AA)
            blur = cv2.GaussianBlur(overlay, (5, 5), 0)
            maskp = (blur.max(axis=2, keepdims=True).astype(np.float32) / 255.0) * 0.32
            comp = (blur.astype(np.float32) * maskp + comp.astype(np.float32) * (1.0 - maskp)).astype(np.uint8)

        # grade ramp
        if grade:
            br = float(grade.get("brightness0", 1.0)) + (float(grade.get("brightness1", 1.0)) - float(grade.get("brightness0", 1.0))) * p
            ct = float(grade.get("contrast0", 1.0)) + (float(grade.get("contrast1", 1.0)) - float(grade.get("contrast0", 1.0))) * p
            f32 = comp.astype(np.float32)
            comp = np.clip(((f32 - 128.0) * ct + 128.0) * br, 0, 255).astype(np.uint8)

        # camera on whole composited frame
        zoom = float(cam["zoom0"]) + (float(cam["zoom1"]) - float(cam["zoom0"])) * p
        cx_n = float(cam["center0"][0]) + (float(cam["center1"][0]) - float(cam["center0"][0])) * p
        cy_n = float(cam["center0"][1]) + (float(cam["center1"][1]) - float(cam["center0"][1])) * p
        m = np.float32([[zoom, 0, W / 2 - zoom * cx_n * W], [0, zoom, H / 2 - zoom * cy_n * H]])
        frame_bgr = cv2.warpAffine(comp, m, (W, H), flags=cv2.INTER_LINEAR,
                                   borderMode=cv2.BORDER_CONSTANT, borderValue=(0, 0, 0, 0))
        frame_bgr = np.clip(frame_bgr.astype(np.float32) * grain * vig, 0, 255).astype(np.uint8)
        if frame in key_frames and key_dir:
            idx = sorted(key_frames).index(frame) + 1
            kp = os.path.join(key_dir, "%s_k%d.png" % (prefix, idx))
            cv2.imwrite(kp, frame_bgr)
            print("keyframe", kp, flush=True)
        proc.stdin.write(frame_bgr.tobytes())
        if frame % 30 == 0:
            print("frame %d/%d" % (frame + 1, n), flush=True)
    proc.stdin.close()
    rc = proc.wait()
    if rc != 0:
        raise SystemExit("ffmpeg rc=%d" % rc)
    print("wrote", out_path)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--config", required=True)
    ap.add_argument("--out", required=True)
    ap.add_argument("--keyframes", default="")
    ap.add_argument("--keyframe-prefix", default="shot")
    a = ap.parse_args()
    render(a.config, a.out, a.keyframes or None, a.keyframe_prefix)


if __name__ == "__main__":
    main()
