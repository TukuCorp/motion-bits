"""Golden tests for build_anim.py + pose_check.py (PHASE-02, TASK-02-03).

Run from productions/tuong-gioi-storyboard/:
    python -X utf8 runs/tools/test_build_anim.py
Plain asserts, exits 0/1, no pytest dependency (ASM-004). Cases needing
the motion gate or the rendered pilots print SKIP when those files are
absent (same pattern as test_motion_gate.py's ref case).
"""
import subprocess
import sys
import time
from pathlib import Path

import cv2
import numpy as np

ROOT = Path(__file__).resolve().parents[2]  # productions/tuong-gioi-storyboard
sys.path.insert(0, str(ROOT / "runs" / "ink" / "tools"))
sys.path.insert(0, str(ROOT / "runs" / "tools"))

from build_anim import (  # noqa: E402
    ink_bleed_mask,
    pose_frame,
    register_pose,
    tween_blend,
    tween_subject_mask,
    warp_field,
)
from clip_player import ClipPlayer  # noqa: E402
from pose_check import pose_check  # noqa: E402

TMP = ROOT / "runs" / "_tmp" / "v5"
B03_V5 = ROOT / "runs" / "ink" / "shots" / "b03.v5.mp4"
B03_V5_NOOV = ROOT / "runs" / "ink" / "shots" / "b03.v5_noov.mp4"
PANEL_B07 = ROOT / "panels" / "ink" / "b07.png"


def disp_at(mapx, mapy, x, y):
    return float(mapx[y, x] - x), float(mapy[y, x] - y)


def test_warp_field_golden():
    # Plan PHASE-02 golden: identity far outside the mask; |delta| 3..6.5 px
    # inside near the pivot row at t=0.25 (sin peak, hz=1).
    warp = {"mask": [[0, 0], [0.1, 0], [0.1, 0.1], [0, 0.1]],
            "kind": "sway", "amp_px": 6, "hz": 1, "pivot": [0.05, 0.1]}
    mapx, mapy = warp_field((1080, 1920), warp, 0.25)
    dx, dy = disp_at(mapx, mapy, 1500, 1000)
    assert abs(dx) < 0.01 and abs(dy) < 0.01, (dx, dy)
    dx, dy = disp_at(mapx, mapy, 50, 96)
    mag = float(np.hypot(dx, dy))
    assert 3.0 <= mag <= 6.5, mag
    print(f"PASS warp_field sway golden: inside |d|={mag:.2f}px in [3,6.5], outside identity")


def test_warp_kinds():
    base = {"mask": [[0.4, 0.4], [0.6, 0.4], [0.6, 0.6], [0.4, 0.6]],
            "amp_px": 10, "hz": 1.0, "pivot": [0.5, 0.5], "feather_px": 20}
    shape = (540, 960)
    for kind in ("wave", "breathe", "rotate"):
        w = dict(base, kind=kind)
        mapx, mapy = warp_field(shape, w, 0.25)
        # rotate/breathe displace ~0 at the pivot, so probe off-centre too
        dx, dy = disp_at(mapx, mapy, 480, 260)
        dx2, dy2 = disp_at(mapx, mapy, 560, 320)
        assert np.hypot(dx, dy) > 1.0 or np.hypot(dx2, dy2) > 2.0, (kind, dx, dy, dx2, dy2)
        if kind in ("breathe", "rotate"):
            assert np.hypot(dx2, dy2) > 2.0, (kind, dx2, dy2)
        ox, oy = disp_at(mapx, mapy, 900, 500)
        assert abs(ox) < 0.01 and abs(oy) < 0.01, (kind, ox, oy)
    # sway flips sign half a period later at the same pixel
    w = dict(base, kind="sway")
    m1 = warp_field(shape, w, 0.25)
    m2 = warp_field(shape, w, 0.75)
    d1 = disp_at(m1[0], m1[1], 500, 270)[0]
    d2 = disp_at(m2[0], m2[1], 500, 270)[0]
    assert d1 * d2 < 0 and abs(d1) > 2.0, (d1, d2)
    print("PASS warp kinds wave/breathe/rotate move inside, identity outside; sway sign flips")


def _solid(v):
    return np.full((8, 8, 3), v, dtype=np.uint8)


