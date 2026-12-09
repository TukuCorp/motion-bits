"""Build one v5 animated ink shot: panel/pose pixels + warps + overlays.

Extends the v4 intact-panel builder (build_shot.py) with subject motion:
extra pose drawings of the same panel on holds, local mesh warps
(cv2.remap displacement inside feathered polygon masks), ink-bleed
transitions, and optional depth plates (clean background plate moved
slower than the matted subject panel, for parallax).

Rules kept from v4: never redraw a character in code — every frame is
panel/pose/plate pixels + warps + overlays. Warp masks are authored on
cloth, hair, smoke, water, foliage, chains and wheels — never faces
(use a warp's "exclude" polygons if a mask nears a face).

Config additions over build_shot.py (all coordinates normalized 0-1):
  "poses": [{"img": "panels/ink/poses/b07_p1.png", "hold_frames": 12,
             "blend": "cut|smear|dissolve|tween", "blend_frames": 8,
             "tween_frames": 8, "overshoot": 0.04, "smear_trail": false}]
      Sequence after the base panel, which holds for "panel_hold_frames"
      (default 30 when poses exist, else the whole shot). A pose's blend
      describes the transition INTO it from the previous pose: cut =
      instant, dissolve = crossfade over blend_frames (default 10),
      smear = 3-frame blurred crossfade (default), tween = optical-flow
      morph over tween_frames (default 8; per-shot default "tween_frames").
      Past the last hold the final pose is held.
      TWEEN RULE (v5tween): pose changes use tween — smoothed Farneback flow,
      the previous pose warped toward the next for w<0.5 and the next
      warped back for w>=0.5 (sequential single-source warps inside the
      changed-region subject mask: diff>32, opened/closed, large
      components only, dilated+feathered; outside the mask a plain
      crossfade keeps the crisply registered background). Blending both
      warps across the whole transition ghosts double heads (measured
      on b03 panel->p1, runs/_tmp/v5/tween_proto2_crop.png); the source
      switch at w=0.5 uses a narrow 0.42-0.58 blend band — a hard
      switch steps an occluded limb (pointing arm) in one frame
      (pop 2.43 measured), the band splits it over two frames at the
      cost of one faint double-exposure frame. Ease is
      slow-in/slow-out (ease_in_out) with an optional "overshoot"
      (0-0.06 of the flow, applied over the last quarter then back to
      the target: a 2-3 px settle on fast moves). "smear_trail": true
      adds directional motion blur inside the mask, peaking mid-tween
      (b07 chain tip). Pure holds after a tween should be 6-14 frames;
      secondary warps keep running through them.
      BLEND RULE (fix round): dissolves double-expose limbs/faces; keep
      dissolve only for slow FX morphs (bleed/ambient), never for pose
      changes of a character.
      REGISTRATION RULE: every pose is aligned to the panel before use
      (register_pose: ORB + RANSAC homography on the unchanged region,
      warpPerspective onto the panel grid, residual logged). Opt out
      with "register_poses": false (shot) or "register": false (pose)
      only with a stated reason.
  "warps": [{"mask": [[x,y],...], "feather": 0.02, "kind":
             "sway|wave|rotate|breathe|spin_ellipse", "amp_px": 6, "hz": 0.8,
             "pivot": [x,y], "phase": 0 (radians), "axis": "x|y",
             "waves": 2, "amp_deg": 6, "spin_deg_per_sec": 0,
             "exclude": [[[x,y],...], ...]}]
      sway: sinusoidal translation (axis x default). wave: translation
      whose phase travels along y (axis x displacement) or x.
      breathe: scale about pivot, max rim displacement amp_px.
      rotate: rotation about pivot; angle amplitude from amp_deg if
      given else amp_px / max pivot-to-mask distance; optional constant
      spin_deg_per_sec added. feather is a frame-width fraction unless
      "feather_px" is given.
  "bleed": {"to": "panels/ink/b04.png", "start": 3.4, "dur": 0.6, "seed": 5}
      From start seconds, ink_bleed_mask grows the "to" panel over the
      shot; after start+dur the shot stays on the "to" panel.
  "clips": [{"src": "runs/ink/flow/b07_p2-p3_clean3s.mp4", "start": 1.6,
             "dur": 1.2, "speed": 1.9, "src_start": 0.0,
             "fade_in_frames": 2, "fade_out_frames": 2}]
      A video segment (e.g. a Flow clip) played in place of the pose
      panel for [start, start+dur) shot seconds, retimed at "speed"
      source-seconds per shot-second from "src_start". The first clip
      frame is registered to the panel once (one global homography for
      all frames). The clip frame enters before plate/warps/camera/
      overlays like a pose; the first/last fade frames smear-blend to
      the underlying pose before and the pose at the end frame after.
  "plate": {"img": "panels/ink/plates/b06_bg.png", "parallax": 0.4,
            "threshold": 18, "dilate_px": 6, "feather_px": 12}
      Subject matte = |panel - plate| > threshold, dilated, feathered
      (recomputed per pose image). The plate shifts by
      parallax * (panel parallax shift); see build() for the shift model.

"camera_shake": [{"at_frame": 78, "frames": 4, "amp_px": 4, "dx": 1.0,
                    "dy": 0.6}]
    Smooth sine-bump jolt added to the camera affine for a few frames
    (impact hit when a chain/strike lands). Alternating-sign offsets
    blow the pop gate; keep amp_px small (<=4) and cam_mean <= 1.0.

--no-overlays drops mist bands/layers, particles, eye/accent glows
(the panel itself must still move — that is what the motion gate checks).
--draft (TASK-05-00): 960x540 at 12 fps, cfg px/frame values scaled to match, no keyframes/strips.
--strip writes 12 frames evenly over the shot; --strip-1s writes 12
frames at 12 fps (every 2.5 source frames) over the 1 s window around
"strip_1s_center" (cfg, frame number; default mid-shot).

Usage (from productions/tuong-gioi-storyboard/):
  python -X utf8 runs/ink/tools/build_anim.py --config runs/ink/shots/b03.v5.config.json \
      --out runs/ink/shots/b03.v5.mp4 --keyframes runs/ink/shots \
      --keyframe-prefix b03.v5 --strip runs/ink/shots/b03.v5_strip.png

Writes the mp4 and 5 keyframes (8/30/50/70/92%) plus a 4x3 strip PNG
(12 frames evenly spaced across the shot, 480x270 thumbs).
"""
import argparse
import json
import os
import subprocess
import sys

