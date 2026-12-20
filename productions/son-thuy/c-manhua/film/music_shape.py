#!/usr/bin/env python3
"""Measure score candidates' loudness shape against the film arc and pick the better bed.

Arc (from edl.json, seconds): opening ceremony (tense) | fight rising | peak | final surge | release.
Usage: python -X utf8 film/music_shape.py film/music/music-A.wav [film/music/music-B.wav ...]
"""
from __future__ import annotations

import json
import subprocess
import sys
from pathlib import Path

import numpy as np

FILM = Path(__file__).resolve().parent
SR = 8000


def decode(path: Path) -> np.ndarray:
    r = subprocess.run(["ffmpeg", "-v", "error", "-i", str(path), "-ac", "1", "-ar", str(SR), "-f", "f32le", "-"],
                       capture_output=True)
    if r.returncode != 0:
        raise RuntimeError(r.stderr.decode("utf-8", "replace")[-300:])
    return np.frombuffer(r.stdout, dtype=np.float32)


def loudness(path: Path):
    r = subprocess.run(["ffmpeg", "-hide_banner", "-nostats", "-i", str(path), "-filter_complex", "ebur128=peak=true", "-f", "null", "-"],
                       capture_output=True, text=True, encoding="utf-8", errors="replace")
    tail = r.stderr[r.stderr.rfind("Summary:"):] if "Summary:" in r.stderr else ""
    I = TP = LRA = None
    for line in tail.splitlines():
        s = line.strip()
        if s.startswith("I:") and I is None:
            I = float(s.split()[1])
        if s.startswith("LRA:") and LRA is None:
            LRA = float(s.split()[1])
        if s.startswith("Peak:") and TP is None:
            TP = float(s.split()[1])
    return I, LRA, TP


def sections(edl):
    cuts = edl["cuts"]
    pos, spans = 0, []
    for c in cuts:
        spans.append((c["id"], c["take"], pos, pos + c["frames"]))
        pos += c["frames"]
    t = lambda fr: fr / 24.0
    by_take = {}
    for cid, tk, a, b in spans:
        by_take.setdefault(tk, [a, b])
        by_take[tk][1] = max(by_take[tk][1], b)
    return [
        ("tense opening (T1)", t(by_take["T1"][0]), t(by_take["T1"][1])),
        ("fight 1 pilot (P)", t(by_take["P"][0]), t(by_take["P"][1])),
        ("rising x2-x3 (T2-T4)", t(by_take["T2"][0]), t(by_take["T4"][1])),
        ("peak x4-x5 (T5-T6)", t(by_take["T5"][0]), t(by_take["T6"][1])),
        ("final surge x6 (T7)", t(by_take["T7"][0]), t(by_take["T7"][1])),
        ("release (T8)", t(by_take["T8"][0]), t(by_take["T8"][1])),
    ], t(pos)


def rms_db(x: np.ndarray, a: float, b: float) -> float:
    i, j = int(a * SR), min(len(x), int(b * SR))
    if j <= i:
        return -99.0
    seg = x[i:j]
    v = float(np.sqrt(np.mean(seg * seg)) + 1e-9)
    return 20.0 * np.log10(v)


def main():
    edl = json.loads((FILM / "edl.json").read_text(encoding="utf-8"))
    secs, total = sections(edl)
    print(f"film arc: total {total:.2f} s")
    for name, a, b in secs:
        print(f"  {a:6.2f}-{b:6.2f} s  {name}")
    target_rel = np.array([0.0, 1.0, 2.5, 3.5, 4.0, -2.5])  # relative dB-ish arc: quiet -> biggest -> release
    results = []
    for arg in sys.argv[1:]:
        p = Path(arg)
        if not p.is_file():
            print(f"missing {p}")
            continue
        x = decode(p)
        dur = len(x) / SR
        lead = 0.0
        nz = np.flatnonzero(np.abs(x) > 1e-3)
        if len(nz) and nz[0] / SR > 0.05:
            lead = nz[0] / SR
            x = x[nz[0]:]
            dur = len(x) / SR
        I, LRA, TP = loudness(p)
        print(f"\n== {p.name}: {dur:.2f} s after {lead:.2f} s leading silence (need >= {total:.2f} s)  I={I} LUFS LRA={LRA} TP={TP} dBTP")
        vals = []
        for k, (name, a, b) in enumerate(secs):
            a2, b2 = min(a, dur), min(b, dur)
            db = rms_db(x, a2, b2)
            vals.append(db)
            print(f"  {name:<24} {a2:6.2f}-{b2:6.2f}  RMS {db:6.1f} dBFS")
        # also 1-second profile at 2 s steps for overview
        prof = [round(float(rms_db(x, s, min(dur, s + 2.0))), 1) for s in np.arange(0, max(2.0, dur - 0.01), 2.0)]
        print("  2s RMS profile:", prof)
        valid = dur >= total - 0.05
        if all(v > -90 for v in vals):
            tgt = target_rel - target_rel.mean()
            cur = np.array(vals) - np.mean(vals)
            corr = float(np.dot(tgt, cur) / (np.linalg.norm(tgt) * np.linalg.norm(cur) + 1e-9))
        else:
            corr = -1.0
        print(f"  arc correlation with target {target_rel.tolist()}: {corr:+.3f}  length_ok={valid}")
        print(f"  duration_s={dur:.2f} I={float(I or 0):.2f} LRA={float(LRA or 0):.2f} TP={float(TP or 0):.2f}")
        results.append((p.name, corr, valid, dur, I))
    if len(results) > 1:
        ok = [r for r in results if r[2]]
        best = max(ok or results, key=lambda r: r[1])
        print(f"\nBEST by arc correlation: {best[0]} ({best[1]:+.3f})")


if __name__ == "__main__":
    main()
