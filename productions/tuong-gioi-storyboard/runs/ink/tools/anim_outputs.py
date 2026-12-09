"""Output/IO helpers for build_anim.py.

Extracted from build_anim.py (v5popfix) so the --draft mode fits under
the 1000-line cap: keyframe/strip planning and writing, strip canvas,
and cfg-relative image loading.
"""
import os

import cv2
import numpy as np

from build_shot import feather  # noqa: E402


def resolve(root, path):
    return path if os.path.isabs(path) else os.path.join(root, path)


def load_big(root, path, w, h):
    p = resolve(root, path)
    im = cv2.imread(p, cv2.IMREAD_COLOR)
    if im is None:
        raise SystemExit("image not found: " + p)
    if im.shape[:2] != (h, w):
        im = cv2.resize(im, (w, h), interpolation=cv2.INTER_LANCZOS4)
    return im


def plan_outputs(n_frames, fps, center_1s):
    """(key_frames, strip_frames, strip_1s_frames) frame-index sets."""
    key_fracs = [0.08, 0.30, 0.50, 0.70, 0.92]
    key_frames = {int(round(f * (n_frames - 1))) for f in key_fracs}
    strip_frames = {int(round(i * (n_frames - 1) / 11.0)) for i in range(12)}
    start_1s = max(0, int(center_1s) - int(round(fps / 2)))
    strip_1s_frames = {min(n_frames - 1, start_1s + int(round(i * fps / 12.0)))
                       for i in range(12)}
    return key_frames, strip_frames, strip_1s_frames


def write_keyframe(frame_bgr, keyframe_dir, prefix, idx):
    kp = os.path.join(keyframe_dir, "%s_k%d.png" % (prefix, idx))
    cv2.imwrite(kp, frame_bgr)
    return kp


def plate_matte(subject_bgr, plate_bgr, pcfg):
    thr = int(pcfg.get("threshold", 18))
    diff = np.abs(subject_bgr.astype(int) - plate_bgr.astype(int)).max(axis=2)
    m = (diff > thr).astype(np.uint8) * 255
    dil = int(pcfg.get("dilate_px", 6))
    if dil > 0:
        k = cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (dil * 2 + 1, dil * 2 + 1))
        m = cv2.dilate(m, k)
    return feather(m, int(pcfg.get("feather_px", 12)))


def shift(img, dx, dy, w, h):
    if not dx and not dy:
        return img
    m = np.float32([[1, 0, dx], [0, 1, dy]])
    return cv2.warpAffine(img, m, (w, h), flags=cv2.INTER_LINEAR,
                          borderMode=cv2.BORDER_REPLICATE)


def write_strip(items, path):
    items = sorted(items, key=lambda kv: kv[0])
    if path and len(items) == 12:
        canvas = np.zeros((810, 1920, 3), dtype=np.uint8)
        for i, (_, thumb) in enumerate(items):
            r, c = divmod(i, 4)
            canvas[r * 270:(r + 1) * 270, c * 480:(c + 1) * 480] = thumb
        os.makedirs(os.path.dirname(os.path.abspath(path)), exist_ok=True)
        cv2.imwrite(path, canvas)
        print("strip", path)