import cv2
import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from build_shot import (  # noqa: E402
    ease_in_out,
    feather,
    mist_band,
    mist_puff_layer,
    paste_add,
    poly_mask,
    radial_sprite,
    smoothstep,
)
from anim_outputs import load_big as _load_big, resolve as _resolve  # noqa: E402
from anim_outputs import plan_outputs, write_keyframe, write_strip  # noqa: E402
from anim_outputs import plate_matte as _plate_matte, shift as _shift  # noqa: E402
from clip_player import ClipPlayer  # noqa: E402

_GRID_CACHE = {}
_ALPHA_CACHE = {}
_BLEED_CACHE = {}
_TWEEN_CACHE = {}


def _grids(shape):
    if shape not in _GRID_CACHE:
        h, w = shape
        yy, xx = np.mgrid[0:h, 0:w].astype(np.float32)
        _GRID_CACHE[shape] = (xx, yy)
    return _GRID_CACHE[shape]


def _warp_alpha(shape, warp):
    """Feathered mask alpha (0-1) for a warp, cached; returns (alpha, bbox)."""
    h, w = shape
    feather_px = warp.get("feather_px")
    if feather_px is None:
        feather_px = int(round(float(warp.get("feather", 0.02)) * w))
    key = (h, w, tuple(tuple(p) for p in warp["mask"]), int(feather_px),
           tuple(tuple(tuple(p) for p in poly) for poly in warp.get("exclude", [])))
    if key not in _ALPHA_CACHE:
        alpha = feather(poly_mask((h, w), [warp["mask"]]), int(feather_px))
        if warp.get("harden"):
            # Kill feather tails outside the polygon (they drag nearby
            # non-subject pixels — measured: face/leg ghosts inside the
            # b07 wheel spin mask).
            alpha = np.clip((alpha - 0.30) / 0.70, 0.0, 1.0)
        for poly in warp.get("exclude", []):
            ex = feather(poly_mask((h, w), [poly]), int(feather_px))
            alpha = alpha * (1.0 - ex)
        ys, xs = np.where(alpha > 0.001)
        if len(xs) == 0:
            bbox = (0, 0, 0, 0)
        else:
            bbox = (int(xs.min()), int(ys.min()), int(xs.max()) + 1, int(ys.max()) + 1)
        _ALPHA_CACHE[key] = (alpha, bbox)
    return _ALPHA_CACHE[key]


def _pivot_px(warp, shape):
    h, w = shape
    if warp.get("pivot") is not None:
        return float(warp["pivot"][0]) * w, float(warp["pivot"][1]) * h
    pts = np.array(warp["mask"], dtype=float)
    return float(pts[:, 0].mean()) * w, float(pts[:, 1].mean()) * h


def _mask_radius_px(warp, shape, pivot):
    h, w = shape
    pts = np.array(warp["mask"], dtype=float)
    px = np.stack([pts[:, 0] * w, pts[:, 1] * h], axis=1)
    return max(1.0, float(np.linalg.norm(px - np.array(pivot), axis=1).max()))


def warp_field(shape: tuple[int, int], warp: dict, t: float) -> tuple[np.ndarray, np.ndarray]:
    """cv2.remap maps for one warp at time t (seconds).

    Identity outside the feathered mask. Inside, the sampling position
    is displaced opposite the authored motion (so the image moves with
    the displacement field). Displacement is scaled by mask alpha.
    """
    h, w = shape
    xx, yy = _grids(shape)
    mapx = xx.copy()
    mapy = yy.copy()
    alpha, (x0, y0, x1, y1) = _warp_alpha(shape, warp)
    if x1 <= x0 or y1 <= y0:
        return mapx, mapy
    a = alpha[y0:y1, x0:x1]
    xs = xx[y0:y1, x0:x1]
    ys = yy[y0:y1, x0:x1]
    amp = float(warp.get("amp_px", 6))
    hz = float(warp.get("hz", 0.8))
    phase = float(warp.get("phase", 0.0))
    kind = warp.get("kind", "sway")
    axis = warp.get("axis", "x")
    ph = 2.0 * np.pi * hz * float(t) + phase

    if kind == "sway":
        d = amp * float(np.sin(ph))
        if axis == "y":
            mapy[y0:y1, x0:x1] = ys - d * a
        else:
            mapx[y0:y1, x0:x1] = xs - d * a
    elif kind == "wave":
        waves = float(warp.get("waves", 2.0))
        if axis == "y":
            spatial = 2.0 * np.pi * waves * (xs - x0) / max(1, x1 - x0)
            d = amp * np.sin(ph + spatial)
            mapy[y0:y1, x0:x1] = ys - d * a
        else:
            spatial = 2.0 * np.pi * waves * (ys - y0) / max(1, y1 - y0)
            d = amp * np.sin(ph + spatial)
            mapx[y0:y1, x0:x1] = xs - d * a
    elif kind == "breathe":
        cx, cy = _pivot_px(warp, shape)
        r = _mask_radius_px(warp, shape, (cx, cy))
        s = 1.0 + (amp / r) * float(np.sin(ph))
        # source sample = pivot + (p - pivot)/s, blended with identity by alpha
        sx = cx + (xs - cx) / s
        sy = cy + (ys - cy) / s
        mapx[y0:y1, x0:x1] = xs * (1.0 - a) + sx * a
        mapy[y0:y1, x0:x1] = ys * (1.0 - a) + sy * a
    elif kind == "rotate":
        cx, cy = _pivot_px(warp, shape)
        if warp.get("amp_deg") is not None:
            theta_max = float(np.deg2rad(float(warp["amp_deg"])))
        else:
            theta_max = amp / _mask_radius_px(warp, shape, (cx, cy))
        theta = theta_max * float(np.sin(ph))
        spin = warp.get("spin_deg_per_sec")
        if spin:
            theta += float(np.deg2rad(float(spin))) * float(t)
        cos_t, sin_t = float(np.cos(theta)), float(np.sin(theta))
        dx = xs - cx
        dy = ys - cy
        # source sample = rotate(p - pivot, -theta) + pivot, blended by alpha
        sx = cx + cos_t * dx + sin_t * dy
        sy = cy - sin_t * dx + cos_t * dy
        mapx[y0:y1, x0:x1] = xs * (1.0 - a) + sx * a
        mapy[y0:y1, x0:x1] = ys * (1.0 - a) + sy * a
    elif kind == "spin_ellipse":
        # Rotation in ellipse-normalized coords (u=(x-cx)/rx, v=(y-cy)/ry
        # from the mask radii): spokes of an elliptical (perspective)
        # wheel sweep inside the ellipse outline instead of orbiting
        # circularly and vortex-smearing (measured on b07 wheel:
        # circular rotate at 90deg/s made a swirl; normalized
        # oscillation +-12deg is clean). Rim outside the mask is untouched.
        cx, cy = _pivot_px(warp, shape)
        pts = np.array(warp["mask"], dtype=float)
        rx = max(1.0, float(np.abs(pts[:, 0] * w - cx).max()))
        ry = max(1.0, float(np.abs(pts[:, 1] * h - cy).max()))
        theta = 0.0
        if warp.get("amp_deg") is not None:
            theta = float(np.deg2rad(float(warp["amp_deg"]))) * float(np.sin(ph))
        if warp.get("spin_deg_per_sec"):
            theta += float(np.deg2rad(float(warp["spin_deg_per_sec"]))) * float(t)
        cos_t, sin_t = float(np.cos(theta)), float(np.sin(theta))
        u = (xs - cx) / rx
        v = (ys - cy) / ry
        # source sample = rotate normalized coords by -theta, unscale
        su = cos_t * u + sin_t * v
        sv = -sin_t * u + cos_t * v
        mapx[y0:y1, x0:x1] = xs * (1.0 - a) + (cx + su * rx) * a
        mapy[y0:y1, x0:x1] = ys * (1.0 - a) + (cy + sv * ry) * a
    else:
        raise ValueError(f"unknown warp kind {kind!r}")
    return mapx, mapy


