"""Measure how much the camera moved in a take: frames at 0, 2, 4, 6 and 7.5 s.

Run (from productions/son-thuy/b-elemental):
  python -X utf8 film/measure_camtest.py film/takes/t07-summit-throw.mp4

For each pair of sampled frames it reports
  * mean absolute luma difference (0..255) and the share of pixels that changed strongly (>25)
  * the correlation of the two frames (1.0 = identical picture)
  * the dominant global translation from phase correlation, in pixels at 1920x1080
  * the same strong-change share over only the four outer border blocks (mostly background)
and writes film/camtest_metrics.json. A barely-moving camera gives low diff, high correlation
and a near-zero shift between neighbours.
"""
import json
import subprocess
import sys
from pathlib import Path

import numpy as np

HERE = Path(__file__).resolve().parent
TIMES = [0.0, 2.0, 4.0, 6.0, 7.5]
SW, SH = 480, 270  # analysis size; shifts are scaled to 1920x1080


def grab(video, t):
    r = subprocess.run(["ffmpeg", "-v", "error", "-ss", f"{t:.3f}", "-i", str(video), "-frames:v", "1",
                        "-vf", f"scale={SW}:{SH}:flags=area,format=gray", "-f", "rawvideo", "-"],
                       capture_output=True)
    if r.returncode != 0 or len(r.stdout) < SW * SH:
        raise SystemExit(f"could not read frame at {t}s: {r.stderr.decode('utf-8', 'replace')[-300:]}")
    return np.frombuffer(r.stdout[: SW * SH], dtype=np.uint8).reshape(SH, SW).astype(np.float32)


def phase_shift(a, b):
    """Dominant translation between a and b (pixels at analysis scale), via phase correlation."""
    wa = np.hanning(SH)[:, None] * np.hanning(SW)[None, :]
    fa = np.fft.fft2((a - a.mean()) * wa)
    fb = np.fft.fft2((b - b.mean()) * wa)
    r = fa * np.conj(fb)
    r /= np.abs(r) + 1e-9
    c = np.fft.ifft2(r).real
    iy, ix = np.unravel_index(np.argmax(c), c.shape)
    dy = iy if iy < SH // 2 else iy - SH
    dx = ix if ix < SW // 2 else ix - SW
    return float(dx) * 1920 / SW, float(dy) * 1080 / SH, float(c[iy, ix])


def border_mask():
    m = np.zeros((SH, SW), dtype=bool)
    m[: int(SH * 0.22), :] = True
    m[int(SH * 0.78):, :] = True
    m[:, : int(SW * 0.16)] = True
    m[:, int(SW * 0.84):] = True
    return m


def main():
    video = Path(sys.argv[1]).resolve()
    frames = [grab(video, t) for t in TIMES]
    bm = border_mask()
    rows = []
    print(f"{video.name}: frames at {', '.join(f'{t:g}' for t in TIMES)} s")
    print(f"  {'pair':<12} {'mean|d|':>8} {'>25 %':>7} {'corr':>6} {'shift x,y px':>16} {'peak':>5} {'border >25 %':>13}")
    for i in range(len(TIMES) - 1):
        a, b = frames[i], frames[i + 1]
        d = np.abs(a - b)
        mad = float(d.mean())
        strong = float((d > 25).mean() * 100)
        ca = a - a.mean()
        cb = b - b.mean()
        corr = float((ca * cb).sum() / (np.sqrt((ca * ca).sum() * (cb * cb).sum()) + 1e-9))
        sx, sy, peak = phase_shift(a, b)
        bstrong = float((d[bm] > 25).mean() * 100)
        rows.append({"from": TIMES[i], "to": TIMES[i + 1], "mean_abs_diff": round(mad, 2),
                     "strong_change_pct": round(strong, 1), "corr": round(corr, 3),
                     "shift_px": [round(sx, 1), round(sy, 1)], "shift_peak": round(peak, 3),
                     "border_strong_pct": round(bstrong, 1)})
        print(f"  {TIMES[i]:>4.1f}->{TIMES[i+1]:<4.1f} {mad:>8.2f} {strong:>6.1f}% {corr:>6.3f} "
              f"{sx:>7.0f},{sy:>6.0f} {peak:>5.2f} {bstrong:>12.1f}%")
    # first vs last
    a, b = frames[0], frames[-1]
    d = np.abs(a - b)
    ca, cb = a - a.mean(), b - b.mean()
    corr = float((ca * cb).sum() / (np.sqrt((ca * ca).sum() * (cb * cb).sum()) + 1e-9))
    first_last = {"mean_abs_diff": round(float(d.mean()), 2), "strong_change_pct": round(float((d > 25).mean() * 100), 1),
                  "corr": round(corr, 3), "border_strong_pct": round(float((d[bm] > 25).mean() * 100), 1)}
    print(f"  0.0->7.5 s: mean|d| {first_last['mean_abs_diff']}, strong {first_last['strong_change_pct']}%, corr {first_last['corr']}, border {first_last['border_strong_pct']}%")
    moved = (np.mean([r["border_strong_pct"] for r in rows]) > 25.0) and (corr < 0.75)
    verdict = "CAMERA MOVED (background changes clearly in every pair)" if moved else "CAMERA BARELY MOVED"
    print("  verdict: " + verdict)
    out = HERE / "camtest_metrics.json"
    out.write_text(json.dumps({"video": str(video), "times_s": TIMES, "pairs": rows, "first_last": first_last,
                               "verdict": verdict}, indent=1), encoding="utf-8")
    print(f"  wrote {out}")


if __name__ == "__main__":
    main()
