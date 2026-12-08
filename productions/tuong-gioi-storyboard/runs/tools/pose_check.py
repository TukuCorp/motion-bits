"""Consistency check of a pose drawing vs its base panel (PHASE-02).

A pose is a full-panel image edit: only the named subject may change.
This rejects edits whose background drifted (identity/line-weight drift
from the image model) or that changed nothing / everything.

    pose_check(panel, pose) -> {"ssim_bg": float, "changed_frac": float, "ok": bool}

ok when background SSIM >= 0.80 and 2% <= changed_frac <= 35%.
changed = max-channel abs diff > 18 (same threshold as the depth-plate
matte). ssim_bg = mean local SSIM (11x11 window) over unchanged pixels
(changed area dilated 5 px excluded), computed at 480 px wide.

CLI: python -X utf8 runs/tools/pose_check.py <panel> <pose> [--json]
Exit 0 on ok, 1 on reject.
"""
import argparse
import json
import sys

import cv2
import numpy as np

DIFF_THR = 18
SSIM_MIN = 0.80
CHANGED_MIN = 0.02
CHANGED_MAX = 0.35


def _load(path, shape=None):
    im = cv2.imread(str(path), cv2.IMREAD_COLOR)
    if im is None:
        raise FileNotFoundError(f"image not found: {path}")
    if shape is not None and im.shape[:2] != shape:
        im = cv2.resize(im, (shape[1], shape[0]), interpolation=cv2.INTER_LANCZOS4)
    return im


def _ssim_map(a, b):
    """Local SSIM map for float grayscale images in [0, 255]."""
    c1 = (0.01 * 255.0) ** 2
    c2 = (0.03 * 255.0) ** 2
    mua = cv2.blur(a, (11, 11))
    mub = cv2.blur(b, (11, 11))
    sa2 = cv2.blur(a * a, (11, 11)) - mua * mua
    sb2 = cv2.blur(b * b, (11, 11)) - mub * mub
    sab = cv2.blur(a * b, (11, 11)) - mua * mub
    num = (2 * mua * mub + c1) * (2 * sab + c2)
    den = (mua * mua + mub * mub + c1) * (sa2 + sb2 + c2)
    return num / np.maximum(den, 1e-9)


def pose_check(panel: str, pose: str) -> dict:
    base = _load(panel)
    alt = _load(pose, base.shape[:2])
    diff = np.abs(base.astype(int) - alt.astype(int)).max(axis=2)
    changed = diff > DIFF_THR
    changed_frac = float(changed.mean())

    h, w = base.shape[:2]
    sw = 480
    sh = max(1, int(round(sw * h / w)))
    ga = cv2.resize(cv2.cvtColor(base, cv2.COLOR_BGR2GRAY), (sw, sh)).astype(np.float32)
    gb = cv2.resize(cv2.cvtColor(alt, cv2.COLOR_BGR2GRAY), (sw, sh)).astype(np.float32)
    ssim = _ssim_map(ga, gb)
    changed_small = cv2.resize(changed.astype(np.uint8), (sw, sh),
                               interpolation=cv2.INTER_NEAREST)
    excl = cv2.dilate(changed_small, np.ones((11, 11), np.uint8)) > 0
    if excl.all():
        ssim_bg = 0.0
    else:
        ssim_bg = float(ssim[~excl].mean())
    ok = bool(ssim_bg >= SSIM_MIN and CHANGED_MIN <= changed_frac <= CHANGED_MAX)
    return {"ssim_bg": ssim_bg, "changed_frac": changed_frac, "ok": ok}


def main(argv=None) -> int:
    ap = argparse.ArgumentParser(description="Check a pose drawing against its panel.")
    ap.add_argument("panel")
    ap.add_argument("pose")
    ap.add_argument("--json", action="store_true")
    args = ap.parse_args(argv)
    res = pose_check(args.panel, args.pose)
    if args.json:
        print(json.dumps({"panel": args.panel, "pose": args.pose, **res}, indent=2))
    else:
        verdict = "OK" if res["ok"] else "REJECT"
        print(f"{verdict} {args.pose}: ssim_bg={res['ssim_bg']:.3f} "
              f"changed={res['changed_frac']:.3f}")
    return 0 if res["ok"] else 1


if __name__ == "__main__":
    sys.exit(main())