def _pose_array(entry):
    if "_array" in entry:
        return entry["_array"]
    img = entry["img"]
    if isinstance(img, np.ndarray):
        return img
    arr = cv2.imread(str(img), cv2.IMREAD_COLOR)
    if arr is None:
        raise FileNotFoundError(f"pose image not found: {img}")
    entry["_array"] = arr
    return arr


def _blend_frames(entry):
    if entry.get("blend_frames") is not None:
        return max(0, int(entry["blend_frames"]))
    return {"cut": 0, "smear": 3, "dissolve": 10}.get(entry.get("blend", "cut"), 0)


def _tween_frames(entry):
    if entry.get("tween_frames") is not None:
        return max(1, int(entry["tween_frames"]))
    if entry.get("blend_frames") is not None:
        return max(1, int(entry["blend_frames"]))
    return 8


def pose_frame_entry(poses: list[dict], frame: int):
    """(current entry, next entry or None, blend weight) at a frame.

    The transition INTO entry i (its blend mode/frames) plays over the
    first blend_frames frames of entry i's hold; weight 0 there means
    "still the previous pose". Past the last hold, the last pose holds.
    """
    if not poses:
        raise ValueError("poses list is empty")
    frame = max(0, int(frame))
    start = 0
    for i, entry in enumerate(poses):
        hold = max(0, int(entry.get("hold_frames", 0)))
        if frame < start + hold:
            offset = frame - start
            if i > 0 and entry.get("blend", "cut") == "tween":
                n = _tween_frames(entry)
                if offset < n:
                    u = (offset + 1) / n
                    w = ease_in_out(u)
                    over = float(entry.get("overshoot", 0.0))
                    if over:
                        bp = min(1.0, max(0.0, (u - 0.75) / 0.25))
                        w += over * float(np.sin(np.pi * bp))
                    return poses[i - 1], entry, float(w)
                return entry, None, 0.0
            b = _blend_frames(entry)
            if i > 0 and entry.get("blend", "cut") != "cut" and b > 0 and offset < b:
                w = smoothstep(0, b, offset)
                return poses[i - 1], entry, float(w)
            return entry, None, 0.0
        start += hold
    return poses[-1], None, 0.0


def pose_frame(poses: list[dict], frame: int) -> tuple[np.ndarray, np.ndarray | None, float]:
    """(current pose, next pose or None, blend weight) at a frame."""
    cur, nxt, w = pose_frame_entry(poses, frame)
    return _pose_array(cur), (_pose_array(nxt) if nxt is not None else None), w


def tween_subject_mask(a_bgr, b_bgr):
    """Changed-subject mask for a pose pair: max-channel diff > 32,
    opened/closed, only large components kept (ink redraw texture is
    speckled everywhere at diff>18, which would mask the whole frame —
    measured on b03 panel->p1), then dilated and feathered. Kernel and
    area sizes scale with width (prototyped at 960 px wide)."""
    h, w = a_bgr.shape[:2]
    s = max(1.0, w / 960.0)
    diff = np.abs(a_bgr.astype(int) - b_bgr.astype(int)).max(axis=2)
    m = (diff > 32).astype(np.uint8) * 255
    m = cv2.morphologyEx(m, cv2.MORPH_OPEN,
                         np.ones((max(1, int(round(5 * s))),) * 2, np.uint8))
    m = cv2.morphologyEx(m, cv2.MORPH_CLOSE,
                         np.ones((max(1, int(round(15 * s))),) * 2, np.uint8))
    n, lab, stats, _ = cv2.connectedComponentsWithStats(m, 8)
    keep = np.zeros_like(m)
    min_area = 600 * s * s
    for i in range(1, n):
        if stats[i, cv2.CC_STAT_AREA] >= min_area:
            keep[lab == i] = 255
    dk = max(1, int(round(41 * s)))
    if dk % 2 == 0:
        dk += 1
    dil = cv2.dilate(keep, cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (dk, dk)))
    return feather(dil, max(1, int(round(18 * s))))


def _tween_flow(a_bgr, b_bgr):
    """Farneback flow, Gaussian-smoothed (sigma 6 at 960 px wide,
    scaled). DIS flow measured worse on the b03 pointing transition:
    unsmoothed DIS melted Linh's face and ghosted the background boy
    (runs/_tmp/v5/check_b03_switch2.png, proto5_dis_smooth.png);
    smoothed Farneback keeps faces intact on all three tested pairs
    (panel->p1 rise, p1->p2 point, b07 p2->p3 chain: proto5_far_smooth,
    proto6_b03rise, proto6_b07chain)."""
    ga = cv2.cvtColor(a_bgr, cv2.COLOR_BGR2GRAY)
    gb = cv2.cvtColor(b_bgr, cv2.COLOR_BGR2GRAY)
    flow = cv2.calcOpticalFlowFarneback(ga, gb, None, 0.5, 4, 21, 5, 7, 1.5, 0)
    sigma = 6.0 * a_bgr.shape[1] / 960.0
    return cv2.GaussianBlur(flow, (0, 0), sigma)


def _tween_pair(a_bgr, b_bgr):
    """Cached (flow_ab, subject mask) for a pose pair. Both sequential
    warps sample with flow_ab evaluated at the output pixel:
    A_warp(p) = A(p - w*F(p)) and B_warp(p) = B(p + (1-w)*F(p)). Using
    the backward flow F_ba for B_warp is wrong at intermediate pixels
    (it is defined in B's coordinates) — measured on a synthetic shift:
    B-centroid lands at the B endpoint instead of the midpoint."""
    key = (id(a_bgr), id(b_bgr))
    if key not in _TWEEN_CACHE:
        _TWEEN_CACHE[key] = (_tween_flow(a_bgr, b_bgr),
                             tween_subject_mask(a_bgr, b_bgr))
    return _TWEEN_CACHE[key]


