"""Helper post-pass (builder lacks timed region fade / flicker):
moon-lady fade-in + lantern flicker for b08. Panel otherwise intact.
Usage: prototype on keyframes, or full mp4 with --mp4."""
import cv2, numpy as np, subprocess, sys, os, math

SB = "C:/Users/tukum/Downloads/motion-bits/productions/tuong-gioi-storyboard"
ZOOM = 1.12

def cam_at(frac):
    p = frac * frac * (3 - 2 * frac)  # ease_in_out, matches builder
    cx = 0.46 + (0.54 - 0.46) * p
    return cx, 0.52

def to_frame(px, py, frac):
    cx, cy = cam_at(frac)
    return ((px - cx) * ZOOM + 0.5, (py - cy) * ZOOM + 0.5)

def smoothstep(a, b, x):
    t = min(1.0, max(0.0, (x - a) / (b - a)))
    return t * t * (3 - 2 * t)

def mask_in_bbox(shape, bbox_frac, frac):
    h, w = shape[:2]
    x0, y0 = to_frame(bbox_frac[0], bbox_frac[1], frac)
    x1, y1 = to_frame(bbox_frac[2], bbox_frac[3], frac)
    return (max(0, int(x0 * w)), max(0, int(y0 * h)),
            min(w, int(x1 * w)), min(h, int(y1 * h)))

def process(frame, frac, t_sec):
    h, w = frame.shape[:2]
    out = frame.copy()
    # --- moon lady fade-in ---
    a = smoothstep(0.18, 0.82, frac)
    if a < 0.999:
        X0, Y0, X1, Y1 = mask_in_bbox(frame.shape, (0.625, 0.065, 0.845, 0.545), frac)
        roi = frame[Y0:Y1, X0:X1]
        gray = cv2.cvtColor(roi, cv2.COLOR_BGR2GRAY)
        m = ((gray < 198)).astype(np.uint8) * 255
        m = cv2.morphologyEx(m, cv2.MORPH_OPEN, np.ones((3, 3), np.uint8))
        # restrict candidates to the lady core box (panel coords) so dark
        # sky/branch components outside the moon lady can never enter
        gx0, gy0 = to_frame(0.662, 0.130, frac)
        gx1, gy1 = to_frame(0.808, 0.498, frac)
        bx0, by0 = max(0, int(gx0 * w) - X0), max(0, int(gy0 * h) - Y0)
        bx1, by1 = min(m.shape[1], int(gx1 * w) - X0), min(m.shape[0], int(gy1 * h) - Y0)
        core_only = np.zeros_like(m)
        core_only[by0:by1, bx0:bx1] = m[by0:by1, bx0:bx1]
        m = core_only
        n, lab, stats, cents = cv2.connectedComponentsWithStats(m, 8)
        keep = np.zeros_like(m)
        for i in range(1, n):
            if stats[i, 4] >= 400:
                keep[lab == i] = 255
        dil = cv2.dilate(keep, np.ones((41, 41), np.uint8))
        filled = cv2.inpaint(roi, dil, 9, cv2.INPAINT_TELEA)
        feather = cv2.GaussianBlur(dil, (0, 0), 10).astype(np.float32) / 255.0
        # guarantee zero feather at ROI borders (no rectangle edge possible):
        # flat window, smoothstep falloff only in the outer 8 percent
        fh, fw = feather.shape
        mx = int(0.08 * fw) + 1
        my = int(0.08 * fh) + 1
        wx = np.clip(np.minimum(np.arange(fw), fw - 1 - np.arange(fw)) / mx, 0, 1)
        wy = np.clip(np.minimum(np.arange(fh), fh - 1 - np.arange(fh)) / my, 0, 1)
        wx = wx * wx * (3 - 2 * wx)
        wy = wy * wy * (3 - 2 * wy)
        feather = feather * wx[None, :] * wy[:, None]
        blend = filled.astype(np.float32) * (1 - a) + roi.astype(np.float32) * a
        out[Y0:Y1, X0:X1] = (roi.astype(np.float32) * (1 - feather[:, :, None])
                            + blend * feather[:, :, None]).astype(np.uint8)
    # --- lantern flicker ---
    X0, Y0, X1, Y1 = mask_in_bbox(frame.shape, (0.485, 0.495, 0.565, 0.655), frac)
    roi = out[Y0:Y1, X0:X1].astype(np.float32)
    b, g, r = roi[:, :, 0], roi[:, :, 1], roi[:, :, 2]
    m = ((g > r + 18) & (g > 110)).astype(np.float32)
    m = cv2.GaussianBlur(m, (0, 0), 5)
    env_x = np.sin(np.linspace(0, np.pi, m.shape[1])) ** 0.8
    env_y = np.sin(np.linspace(0, np.pi, m.shape[0])) ** 0.8
    m = m * env_x[None, :] * env_y[:, None]
    fl = 0.90 + 0.10 * math.sin(2 * math.pi * 2.3 * t_sec + 1.3) * math.sin(2 * math.pi * 0.9 * t_sec) \
        + 0.05 * math.sin(2 * math.pi * 5.1 * t_sec + 0.7)
    # gentle ramp-up overall like a lantern catching light
    fl *= 0.94 + 0.10 * smoothstep(0.1, 0.7, frac)
    out[Y0:Y1, X0:X1] = np.clip(roi * (1 - m[:, :, None]) + roi * fl * m[:, :, None], 0, 255).astype(np.uint8)
    return out

def main():
    mode = sys.argv[1] if len(sys.argv) > 1 else "proto"
    if mode == "proto":
        for idx, k in [(10, 1), (60, 3), (109, 5)]:
            frac = idx / 119.0
            im = cv2.imread(os.path.join(SB, f"runs/ink/shots/b08_k{k}.png"))
            out = process(im, frac, frac * 4.0)
            p = os.path.join(SB, f"runs/_tmp/tgink-s03/b08_proto_k{k}.png")
            cv2.imwrite(p, out)
            print(p)
    elif mode == "mp4":
        src = os.path.join(SB, "runs/_tmp/tgink-s03/b08_orig.mp4")
        cap = cv2.VideoCapture(src)
        n = int(cap.get(cv2.CAP_PROP_FRAME_COUNT))
        print("frames", n)
        cmd = ["ffmpeg", "-y", "-v", "error", "-f", "rawvideo", "-pix_fmt", "bgr24",
               "-s", "1920x1080", "-r", "30", "-i", "-", "-an", "-c:v", "libx264",
               "-preset", "medium", "-crf", "16", "-pix_fmt", "yuv420p",
               "-movflags", "+faststart", os.path.join(SB, "runs/_tmp/tgink-s03/b08_new.mp4")]
        proc = subprocess.Popen(cmd, stdin=subprocess.PIPE)
        key_idx = {int(round(f * (n - 1))): i + 1 for i, f in enumerate([0.08, 0.30, 0.50, 0.70, 0.92])}
        keys = {}
        for i in range(n):
            ok, fr = cap.read()
            if not ok:
                raise SystemExit(f"read fail at {i}")
            frac = i / max(n - 1, 1)
            out = process(fr, frac, i / 30.0)
            if i in key_idx:
                keys[key_idx[i]] = out.copy()
            proc.stdin.write(out.tobytes())
            if i % 30 == 0:
                print("frame", i + 1, "/", n, flush=True)
        cap.release()
        proc.stdin.close()
        rc = proc.wait()
        print("ffmpeg rc", rc)
        for k, fr in keys.items():
            cv2.imwrite(os.path.join(SB, f"runs/_tmp/tgink-s03/b08_new_k{k}.png"), fr)
        print("keys done")

if __name__ == "__main__":
    main()