def test_pose_frame():
    poses = [
        {"img": _solid(10), "hold_frames": 10, "blend": "cut"},
        {"img": _solid(110), "hold_frames": 10, "blend": "dissolve", "blend_frames": 4},
        {"img": _solid(210), "hold_frames": 10, "blend": "smear"},
    ]
    cur, nxt, w = pose_frame(poses, 0)
    assert nxt is None and w == 0.0 and int(cur[0, 0, 0]) == 10
    cur, nxt, w = pose_frame(poses, 9)
    assert nxt is None and int(cur[0, 0, 0]) == 10
    cur, nxt, w = pose_frame(poses, 10)  # dissolve window opens
    assert int(cur[0, 0, 0]) == 10 and int(nxt[0, 0, 0]) == 110 and w == 0.0
    _, _, w_mid = pose_frame(poses, 12)
    assert 0.3 < w_mid < 0.7, w_mid
    cur, nxt, w = pose_frame(poses, 14)
    assert int(cur[0, 0, 0]) == 110 and nxt is None
    cur, nxt, w = pose_frame(poses, 20)  # smear window (default 3 frames)
    assert int(cur[0, 0, 0]) == 110 and int(nxt[0, 0, 0]) == 210 and w == 0.0
    cur, nxt, w = pose_frame(poses, 999)  # past end: hold last pose
    assert int(cur[0, 0, 0]) == 210 and nxt is None and w == 0.0
    # cut blend: no dissolve window at the boundary
    cut = [{"img": _solid(1), "hold_frames": 5, "blend": "cut"},
           {"img": _solid(2), "hold_frames": 5, "blend": "cut"}]
    cur, nxt, w = pose_frame(cut, 5)
    assert int(cur[0, 0, 0]) == 2 and nxt is None and w == 0.0
    print("PASS pose_frame cut/dissolve/smear windows, past-end hold")


def test_tween():
    # Synthetic: a bright block translating right by 60px. The tween at
    # w=0.5 must put the block (its centroid) near the midpoint, as ONE
    # blob (no double-exposure ghost), and the subject mask must stay
    # local (not the whole frame).
    h, w = 270, 480
    # Textured patch translating by 60px (flat-uniform blocks are
    # pathological for Farneback: no interior flow).
    rng = np.random.default_rng(7)
    tex = np.clip(rng.normal(90, 28, (h, w, 3)), 0, 255)
    tex = cv2.GaussianBlur(tex, (5, 5), 0).astype(np.uint8)
    patch = np.clip(tex[90:180, 100:180].astype(int) + 110, 0, 255).astype(np.uint8)
    a = tex.copy(); a[90:180, 100:180] = patch
    b = tex.copy(); b[90:180, 160:240] = patch
    mask = tween_subject_mask(a, b)
    assert 0.01 < float(mask.mean()) < 0.6, float(mask.mean())
    # pose_frame_entry tween window: eased weights, overshoot at the end
    poses = [
        {"img": a, "hold_frames": 10, "blend": "cut"},
        {"img": b, "hold_frames": 20, "blend": "tween", "tween_frames": 8,
         "overshoot": 0.05},
    ]
    ws = [pose_frame(poses, 10 + k)[2] for k in range(8)]
    assert ws[0] > 0.0 and ws[-1] == 1.0, ws
    # eased up to the overshoot bump (<= 1 + overshoot), then settles back to 1.0
    assert max(ws) <= 1.05 + 1e-9, ws
    assert all(x <= y + 1e-9 for x, y in zip(ws[:-2], ws[1:-1])), ws
    mid = tween_blend(a, b, 0.5)
    band = slice(80, 190)
    bright = mid[band, :, 0] > 170
    ys, xs = np.where(bright)
    assert len(xs) > 1000, len(xs)
    centroid = float(xs.mean())
    # endpoint centroids (same band/threshold)
    ca = float(np.where(a[band, :, 0] > 170)[1].mean())
    cb = float(np.where(b[band, :, 0] > 170)[1].mean())
    expect = (ca + cb) / 2
    assert abs(centroid - expect) < 18, (centroid, expect)
    # one blob: bright width not much wider than a single block (80px)
    width = float(xs.max() - xs.min())
    assert width < 150, width
    print(f"PASS tween synthetic shift: mask={float(mask.mean()):.3f} "
          f"centroid={centroid:.1f} expect={expect:.1f} width={width:.0f}px, "
          f"eased ws={[round(x, 2) for x in ws]}")


def test_ink_bleed_mask():
    m0 = ink_bleed_mask((90, 160), 0.0, 7)
    m5 = ink_bleed_mask((90, 160), 0.5, 7)
    m1 = ink_bleed_mask((90, 160), 1.0, 7)
    assert m0.shape == (90, 160) and m0.min() >= 0.0 and m1.max() <= 1.0
    assert float(m0.mean()) < 0.05, float(m0.mean())
    assert float(m1.mean()) > 0.95, float(m1.mean())
    assert 0.15 < float(m5.mean()) < 0.85, float(m5.mean())
    assert float(m1.mean()) > float(m5.mean()) > float(m0.mean())
    print(f"PASS ink_bleed_mask growth: means {m0.mean():.3f} -> {m5.mean():.3f} -> {m1.mean():.3f}")