def _motion_blur_kernel(flow_ab, mask, half=7):
    """Line kernel along the mask-weighted mean flow direction."""
    mag = np.linalg.norm(flow_ab, axis=2) * mask
    if mag.sum() <= 0:
        return None
    dx = float((flow_ab[:, :, 0] * mag).sum() / mag.sum())
    dy = float((flow_ab[:, :, 1] * mag).sum() / mag.sum())
    norm = max(1e-6, float(np.hypot(dx, dy)))
    dx, dy = dx / norm, dy / norm
    size = half * 2 + 1
    kern = np.zeros((size, size), dtype=np.float32)
    for k in range(-half, half + 1):
        x = int(round(half + k * dx))
        y = int(round(half + k * dy))
        if 0 <= x < size and 0 <= y < size:
            kern[y, x] += 1.0
    total = kern.sum()
    return kern / total if total > 0 else None


def tween_blend(a_bgr, b_bgr, w, smear_trail=False):
    """One in-between frame at weight w (0 = a, 1 = b; may overshoot
    slightly past 0/1 from pose_frame_entry's settle bump).

    Sequential single-source flow warp inside the subject mask (a warped
    toward b below the midpoint, b warped back above it, hard switch at
    w=0.5); plain crossfade outside the mask so the registered
    background stays crisp.
    """
    fab, mask = _tween_pair(a_bgr, b_bgr)
    h, ww = a_bgr.shape[:2]
    xx, yy = _grids((h, ww))
    wc = float(min(1.0, max(0.0, w)))

    def warp_a(weight):
        return cv2.remap(a_bgr, xx - weight * fab[:, :, 0],
                         yy - weight * fab[:, :, 1], cv2.INTER_LINEAR,
                         borderMode=cv2.BORDER_REPLICATE)

    def warp_b(weight):
        return cv2.remap(b_bgr, xx + (1.0 - weight) * fab[:, :, 0],
                         yy + (1.0 - weight) * fab[:, :, 1], cv2.INTER_LINEAR,
                         borderMode=cv2.BORDER_REPLICATE)

    # Narrow blend band at the source switch: a hard switch steps the
    # occluded limb (e.g. b03 pointing arm, which neither flow's A->B
    # warp paints) in one frame — measured 12.2 gray mean diff at the
    # switch vs ~5 median, pop 2.43. The 0.42-0.58 band splits that
    # step over two frames at the cost of one faint double-exposure
    # frame at w=0.5 (measured on b03 p1->p2, proto7_band.png).
    if w < 0.42:
        warped = warp_a(w)
    elif w > 0.58:
        warped = warp_b(w)
    else:
        alpha = smoothstep(0.42, 0.58, float(w))
        warped = np.clip(warp_a(w).astype(np.float32) * (1.0 - alpha) +
                         warp_b(w).astype(np.float32) * alpha, 0, 255)
    base = a_bgr.astype(np.float32) * (1.0 - wc) + b_bgr.astype(np.float32) * wc
    m = mask[:, :, None]
    out = base * (1.0 - m) + warped.astype(np.float32) * m
    if smear_trail:
        kern = _motion_blur_kernel(fab, mask)
        strength = float(np.sin(np.pi * wc))
        if kern is not None and strength > 0.05:
            blurred = cv2.filter2D(out, -1, kern)
            a = (mask * strength)[:, :, None]
            out = blurred.astype(np.float32) * a + out * (1.0 - a)
    return np.clip(out, 0, 255).astype(np.uint8)


def ink_bleed_mask(shape, t: float, seed: int = 0) -> np.ndarray:
    """0-1 alpha grown from thresholded fractal noise plus blurred edge."""
    key = (shape, int(seed))
    if key not in _BLEED_CACHE:
        rng = np.random.default_rng(int(seed))
        h, w = shape
        noise = np.zeros((h, w), dtype=np.float32)
        total = 0.0
        for cells, weight in ((6, 1.0), (12, 0.5), (24, 0.25), (48, 0.125)):
            low = rng.random((cells, cells * 2)).astype(np.float32)
            up = cv2.resize(low, (w, h), interpolation=cv2.INTER_CUBIC)
            noise += up * weight
            total += weight
        noise /= total
        lo, hi = np.percentile(noise, [2, 98])
        noise = np.clip((noise - lo) / max(hi - lo, 1e-6), 0.0, 1.0).astype(np.float32)
        _BLEED_CACHE[key] = noise
    noise = _BLEED_CACHE[key]
    t = float(min(1.0, max(0.0, t)))
    thr = 1.0 - 1.3 * t
    a = np.clip((noise - thr) / 0.15, 0.0, 1.0)
    a = a * a * (3.0 - 2.0 * a)
    a = cv2.GaussianBlur(a, (0, 0), 6)
    return np.clip(a, 0.0, 1.0).astype(np.float32)


def registration_bg_mask(panel_bgr, pose_bgr):
    """Unchanged-background mask for a panel/pose pair (pose_check method):
    pixels whose max-channel diff <= 18, with the changed area dilated
    11 px excluded."""
    diff = np.abs(panel_bgr.astype(int) - pose_bgr.astype(int)).max(axis=2)
    changed = (diff > 18).astype(np.uint8) * 255
    dil = cv2.dilate(changed, np.ones((11, 11), np.uint8))
    return dil == 0


def bg_mean_abs_diff(panel_bgr, pose_bgr, mask):
    d = np.abs(panel_bgr.astype(float) - pose_bgr.astype(float)).mean(axis=2)
    return float(d[mask].mean()) if mask.any() else float("nan")


