"""Motion gate (PHASE-01): residual non-camera motion per video.

Specification (plan 2026-12-09-tg-ink-v5-motion-plan.html):
  sample at 8 fps, resize to 480 px wide grayscale; skip pairs whose
  mean abs diff is > 40 (hard cut); Farneback flow (0.5,3,15,3,5,1.2,0);
  sample flow on a 16 px grid; fit a similarity transform with
  cv2.estimateAffinePartial2D(RANSAC, thr=1.0) as the camera;
  cam = mean displacement predicted by the fit; moving = fraction of
  grid points whose residual |flow - fit| > 1.0 px.
Shot score = median moving, ignoring runs of <= 1.5 s where
moving < 1% (intentional short holds). Thresholds: A 10%, A+ 14%,
B 20%, C 6%.

Adapted from runs/_tmp/v5/motion_proto.py (measured 2026-12-09:
ref median moving 24.9%, v4 film 3.5%). The OpenCV RNG is seeded at
the start of measure() so RANSAC results are reproducible run to run.

CLI: python -X utf8 runs/tools/motion_gate.py <video> --tier A|A+|B|C [--json]
Exit 0 on pass, 1 on fail.
"""
import argparse
import json
import sys

import cv2
import numpy as np

THRESHOLDS = {"A": 0.10, "A+": 0.14, "B": 0.20, "C": 0.06}
HOLD_MAX_S = 1.5
HOLD_MOVING_MAX = 0.01


def measure(video: str, start: float = 0, dur: float | None = None):
    """Return [(t, cam_px, moving_frac)] per 1/8 s step from `start`."""
    cv2.setRNGSeed(0)
    cap = cv2.VideoCapture(video)
    if not cap.isOpened():
        cap.release()
        raise FileNotFoundError(f"cannot open video: {video}")
    fps = cap.get(cv2.CAP_PROP_FPS)
    if not fps or fps <= 0:
        fps = 30.0
    if start > 0:
        cap.set(cv2.CAP_PROP_POS_MSEC, start * 1000)
    step = max(1, round(fps / 8))
    rows = []
    prev = None
    i = 0
    try:
        while True:
            ok, frame = cap.read()
            if not ok:
                break
            t = start + i / fps
            i += 1
            if dur is not None and t > start + dur:
                break
            if (i - 1) % step:
                continue
            height = int(480 * frame.shape[0] / frame.shape[1])
            gray = cv2.cvtColor(
                cv2.resize(frame, (480, height)), cv2.COLOR_BGR2GRAY
            )
            if prev is not None:
                if np.abs(gray.astype(int) - prev).mean() > 40:
                    prev = gray  # hard cut: skip this pair
                    continue
                flow = cv2.calcOpticalFlowFarneback(
                    prev, gray, None, 0.5, 3, 15, 3, 5, 1.2, 0
                )
                h, w = gray.shape
                ys, xs = np.mgrid[8:h:16, 8:w:16]
                p0 = np.stack([xs.ravel(), ys.ravel()], 1).astype(np.float32)
                disp = flow[ys.ravel(), xs.ravel()]
                mat, _ = cv2.estimateAffinePartial2D(
                    p0, p0 + disp, method=cv2.RANSAC,
                    ransacReprojThreshold=1.0,
                )
                if mat is None:
                    cam = float(np.linalg.norm(disp.mean(0)))
                    residual = disp
                else:
                    predicted = p0 @ mat[:, :2].T + mat[:, 2]
                    cam = float(
                        np.linalg.norm(predicted - p0, axis=1).mean()
                    )
                    residual = (p0 + disp) - predicted
                moving = float((np.linalg.norm(residual, axis=1) > 1.0).mean())
                rows.append((float(t), cam, moving))
            prev = gray
    finally:
        cap.release()
    return rows


def shot_score(rows) -> float:
    """Median moving fraction with short holds (<= 1.5 s, moving < 1%)
    removed. A run's duration is its sample count times the median
    timestep (0.125 s at 8 fps). Returns 0.0 for empty/all-held input."""
    if not rows:
        return 0.0
    times = np.array([r[0] for r in rows], dtype=float)
    moving = np.array([r[2] for r in rows], dtype=float)
    if len(rows) > 1:
        dt = float(np.median(np.diff(times)))
        if not dt or dt <= 0:
            dt = 0.125
    else:
        dt = 0.125
    keep = np.ones(len(rows), dtype=bool)
    i = 0
    while i < len(rows):
        if moving[i] < HOLD_MOVING_MAX:
            j = i
            while j < len(rows) and moving[j] < HOLD_MOVING_MAX:
                j += 1
            if (j - i) * dt <= HOLD_MAX_S:
                keep[i:j] = False
            i = j
        else:
            i += 1
    kept = moving[keep]
    if kept.size == 0:
        return 0.0
    return float(np.median(kept))


def gate(video: str, tier: str) -> dict:
    """Measure `video` and compare its shot score to the tier threshold."""
    tier = str(tier).upper()
    if tier not in THRESHOLDS:
        raise ValueError(f"unknown tier {tier!r}; expected one of {sorted(THRESHOLDS)}")
    rows = measure(video)
    score = shot_score(rows)
    cam_mean = float(np.mean([r[1] for r in rows])) if rows else 0.0
    threshold = THRESHOLDS[tier]
    return {
        "score": score,
        "threshold": threshold,
        "pass": bool(score >= threshold),
        "cam_mean": cam_mean,
    }


def main(argv=None) -> int:
    parser = argparse.ArgumentParser(description="Residual-motion gate for a shot.")
    parser.add_argument("video", help="video file to measure")
    parser.add_argument("--tier", default="A", choices=sorted(THRESHOLDS),
                        help="motion tier (default A)")
    parser.add_argument("--json", action="store_true", help="print JSON")
    args = parser.parse_args(argv)
    result = gate(args.video, args.tier)
    result_out = {"video": args.video, "tier": args.tier, **result}
    if args.json:
        print(json.dumps(result_out, indent=2))
    else:
        verdict = "PASS" if result["pass"] else "FAIL"
        print(
            f"{verdict} {args.video} tier={args.tier} "
            f"score={result['score']:.4f} threshold={result['threshold']:.2f} "
            f"cam_mean={result['cam_mean']:.3f}px"
        )
    return 0 if result["pass"] else 1


if __name__ == "__main__":
    sys.exit(main())