def test_pose_check():
    # Plan golden: identical panel vs itself -> changed 0.0, ok False.
    res = pose_check(str(PANEL_B07), str(PANEL_B07))
    assert res["changed_frac"] == 0.0, res
    assert res["ok"] is False, res
    assert res["ssim_bg"] > 0.99, res
    print(f"PASS pose_check identical: changed=0 ssim_bg={res['ssim_bg']:.3f} ok=False")

    TMP.mkdir(parents=True, exist_ok=True)
    rng = np.random.default_rng(3)
    panel = np.clip(rng.normal(120, 25, (270, 480, 3)), 0, 255).astype(np.uint8)
    pose = panel.copy()
    pose[50:150, 100:250] = np.clip(pose[50:150, 100:250].astype(int) + 90, 0, 255)  # ~9% changed
    p_panel = TMP / "test_pose_panel.png"
    p_pose = TMP / "test_pose_ok.png"
    cv2.imwrite(str(p_panel), panel)
    cv2.imwrite(str(p_pose), pose)
    res = pose_check(str(p_panel), str(p_pose))
    assert 0.02 <= res["changed_frac"] <= 0.35, res
    assert res["ssim_bg"] >= 0.80, res
    assert res["ok"] is True, res
    print(f"PASS pose_check local edit: changed={res['changed_frac']:.3f} ssim_bg={res['ssim_bg']:.3f} ok=True")

    wreck = np.clip(rng.normal(200, 40, panel.shape), 0, 255).astype(np.uint8)
    p_wreck = TMP / "test_pose_wreck.png"
    cv2.imwrite(str(p_wreck), wreck)
    res = pose_check(str(p_panel), str(p_wreck))
    assert res["ok"] is False, res
    print(f"PASS pose_check wreck rejected: changed={res['changed_frac']:.3f} ssim_bg={res['ssim_bg']:.3f} ok=False")


def _load_resize(path, w=1920, h=1080):
    im = cv2.imread(str(path))
    assert im is not None, path
    if im.shape[:2] != (h, w):
        im = cv2.resize(im, (w, h), interpolation=cv2.INTER_LANCZOS4)
    return im


def test_register_pose_b07p1():
    # Fix-round golden: b07_p1 aligned to its panel must drop the
    # background mean abs diff (fixed aligned-bg mask) below the
    # unaligned value. SKIP only if the pose file is absent.
    pose_path = ROOT / "panels/ink/poses/b07_p1.png"
    if not pose_path.exists():
        print(f"SKIP b07_p1 absent: {pose_path}")
        return
    panel = _load_resize(ROOT / "panels/ink/b07.png")
    pose = _load_resize(pose_path)
    aligned, info = register_pose(panel, pose, label="test b07_p1")
    assert info["applied"] is True, info
    assert info["mad_after"] < info["mad_before"], info
    assert info["inliers"] >= 20, info
    print(f"PASS register_pose b07_p1: bg_mad {info['mad_before']:.3f}->"
          f"{info['mad_after']:.3f} inliers={info['inliers']} "
          f"residual={info['residual_px']:.2f}px corner_disp={info['max_corner_disp_px']:.1f}px")


def test_register_pose_synthetic_shift():
    # A known 10,-6 px translation (plus a changed rectangle, standing
    # in for the moved subject) must be recovered: aligned bg MAD
    # drops and the estimated corner displacement is in that range.
    panel = _load_resize(ROOT / "panels/ink/b03.png", 960, 540)
    m = np.float32([[1, 0, 10], [0, 1, -6]])
    pose = cv2.warpAffine(panel, m, (960, 540), flags=cv2.INTER_LINEAR,
                          borderMode=cv2.BORDER_REPLICATE)
    pose[200:300, 400:560] = np.clip(pose[200:300, 400:560].astype(int) + 80, 0, 255)
    aligned, info = register_pose(panel, pose, label="test synthetic")
    assert info["applied"] is True, info
    assert info["mad_after"] < info["mad_before"], info
    assert info["max_corner_disp_px"] > 3.0, info
    print(f"PASS register_pose synthetic shift: bg_mad {info['mad_before']:.3f}->"
          f"{info['mad_after']:.3f} corner_disp={info['max_corner_disp_px']:.1f}px "
          f"residual={info['residual_px']:.2f}px")