def register_pose(panel_bgr, pose_bgr, label=""):
    """Align a pose drawing to its panel before use.

    Image-edit models can return a pose slightly re-framed (shift/zoom),
    which reads as a pop at every pose change. Estimate a homography
    (pose -> panel) from ORB matches restricted to the unchanged
    region (panel points where |panel - pose| <= 18, the pose_check
    criterion; falls back to all matches when too few survive), fit
    with cv2.findHomography(RANSAC), reject wild fits, and
    warpPerspective the pose onto the panel grid.

    Returns (aligned_bgr, info). info carries the log residual:
    inlier count, mean reprojection residual (px), max corner
    displacement (px), and background mean abs diff before/after
    measured on the aligned pair's unchanged mask (a fixed mask, so
    before/after are comparable). When registration is rejected the
    original pose is returned with applied=False.
    """
    h, w = panel_bgr.shape[:2]
    info = {"applied": False, "reason": "not-run", "matches": 0,
            "unchanged_matches": 0, "inliers": 0, "residual_px": None,
            "max_corner_disp_px": None, "mad_before": None, "mad_after": None}
    ga = cv2.cvtColor(panel_bgr, cv2.COLOR_BGR2GRAY)
    gb = cv2.cvtColor(pose_bgr, cv2.COLOR_BGR2GRAY)
    orb = cv2.ORB_create(nfeatures=8000)
    kpa, da = orb.detectAndCompute(ga, None)
    kpb, db = orb.detectAndCompute(gb, None)
    if da is None or db is None or len(kpa) < 20 or len(kpb) < 20:
        info["reason"] = "too-few-features"
        print(f"pose_register {label}: applied=False reason={info['reason']}", flush=True)
        return pose_bgr, info
    raw = cv2.BFMatcher(cv2.NORM_HAMMING, crossCheck=True).match(db, da)
    raw = sorted(raw, key=lambda x: x.distance)
    raw = [x for x in raw if x.distance <= 72][:1200]
    info["matches"] = len(raw)
    if len(raw) < 20:
        info["reason"] = "too-few-matches"
        print(f"pose_register {label}: applied=False reason={info['reason']}", flush=True)
        return pose_bgr, info
    src = np.float32([kpb[x.queryIdx].pt for x in raw]).reshape(-1, 1, 2)  # pose pts
    dst = np.float32([kpa[x.trainIdx].pt for x in raw]).reshape(-1, 1, 2)  # panel pts
    diff = np.abs(panel_bgr.astype(int) - pose_bgr.astype(int)).max(axis=2)
    keep = np.array([diff[int(round(p[0][1])), int(round(p[0][0]))] <= 18 for p in dst])
    info["unchanged_matches"] = int(keep.sum())
    if info["unchanged_matches"] >= 30:
        s, d = src[keep], dst[keep]
        used = "unchanged"
    else:
        s, d = src, dst
        used = "all(fallback)"
    Hm, inl = cv2.findHomography(s, d, cv2.RANSAC, 3.0)
    if Hm is None or inl is None or int(inl.sum()) < 20:
        info["reason"] = "homography-failed"
        print(f"pose_register {label}: applied=False reason={info['reason']} used={used}", flush=True)
        return pose_bgr, info
    if not np.all(np.isfinite(Hm)) or abs(Hm[2, 2]) < 1e-9:
        info["reason"] = "homography-degenerate"
        print(f"pose_register {label}: applied=False reason={info['reason']}", flush=True)
        return pose_bgr, info
    Hm = Hm / Hm[2, 2]
    wild = (not (0.85 <= Hm[0, 0] <= 1.18) or not (0.85 <= Hm[1, 1] <= 1.18)
            or abs(Hm[0, 1]) > 0.15 or abs(Hm[1, 0]) > 0.15
            or abs(Hm[2, 0]) > 0.002 or abs(Hm[2, 1]) > 0.002
            or abs(Hm[0, 2]) > 0.08 * w or abs(Hm[1, 2]) > 0.08 * h)
    if wild:
        info["reason"] = "homography-wild-rejected"
        print(f"pose_register {label}: applied=False reason={info['reason']} used={used}", flush=True)
        return pose_bgr, info
    inl = inl.ravel().astype(bool)
    info["inliers"] = int(inl.sum())
    proj = cv2.perspectiveTransform(s, Hm)
    errs = np.linalg.norm((proj - d).reshape(-1, 2), axis=1)
    info["residual_px"] = float(errs[inl].mean()) if inl.any() else None
    corners = np.float32([[[0, 0]], [[w, 0]], [[w, h]], [[0, h]]])
    pc = cv2.perspectiveTransform(corners, Hm).reshape(-1, 2)
    info["max_corner_disp_px"] = float(np.linalg.norm(pc - corners.reshape(-1, 2), axis=1).max())
    aligned = cv2.warpPerspective(pose_bgr, Hm, (w, h), flags=cv2.INTER_LINEAR,
                                  borderMode=cv2.BORDER_REPLICATE)
    bg = registration_bg_mask(panel_bgr, aligned)
    info["mad_before"] = bg_mean_abs_diff(panel_bgr, pose_bgr, bg)
    info["mad_after"] = bg_mean_abs_diff(panel_bgr, aligned, bg)
    info["applied"] = True
    info["reason"] = f"ok used={used}"
    info["H"] = [[float(v) for v in row] for row in Hm]
    print(f"pose_register {label}: applied=True used={used} matches={info['matches']} "
          f"unchanged={info['unchanged_matches']} inliers={info['inliers']} "
          f"residual_px={info['residual_px']:.2f} corner_disp_px={info['max_corner_disp_px']:.1f} "
          f"bg_mad {info['mad_before']:.3f}->{info['mad_after']:.3f}", flush=True)
    return aligned, info

_FRAME_KEYS = {"hold_frames", "tween_frames", "blend_frames", "panel_hold_frames",
               "fade_in_frames", "fade_out_frames", "at_frame", "frames", "strip_1s_center"}
_MIN1_FRAME_KEYS = {"tween_frames", "blend_frames", "fade_in_frames", "fade_out_frames", "frames"}
_MOTION_PX_KEYS = {"amp_px", "dx_px", "dy_px", "drift_x_px", "drift_y_px"}


def _draft_cfg(node, sx, sy, sf, mf=1.0):
    """Deep-copy a config scaled for --draft: every *_px value by the
    frame-size ratio, every frame-count value by the fps ratio, so the
    shot's timing and relative motion match the full render. Motion
    displacements (amp/drift/parallax/camera range) also scale by mf,
    the ratio of the gate's sample interval at full fps to its sample
    interval at 12 fps (round(30/8)/30 divided by round(12/8)/12 = 0.8),
    so per-sample flow — what the gate measures — matches."""
    if isinstance(node, dict):
        out = {}
        for k, v in node.items():
            if isinstance(v, (int, float)) and not isinstance(v, bool):
                if k.endswith("_px"):
                    v = v * (sy if k.endswith("_y_px") or k == "dy_px" else sx)
                    if k in _MOTION_PX_KEYS:
                        v = v * mf
                elif k in _FRAME_KEYS:
                    v = int(round(v * sf))
                    if k in _MIN1_FRAME_KEYS and node[k] > 0:
                        v = max(1, v)
            if k == "camera" and isinstance(v, dict) and "zoom0" in v:
                v = dict(v)
                v["zoom1"] = v["zoom0"] + (v["zoom1"] - v["zoom0"]) * mf
                v["center1"] = [v["center0"][i] + (v["center1"][i] - v["center0"][i]) * mf for i in (0, 1)]
            out[k] = _draft_cfg(v, sx, sy, sf, mf) if isinstance(v, (dict, list)) else v
        return out
    if isinstance(node, list):
        return [_draft_cfg(v, sx, sy, sf, mf) for v in node]
    return node


