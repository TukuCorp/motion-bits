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

POP CHECK (v5tween, 2026-12-09): pop_score(video) is the largest
single-step mean abs gray diff between consecutive frames at full fps
(480 px wide, steps > 40 skipped as hard cuts) divided by the shot's
median step diff. Gate fails when pop_score > POP_THRESHOLD. The brief
started at 6; measured on the evidence (runs/_tmp/v5/pop_probe.py):
r1 pilots b03 max/med = 13.84/2.52 = 5.49 and b07 = 9.05/3.31 = 2.74 —
the continuous warps inflate the median, so 6 would never fire on the
snap this check exists to catch. A static still's raw ratio is 49.6
from near-zero compression noise, so the denominator is floored at
1.0 gray level (below that, codec noise dominates). Constant tuned
once on that evidence to POP_THRESHOLD = 2.0: both r1 pilots fail,
the still passes (0.07), and a tweened transition spread over 8+
frames must keep its peak step within 2x the shot's normal step.
"""
import argparse
import json
import sys

import cv2
import numpy as np

THRESHOLDS = {"A": 0.10, "A+": 0.14, "B": 0.20, "C": 0.06}
HOLD_MAX_S = 1.5
HOLD_MOVING_MAX = 0.01
POP_THRESHOLD = 2.0  # tuned once on r1 evidence, see module docstring
POP_MEDIAN_FLOOR = 1.0  # gray levels; below this codec noise dominates
POP_HARD_CUT = 40.0
# Region-local pop check (v5splice, TASK-02-09). The brief's literal
# formula — per-step mean abs diff inside the union changed-region mask
# (|frame - first frame| > 18 on gray, dilated 8 px), score =
# max/median — was measured on the round-2 b03 pilot first: at 480 px
# wide the union mask covers 99.2% of the frame (the motivated camera
# push moves every textured edge past 18 within seconds), so the
# literal score degenerates to the global one (1.741 vs 1.740) and
# still passes the snap the reviewer caught. The local check therefore
# keeps that union mask but partitions it into a 3x3 grid of regions
# (160x90 px at 480 px wide): pop_local_score is the worst region's
# max/median step diff inside (region AND union mask), threshold 2.0.
# Measured on the same evidence: round-2 b03 = 2.84 (FAILS, argmax in
# the top-middle region at the p1->p2 tween switch), static still =
# ~0.1 (passes). The literal union score is still reported as
# pop_union_score for transparency; it does not gate.
POP_LOCAL_THRESHOLD = 2.0
POP_LOCAL_GRID = (3, 3)  # columns, rows at 480 px wide
POP_LOCAL_MIN_MASK_PX = 200  # skip regions with (almost) no changed mask
# Active-span rule (v5popfix, 2026-12-09): a region's denominator is the
# median of its ACTIVE steps (in-region diff > ACTIVE_FRACTION * region
# max, at least the 1.0 gray floor), not the whole-shot median — sustained
# motion through an otherwise quiet region (b07 chain whip, ~20 frames)
# is not a pop. Guard: the active median applies only when the longest
# active run has >= MIN_ACTIVE_RUN active steps, allowing gaps of up to
# ACTIVE_GAP low steps (motion on twos alternates high/low steps);
# otherwise the whole-shot median is used, so a 1-2 frame snap still
# scores against the baseline. Constants picked by measurement on
# b07.v5 / b03.v5_r2 / b03.v5 / still (attempt 1 of 3): at fraction
# 0.25/0.35 b07's second-worst block [2,1] stayed at 2.26/2.12 (FAIL);
# at 0.4 it was 1.970 (too close); at 0.5 b07 worst = 1.748 (pass),
# b03.v5 worst = 1.739 (pass), still = 0.0, and r2's snap block [1,0]
# has only 5 active steps in runs of 3+2 (< 6), so it falls back to the
# whole median and keeps its failing 2.838.
POP_LOCAL_ACTIVE_FRACTION = 0.5
POP_LOCAL_MIN_ACTIVE_RUN = 6
POP_LOCAL_ACTIVE_GAP = 2  # low steps allowed inside an active run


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


def _gray_frames(video: str) -> np.ndarray:
    """All frames as grayscale at 480 px wide, shape (n, h, w)."""
    cap = cv2.VideoCapture(video)
    if not cap.isOpened():
        cap.release()
        raise FileNotFoundError(f"cannot open video: {video}")
    frames = []
    try:
        while True:
            ok, frame = cap.read()
            if not ok:
                break
            height = int(480 * frame.shape[0] / frame.shape[1])
            frames.append(cv2.cvtColor(
                cv2.resize(frame, (480, height)), cv2.COLOR_BGR2GRAY))
    finally:
        cap.release()
    if not frames:
        return np.zeros((0, 0, 0), dtype=np.uint8)
    return np.stack(frames)


def _step_diffs(video: str) -> list[float]:
    """Mean abs gray diff per consecutive frame at full fps, 480 px wide.
    Steps > POP_HARD_CUT are dropped as hard cuts."""
    grays = _gray_frames(video)
    if len(grays) < 2:
        return []
    diffs = np.abs(grays[1:].astype(int) - grays[:-1].astype(int)).mean(axis=(1, 2))
    return [float(d) for d in diffs if d <= POP_HARD_CUT]


def _ratio(series) -> tuple[float, float, float, int]:
    """(max/median-floored score, max, median, argmax index into series)."""
    series = np.asarray(series, dtype=float)
    if series.size == 0:
        return 0.0, 0.0, 0.0, -1
    med = float(np.median(series))
    mx = float(series.max())
    return float(mx / max(med, POP_MEDIAN_FLOOR)), mx, med, int(np.argmax(series))


def _longest_active_run(act_idx, gap: int) -> int:
    """Most active steps in one run, allowing gaps of <= gap inactive
    steps between active ones (on-twos motion alternates high/low)."""
    best = cur = 0
    prev = None
    for i in act_idx:
        if prev is not None and int(i) - prev - 1 > gap:
            cur = 0
        cur += 1
        best = max(best, cur)
        prev = int(i)
    return best


def _local_ratio(series):
    """(score, max, denominator, argmax, n_active, longest_run) for one
    region under the active-span rule (see constants above). The
    denominator is the active-step median when a sustained active run
    exists, else the whole-shot median."""
    series = np.asarray(series, dtype=float)
    if series.size == 0:
        return 0.0, 0.0, 0.0, -1, 0, 0
    mx = float(series.max())
    arg = int(np.argmax(series))
    thr = max(POP_LOCAL_ACTIVE_FRACTION * mx, POP_MEDIAN_FLOOR)
    act = np.where(series > thr)[0]
    run = _longest_active_run(act, POP_LOCAL_ACTIVE_GAP)
    if act.size and run >= POP_LOCAL_MIN_ACTIVE_RUN:
        denom = float(np.median(series[act]))
    else:
        denom = float(np.median(series))
    return float(mx / max(denom, POP_MEDIAN_FLOOR)), mx, denom, arg, int(act.size), int(run)


def pop_details(video: str) -> dict:
    """Global pop_score plus raw max/median, the literal union-mask
    score (pop_union_*), and the region-local score (pop_local_*):
    worst 3x3 region's max/denominator step diff inside (region AND the
    union changed-region mask vs the first frame, dilated 8 px at
    480 px wide), denominator per the active-span rule (_local_ratio;
    reported as pop_local_median, with the worst block's active-step
    count/run in pop_local_active_steps/pop_local_active_run).
    Steps > POP_HARD_CUT (global) are dropped from all series, as in
    the global check."""
    out = {
        "pop_score": 0.0, "pop_max": 0.0, "pop_median": 0.0,
        "pop_union_score": 0.0, "pop_union_max": 0.0, "pop_union_median": 0.0,
        "pop_local_score": 0.0, "pop_local_max": 0.0, "pop_local_median": 0.0,
        "pop_local_block": None, "pop_local_argmax_step": -1,
        "pop_local_active_steps": 0, "pop_local_active_run": 0,
        "pop_local_pass": True,
    }
    grays = _gray_frames(video)
    if len(grays) < 2:
        return out
    diffs = np.abs(grays[1:].astype(int) - grays[:-1].astype(int))  # (steps,h,w)
    glob = diffs.mean(axis=(1, 2))
    keep = glob <= POP_HARD_CUT
    if not keep.any():
        return out
    kept_idx = np.where(keep)[0]
    kept_diffs = diffs[keep]
    score, mx, med, _ = _ratio(glob[keep])
    out.update(pop_score=score, pop_max=mx, pop_median=med)

    # Union changed-region mask vs the first frame (brief formula).
    union = np.zeros(grays.shape[1:], dtype=bool)
    for fr in grays:
        union |= np.abs(fr.astype(int) - grays[0].astype(int)) > 18
    kernel = cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (17, 17))  # 8 px radius
    union = cv2.dilate(union.astype(np.uint8) * 255, kernel) > 0
    if union.any():
        score_u, mx_u, med_u, _ = _ratio(kept_diffs[:, union].mean(axis=1))
        out.update(pop_union_score=score_u, pop_union_max=mx_u,
                   pop_union_median=med_u)

    # Region-local: same series inside each grid region AND the mask.
    h, w = grays.shape[1:]
    cols, rows = POP_LOCAL_GRID
    best = None
    for r in range(rows):
        y0, y1 = round(r * h / rows), round((r + 1) * h / rows)
        for c in range(cols):
            x0, x1 = round(c * w / cols), round((c + 1) * w / cols)
            m = union[y0:y1, x0:x1]
            if int(m.sum()) < POP_LOCAL_MIN_MASK_PX:
                continue
            series = kept_diffs[:, y0:y1, x0:x1][:, m].mean(axis=1)
            s, s_mx, s_med, s_arg, s_act, s_run = _local_ratio(series)
            if best is None or s > best[0]:
                best = (s, s_mx, s_med, [int(c), int(r)], int(kept_idx[s_arg]),
                        s_act, s_run)
    if best is not None:
        out.update(pop_local_score=best[0], pop_local_max=best[1],
                   pop_local_median=best[2], pop_local_block=best[3],
                   pop_local_argmax_step=best[4],
                   pop_local_active_steps=best[5],
                   pop_local_active_run=best[6])
    out["pop_local_pass"] = bool(out["pop_local_score"] <= POP_LOCAL_THRESHOLD)
    return out


def pop_score(video: str) -> float:
    """Largest single-step jump / median step diff (floored, see docstring)."""
    return pop_details(video)["pop_score"]


def pop_pass(video: str) -> bool:
    return pop_score(video) <= POP_THRESHOLD


def gate(video: str, tier: str, check_pop: bool = False) -> dict:
    """Measure `video` and compare its shot score to the tier threshold.
    With check_pop=True the overall pass also requires pop_score <=
    POP_THRESHOLD; the pop fields are then included in the result."""
    tier = str(tier).upper()
    if tier not in THRESHOLDS:
        raise ValueError(f"unknown tier {tier!r}; expected one of {sorted(THRESHOLDS)}")
    rows = measure(video)
    score = shot_score(rows)
    cam_mean = float(np.mean([r[1] for r in rows])) if rows else 0.0
    threshold = THRESHOLDS[tier]
    result = {
        "score": score,
        "threshold": threshold,
        "pass": bool(score >= threshold),
        "cam_mean": cam_mean,
    }
    if check_pop:
        det = pop_details(video)
        result.update(det)
        result["pop_threshold"] = POP_THRESHOLD
        result["pop_local_threshold"] = POP_LOCAL_THRESHOLD
        result["pop_pass"] = bool(det["pop_score"] <= POP_THRESHOLD)
        result["pop_local_pass"] = bool(
            det["pop_local_score"] <= POP_LOCAL_THRESHOLD)
        result["pass"] = bool(result["pass"] and result["pop_pass"]
                              and result["pop_local_pass"])
    return result


def main(argv=None) -> int:
    parser = argparse.ArgumentParser(description="Residual-motion gate for a shot.")
    parser.add_argument("video", help="video file to measure")
    parser.add_argument("--tier", default="A", choices=sorted(THRESHOLDS),
                        help="motion tier (default A)")
    parser.add_argument("--json", action="store_true", help="print JSON")
    parser.add_argument("--pop", action="store_true",
                        help="also require pop_score <= POP_THRESHOLD")
    parser.add_argument("--pop-only", action="store_true",
                        help="report only the pop check (no motion tier run)")
    args = parser.parse_args(argv)
    if args.pop_only:
        det = pop_details(args.video)
        pop_ok = det["pop_score"] <= POP_THRESHOLD
        local_ok = det["pop_local_score"] <= POP_LOCAL_THRESHOLD
        ok = bool(pop_ok and local_ok)
        out = {"video": args.video, **det, "pop_threshold": POP_THRESHOLD,
               "pop_local_threshold": POP_LOCAL_THRESHOLD,
               "pop_pass": bool(pop_ok), "pop_local_pass": bool(local_ok)}
        if args.json:
            print(json.dumps(out, indent=2))
        else:
            print(f"{'PASS' if ok else 'FAIL'} {args.video} pop_score="
                  f"{det['pop_score']:.3f} threshold={POP_THRESHOLD:.2f} "
                  f"max={det['pop_max']:.3f} median={det['pop_median']:.3f} "
                  f"pop_local={det['pop_local_score']:.3f} "
                  f"pop_local_pass={local_ok} block={det['pop_local_block']} "
                  f"argmax_step={det['pop_local_argmax_step']}")
        return 0 if ok else 1
    result = gate(args.video, args.tier, check_pop=args.pop)
    result_out = {"video": args.video, "tier": args.tier, **result}
    if args.json:
        print(json.dumps(result_out, indent=2))
    else:
        verdict = "PASS" if result["pass"] else "FAIL"
        extra = ""
        if "pop_score" in result:
            extra = (f" pop={result['pop_score']:.3f} pop_pass={result['pop_pass']}"
                     f" pop_local={result['pop_local_score']:.3f}"
                     f" pop_local_pass={result['pop_local_pass']}")
        print(
            f"{verdict} {args.video} tier={args.tier} "
            f"score={result['score']:.4f} threshold={result['threshold']:.2f} "
            f"cam_mean={result['cam_mean']:.3f}px{extra}"
        )
    return 0 if result["pass"] else 1


if __name__ == "__main__":
    sys.exit(main())