def test_clip_player():
    # v5splice: the Flow clip player must seek/retime monotonically,
    # hold the last frame past EOF, and fail loudly on a missing file.
    src = ROOT / "runs" / "ink" / "flow" / "b07_p2-p3_clean3s.mp4"
    if not src.exists():
        print(f"SKIP clip player absent: {src}")
        return
    player = ClipPlayer(str(src), 480, 270, 30, panel_bgr=None, speed=2.0)
    try:
        f0 = player.frame_at_offset(0)
        f10 = player.frame_at_offset(10)  # source frame ~60 at speed 2
        assert f0.shape == (270, 480, 3) and f10.shape == (270, 480, 3)
        assert float(np.abs(f10.astype(int) - f0.astype(int)).mean()) > 1.0
        last = player.frame_at_offset(100000)  # past EOF: holds last frame
        again = player.frame_at_offset(100001)
        assert np.array_equal(last, again)
    finally:
        player.close()
    try:
        ClipPlayer(str(src) + ".missing", 480, 270, 30)
        raise AssertionError("missing clip did not raise")
    except FileNotFoundError:
        pass
    print("PASS clip_player: retimed frames differ, EOF holds last frame, "
          "missing src raises FileNotFoundError")


def test_pilot_gate_golden():
    try:
        from motion_gate import gate
    except ImportError:
        print("SKIP motion_gate module absent")
        return
    if not B03_V5.exists():
        print(f"SKIP pilot absent: {B03_V5}")
        return
    res = gate(str(B03_V5), "A+")
    assert res["pass"] is True and res["score"] >= 0.14, res
    # v5tween: b03 now has a motivated push-in (zoom 1.10->1.18); the
    # brief caps cam_mean at 1.0 px (was <0.3 for the locked camera).
    assert res["cam_mean"] <= 1.0, res
    print(f"PASS b03.v5 gate A+: score={res['score']:.4f} cam_mean={res['cam_mean']:.3f}")
    if B03_V5_NOOV.exists():
        res2 = gate(str(B03_V5_NOOV), "A+")
        assert res2["score"] >= 0.084, res2
        print(f"PASS b03.v5 --no-overlays gate: score={res2['score']:.4f} >= 0.084")
    else:
        print(f"SKIP no-overlays render absent: {B03_V5_NOOV}")


# Measured once on this machine (2026-12-09, v5popfix): full render of
# b07.v5.config.json at 1920x1080/30 (no keyframes/strips) = 256.6 s.
# v5fix1: b07 config rebuilt (f19/f20 clips, towers excluded); new full
# gate score measured 0.3451 on 2026-12-09 (see b07.v5.gate.json).
FULL_RENDER_S = 256.6
FULL_B07_SCORE = 0.3451


def test_draft_render():
    # TASK-05-00 golden: --draft renders b07 at 960x540/12 fps in
    # <= 30% of the full render time, gate score within +/-0.02 of full.
    from motion_gate import gate
    cfg = ROOT / "runs" / "ink" / "shots" / "b07.v5.config.json"
    out = TMP / "b07.v5_draft.mp4"
    TMP.mkdir(parents=True, exist_ok=True)
    script = ROOT / "runs" / "ink" / "tools" / "build_anim.py"
    t0 = time.time()
    proc = subprocess.run(
        [sys.executable, "-X", "utf8", str(script), "--config", str(cfg),
         "--out", str(out), "--draft"],
        capture_output=True, text=True, encoding="utf-8")
    wall = time.time() - t0
    assert proc.returncode == 0, (proc.stdout[-1000:], proc.stderr[-1000:])
    assert wall <= 0.30 * FULL_RENDER_S, (wall, FULL_RENDER_S)
    cap = cv2.VideoCapture(str(out))
    w = int(cap.get(cv2.CAP_PROP_FRAME_WIDTH))
    h = int(cap.get(cv2.CAP_PROP_FRAME_HEIGHT))
    fps = float(cap.get(cv2.CAP_PROP_FPS))
    cap.release()
    assert (w, h) == (960, 540) and abs(fps - 12) < 0.5, (w, h, fps)
    res = gate(str(out), "B")
    assert abs(res["score"] - FULL_B07_SCORE) <= 0.02, res
    print(f"PASS draft b07: {wall:.1f}s <= 30% of {FULL_RENDER_S}s full, "
          f"960x540@12fps, score={res['score']:.4f} within 0.02 of {FULL_B07_SCORE}")


def main():
    test_warp_field_golden()
    test_warp_kinds()
    test_pose_frame()
    test_tween()
    test_ink_bleed_mask()
    test_pose_check()
    test_register_pose_synthetic_shift()
    test_register_pose_b07p1()
    test_clip_player()
    test_pilot_gate_golden()
    test_draft_render()
    print("ALL PASS")


if __name__ == "__main__":
    main()