def build(cfg_path, out_path, keyframe_dir, keyframe_prefix, no_overlays=False,
          strip_path=None, strip_1s_path=None, strip_1s_center=None, draft=False):
    with open(cfg_path, encoding="utf-8") as f:
        cfg = json.load(f)
    sb_root = os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(cfg_path)),
                                           cfg.get("root_rel_to_config", "../../../..")))
    W = int(cfg.get("width", 1920))
    H = int(cfg.get("height", 1080))
    fps = int(cfg.get("fps", 30))
    if draft:  # TASK-05-00: 960x540 at 12 fps, no keyframes/strips
        mf = (max(1, round(fps / 8)) / fps) / (max(1, round(12 / 8)) / 12)
        sx, sy, sf = 960 / W, 540 / H, 12 / fps
        W, H, fps = 960, 540, 12
        cfg = _draft_cfg(cfg, sx, sy, sf, mf)
        keyframe_dir, strip_path, strip_1s_path = None, None, None
    else:
        sx = sy = mf = 1.0
    dur = float(cfg["duration"])
    n_frames = int(round(dur * fps))
    panel_big = _load_big(sb_root, cfg["panel"], W, H)

    # --- pose sequence: base panel first, then cfg poses -------------------
    pose_cfgs = cfg.get("poses", []) or []
    if pose_cfgs:
        panel_hold = int(cfg.get("panel_hold_frames", 30))
    else:
        panel_hold = n_frames
    seq = [{"_array": panel_big, "img": cfg["panel"],
            "hold_frames": panel_hold, "blend": "cut"}]
    for p in pose_cfgs:
        entry = dict(p)
        if (entry.get("blend") == "tween" and entry.get("tween_frames") is None
                and entry.get("blend_frames") is None and cfg.get("tween_frames")):
            entry["tween_frames"] = int(cfg["tween_frames"])
        arr = _load_big(sb_root, p["img"], W, H)
        # Register every pose to the panel grid before use (image edits
        # can come back slightly re-framed; that reads as a pop). Opt
        # out per-shot with "register_poses": false, per-pose with
        # "register": false. Residuals are logged by register_pose.
        if cfg.get("register_poses", True) and p.get("register", True):
            arr, rinfo = register_pose(panel_big, arr, label=str(p["img"]))
            entry["register_info"] = rinfo
        entry["_array"] = arr
        entry["img"] = _resolve(sb_root, p["img"])
        seq.append(entry)

    # --- depth plate ---------------------------------------------------------
    plate_cfg = cfg.get("plate")
    plate_big = None
    matte_cache = {}
    if plate_cfg:
        plate_big = _load_big(sb_root, plate_cfg["img"], W, H)

    def matte_for(arr):
        key = id(arr)
        if key not in matte_cache:
            matte_cache[key] = _plate_matte(arr, plate_big, plate_cfg)
        return matte_cache[key]

    bleed_cfg = cfg.get("bleed")
    bleed_img = _load_big(sb_root, bleed_cfg["to"], W, H) if bleed_cfg else None

    # --- video clips spliced in place of the pose panel --------------------
    clips = []  # (start_frame, dur_frames, ClipPlayer, cfg entry)
    for cc in cfg.get("clips", []) or []:
        player = ClipPlayer(_resolve(sb_root, cc["src"]), W, H, fps,
                            panel_bgr=panel_big,
                            src_start=float(cc.get("src_start", 0.0)),
                            speed=float(cc.get("speed", 1.0)))
        clips.append((int(round(float(cc["start"]) * fps)),
                      int(round(float(cc["dur"]) * fps)), player, cc))
    clip_next_cache = {}

    def pose_img_at(frame_no):
        """Clear (unblended) pose image at a frame, for clip fade-outs."""
        if frame_no not in clip_next_cache:
            cur_e, nxt_e, _bw = pose_frame_entry(seq, min(frame_no, n_frames - 1))
            clip_next_cache[frame_no] = _pose_array(cur_e)
        return clip_next_cache[frame_no]

    # --- overlays (skipped entirely under --no-overlays) ---------------------
    rng = np.random.default_rng(int(cfg.get("seed", 6)))
    mists, mist_layers, eye_sprites, accent_rgba, particles = [], [], [], None, []
    eyes = cfg.get("eye_glows", [])
    if not no_overlays:
        for md in cfg.get("mist_bands", []):
            band = mist_band(W, H, float(md["y"]), int(md["height_px"]),
                             float(md["alpha"]), rng)
            mists.append((band, float(md.get("depth", 0.7)),
                          float(md.get("drift_x_px", 0.0)), float(md.get("drift_y_px", 0.0))))
        for md in cfg.get("mist_layers", []):
            mrng = np.random.default_rng(int(md.get("seed", 21)))
            layer = mist_puff_layer(W, H, md, mrng)
            mist_layers.append((layer, float(md.get("depth", 0.8)),
                                float(md.get("drift_x_px", 0.0)), float(md.get("drift_y_px", 0.0))))
        for e in eyes:
            r_px = int(e["radius_px"])
            eye_sprites.append((
                radial_sprite(r_px * 2, tuple(e["color_bgr"]), 1.0),
                radial_sprite(r_px + 8, tuple(e.get("core_color_bgr", e["color_bgr"])), 1.0),
                radial_sprite(int(r_px * 2 * float(e.get("halo_scale", 2.2))),
                              tuple(e["color_bgr"]), 1.0),
                radial_sprite(r_px * 2, tuple(e.get("dim_color_bgr", [26, 34, 32])), 1.0)))
        shell_glow = cfg.get("accent_glow")
        if shell_glow:
            am = feather(poly_mask((H, W), shell_glow["polygons"]),
                         int(shell_glow.get("feather_px", 14)))
            accent_rgba = np.zeros((H, W, 4), dtype=np.float32)
            accent_rgba[:, :, :3] = np.array(shell_glow["color_bgr"], dtype=np.float32)
            accent_rgba[:, :, 3] = am * 255.0
        pcfg = cfg.get("particles", {})
        if pcfg:
            prng = np.random.default_rng(int(cfg.get("seed", 6)) + 1)
            for _ in range(int(pcfg.get("count", 0))):
                particles.append((float(prng.uniform(0.03, 0.97)),
                                  float(prng.uniform(0.35, 0.85)),
                                  float(prng.uniform(1.0, 3.2)) * sx,
                                  float(prng.uniform(-14, 20)) * sx * mf,
                                  float(prng.uniform(-26, -6)) * sy * mf))

    grain_rng = np.random.default_rng(11)
    grain = (0.965 + grain_rng.random((H, W, 1)).astype(np.float32) * 0.06)
    yy, xx = np.mgrid[0:H, 0:W]
    dist = np.sqrt(((xx - W / 2) / (W / 2)) ** 2 + ((yy - H / 2) / (H / 2)) ** 2)
    vig = 1.0 - float(cfg.get("vignette", 0.14)) * np.clip(dist - 0.55, 0, None) ** 1.6
    vig = vig[:, :, None].astype(np.float32)

    cam = cfg.get("camera", {"zoom0": 1.0, "zoom1": 1.0,
                             "center0": [0.5, 0.5], "center1": [0.5, 0.5]})
    par = cfg.get("parallax", {"dx_px": 0.0, "dy_px": 0.0})
    # Shift model: panel_shift = parallax * panel_depth * p (panel_depth
    # defaults to 1.0 with a plate, else cfg value or 0 = locked panel).
    if "panel_depth" in cfg:
        panel_depth = float(cfg["panel_depth"])
    else:
        panel_depth = 1.0 if plate_big is not None else 0.0
    plate_factor = float(plate_cfg.get("parallax", 0.4)) if plate_cfg else 0.0
    warps = cfg.get("warps", []) or []

    shakes = cfg.get("camera_shake", []) or []
    if isinstance(shakes, dict):
        shakes = [shakes]

    if strip_1s_center is None:
        strip_1s_center = cfg.get("strip_1s_center", n_frames // 2)
    key_frames, strip_frames, strip_1s_frames = plan_outputs(
        n_frames, fps, strip_1s_center)
    key_out, strip_out, strip_1s_out = [], [], []
    if keyframe_dir:
        os.makedirs(keyframe_dir, exist_ok=True)
    os.makedirs(os.path.dirname(os.path.abspath(out_path)), exist_ok=True)
    cmd = ["ffmpeg", "-y", "-v", "error", "-f", "rawvideo", "-pix_fmt", "bgr24",
           "-s", "%dx%d" % (W, H), "-r", str(fps), "-i", "-",
           "-an", "-c:v", "libx264", "-preset", "medium", "-crf", "16",
           "-pix_fmt", "yuv420p", "-movflags", "+faststart", out_path]
    proc = subprocess.Popen(cmd, stdin=subprocess.PIPE)

    for frame in range(n_frames):
        t = frame / fps
        frac = frame / max(n_frames - 1, 1)
        p = ease_in_out(frac)

        # poses (with blend)
        cur_e, nxt_e, bw = pose_frame_entry(seq, frame)
        cur = _pose_array(cur_e)
        if nxt_e is None:
            img = cur.copy()
        else:
            nxt = _pose_array(nxt_e)
            if nxt_e.get("blend", "cut") == "tween":
                img = tween_blend(cur, nxt, bw,
                                  smear_trail=bool(nxt_e.get("smear_trail")))
            elif nxt_e.get("blend", "cut") == "smear":
                a_blur = cv2.GaussianBlur(cur, (0, 0), 3)
                b_blur = cv2.GaussianBlur(nxt, (0, 0), 3)
                img = (a_blur.astype(np.float32) * (1.0 - bw) +
                       b_blur.astype(np.float32) * bw)
            else:
                img = (cur.astype(np.float32) * (1.0 - bw) +
                       nxt.astype(np.float32) * bw)
            img = np.clip(img, 0, 255).astype(np.uint8)

        # video clips: replace the pose panel inside the clip span
        # (smear-blend the fade frames at both edges)
        for c_start, c_dur, player, ccfg in clips:
            if c_start <= frame < c_start + c_dur:
                cf = player.frame_at_offset(frame - c_start)
                fade_in = int(ccfg.get("fade_in_frames", 2))
                fade_out = int(ccfg.get("fade_out_frames", 2))
                k_in = frame - c_start
                k_out = (c_start + c_dur - 1) - frame
                # Plain crossfade, no blur (sharp<->blurred spikes step diffs).
                if fade_in > 0 and k_in < fade_in:
                    a = (k_in + 1) / (fade_in + 1)
                    img = np.clip(
                        img.astype(np.float32) * (1.0 - a)
                        + cf.astype(np.float32) * a,
                        0, 255).astype(np.uint8)
                elif fade_out > 0 and k_out < fade_out:
                    a = (fade_out - k_out) / (fade_out + 1)
                    nxt_img = pose_img_at(c_start + c_dur)
                    img = np.clip(
                        cf.astype(np.float32) * (1.0 - a)
                        + nxt_img.astype(np.float32) * a,
                        0, 255).astype(np.uint8)
                else:
                    img = cf

        # depth plate: subject matte over the slower plate
        panel_dx = float(par["dx_px"]) * panel_depth * p
        panel_dy = float(par["dy_px"]) * panel_depth * p
        if plate_big is not None:
            matte = matte_for(cur)
            if nxt_e is not None and bw > 0.0:
                matte = matte * (1.0 - bw) + matte_for(_pose_array(nxt_e)) * bw
            subj = _shift(img, panel_dx, panel_dy, W, H).astype(np.float32)
            plate_sh = _shift(plate_big, panel_dx * plate_factor,
                              panel_dy * plate_factor, W, H).astype(np.float32)
            a = _shift(matte, panel_dx, panel_dy, W, H)[:, :, None]
            img = np.clip(subj * a + plate_sh * (1.0 - a), 0, 255).astype(np.uint8)
        elif panel_dx or panel_dy:
            img = _shift(img, panel_dx, panel_dy, W, H)

        # warps (subject motion; masks authored off faces)
        for warp in warps:
            mapx, mapy = warp_field((H, W), warp, t)
            img = cv2.remap(img, mapx, mapy, cv2.INTER_LINEAR,
                            borderMode=cv2.BORDER_REPLICATE)

        comp = img.astype(np.float32)
        if not no_overlays:
            if accent_rgba is not None:
                shell_glow = cfg["accent_glow"]
                dx = float(par["dx_px"]) * float(shell_glow.get("depth", 0.55)) * p
                dy = float(par["dy_px"]) * float(shell_glow.get("depth", 0.55)) * p
                shifted = _shift(accent_rgba, dx, dy, W, H)
                ign = smoothstep(float(shell_glow.get("start", 0.3)),
                                 float(shell_glow.get("end", 0.75)), frac)
                a = shifted[:, :, 3:4] / 255.0 * (float(shell_glow.get("peak_alpha", 0.3)) * ign)
                comp = shifted[:, :, :3] * a + comp * (1.0 - a)
            for band, depth, drift_x, drift_y in mists + mist_layers:
                dx = float(par["dx_px"]) * depth * p + drift_x * frac
                dy = float(par["dy_px"]) * depth * p + drift_y * frac
                shifted = _shift(band, dx, dy, W, H)
                a = shifted[:, :, 3:4] / 255.0
                comp = shifted[:, :, :3] * a + comp * (1.0 - a)
        comp_u8 = np.clip(comp, 0, 255).astype(np.uint8)

        if not no_overlays:
            for e, (glow, core, halo, dim_spr) in zip(eyes, eye_sprites):
                dx = float(par["dx_px"]) * float(e.get("depth", 0.55)) * p
                dy = float(par["dy_px"]) * float(e.get("depth", 0.55)) * p
                cx = float(e["x"]) * W + dx
                cy = float(e["y"]) * H + dy
                ign = smoothstep(float(e.get("ignite_start", 0.3)),
                                 float(e.get("ignite_end", 0.7)), frac)
                alpha = float(e.get("base_alpha", 0.22)) + (
                    float(e.get("peak_alpha", 0.8)) - float(e.get("base_alpha", 0.22))) * ign
                dim_a = float(e.get("dim_alpha", 0.0)) * (1.0 - ign)
                if dim_a > 0.01:
                    paste_add(comp_u8, dim_spr, cx, cy, dim_a)
                paste_add(comp_u8, halo, cx, cy, alpha * float(e.get("halo_alpha", 0.45)))
                paste_add(comp_u8, glow, cx, cy, alpha)
                paste_add(comp_u8, core, cx, cy, alpha * 0.55)
            if particles:
                overlay = np.zeros((H, W, 3), dtype=np.uint8)
                for (px, py, rad, vx, vy) in particles:
                    cx = int((px * W + vx * frac) % W)
                    cy = int(py * H + vy * frac)
                    if 0 <= cy < H:
                        cv2.circle(overlay, (cx, cy), max(1, int(rad)),
                                   (38, 36, 34), -1, cv2.LINE_AA)
                blur = cv2.GaussianBlur(overlay, (5, 5), 0)
                maskp = (blur.max(axis=2, keepdims=True).astype(np.float32) / 255.0) * 0.35
                comp_u8 = (blur.astype(np.float32) * maskp +
                           comp_u8.astype(np.float32) * (1.0 - maskp)).astype(np.uint8)

        # ink bleed into the next panel
        if bleed_img is not None and t >= float(bleed_cfg.get("start", 0.0)):
            bt = (t - float(bleed_cfg["start"])) / max(0.01, float(bleed_cfg.get("dur", 0.6)))
            bmask = ink_bleed_mask((H, W), min(1.0, bt), int(bleed_cfg.get("seed", 5)))
            src = _shift(bleed_img, panel_dx, panel_dy, W, H).astype(np.float32)
            a = bmask[:, :, None]
            comp_u8 = np.clip(src * a + comp_u8.astype(np.float32) * (1.0 - a),
                              0, 255).astype(np.uint8)

        # camera: zoom + pan about the interpolated centre (eased)
        zoom = float(cam["zoom0"]) + (float(cam["zoom1"]) - float(cam["zoom0"])) * p
        cx_n = float(cam["center0"][0]) + (float(cam["center1"][0]) - float(cam["center0"][0])) * p
        cy_n = float(cam["center0"][1]) + (float(cam["center1"][1]) - float(cam["center0"][1])) * p
        m = np.float32([[zoom, 0, W / 2 - zoom * cx_n * W],
                        [0, zoom, H / 2 - zoom * cy_n * H]])
        for sh in shakes:
            at = int(sh.get("at_frame", 0))
            dur_f = max(1, int(sh.get("frames", 4)))
            if at <= frame < at + dur_f:
                # Smooth jolt: sine bump in one direction and back.
                # Alternating-sign offsets step the whole frame by
                # >10px/frame and blow the pop gate (measured: steps
                # 20-25 gray at the shake frames on b07 r1).
                k = frame - at
                amp = float(sh.get("amp_px", 4)) * float(
                    np.sin(np.pi * (k + 1) / (dur_f + 1)))
                m[0, 2] += np.float32(amp * float(sh.get("dx", 1.0)))
                m[1, 2] += np.float32(amp * float(sh.get("dy", 0.6)))
        frame_bgr = cv2.warpAffine(comp_u8, m, (W, H), flags=cv2.INTER_LINEAR,
                                   borderMode=cv2.BORDER_CONSTANT, borderValue=(0, 0, 0))
        frame_bgr = np.clip(frame_bgr.astype(np.float32) * grain * vig, 0, 255).astype(np.uint8)
        if frame in key_frames and keyframe_dir:
            idx = sorted(key_frames).index(frame) + 1
            key_out.append(write_keyframe(frame_bgr, keyframe_dir,
                                          keyframe_prefix, idx))
        if frame in strip_frames and strip_path:
            strip_out.append((frame, cv2.resize(frame_bgr, (480, 270),
                                                interpolation=cv2.INTER_AREA)))
        if frame in strip_1s_frames and strip_1s_path:
            strip_1s_out.append((frame, cv2.resize(frame_bgr, (480, 270),
                                                   interpolation=cv2.INTER_AREA)))
        proc.stdin.write(frame_bgr.tobytes())
        if frame % 30 == 0:
            print("frame %d/%d" % (frame + 1, n_frames), flush=True)
    proc.stdin.close()
    rc = proc.wait()
    for _s, _d, player, _c in clips:
        player.close()
    if rc != 0:
        raise SystemExit("ffmpeg encode failed rc=%d" % rc)

    write_strip(strip_out, strip_path)
    write_strip(strip_1s_out, strip_1s_path)
    return key_out


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--config", required=True)
    ap.add_argument("--out", required=True)
    ap.add_argument("--keyframes", default="")
    ap.add_argument("--keyframe-prefix", default="shot")
    ap.add_argument("--strip", default="")
    ap.add_argument("--strip-1s", default="")
    ap.add_argument("--strip-1s-center", type=int, default=None)
    ap.add_argument("--no-overlays", action="store_true")
    ap.add_argument("--draft", action="store_true",
                    help="960x540 at 12 fps, skip keyframes/strips (tuning)")
    args = ap.parse_args()
    keys = build(args.config, args.out, args.keyframes or None,
                 args.keyframe_prefix, no_overlays=args.no_overlays,
                 strip_path=args.strip or None,
                 strip_1s_path=args.strip_1s or None,
                 strip_1s_center=args.strip_1s_center, draft=args.draft)
    print("wrote", args.out)
    for k in keys:
        print("keyframe", k)


if __name__ == "__main__":
    main()
