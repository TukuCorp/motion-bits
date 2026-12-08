"""Throwaway: gate all 14 v4 shots at their plan tiers, write compact JSON."""
import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
sys.path.insert(0, str(ROOT / "runs" / "tools"))
from motion_gate import gate, measure, shot_score  # noqa: E402
import numpy as np

TIERS = [
    ("b01", "B"), ("b02", "A"), ("b03", "A+"), ("b04", "A"),
    ("b05", "B"), ("b06", "A+"), ("b07", "B"), ("b08", "A"),
    ("b09a", "B"), ("b09b", "B"), ("b09c", "A"), ("b10", "A+"),
    ("b11", "A"), ("b12", "C"),
]
out = []
for beat, tier in TIERS:
    video = ROOT / "runs" / "ink" / "assets" / "shots" / f"{beat}.mp4"
    result = gate(str(video), tier)
    row = {"beat": beat, "tier": tier, **result}
    out.append(row)
    print(f"{beat} {tier} score={result['score']:.4f} thr={result['threshold']:.2f} "
          f"pass={result['pass']} cam={result['cam_mean']:.3f}", flush=True)

# Diagnostics for the golden cases: raw median vs shot_score (hold-removed).
diag = {}
for name, path in [
    ("v4_film", ROOT / "runs" / "ink" / "tuong-gioi-ink-v4.mp4"),
    ("ref_showcase", ROOT.parent.parent / "source" / "binh-ngo" / "ref_showcase.mp4"),
    ("b03", ROOT / "runs" / "ink" / "assets" / "shots" / "b03.mp4"),
    ("b07", ROOT / "runs" / "ink" / "assets" / "shots" / "b07.mp4"),
]:
    rows = measure(str(path))
    raw = float(np.median([r[2] for r in rows])) if rows else 0.0
    diag[name] = {"n_rows": len(rows), "raw_median": raw, "shot_score": shot_score(rows)}
    print(f"DIAG {name} rows={len(rows)} raw={raw:.4f} shot={shot_score(rows):.4f}", flush=True)

payload = {"shots": out, "diag": diag, "passing": sum(1 for r in out if r["pass"])}
dest = ROOT / "runs" / "_tmp" / "v5" / "gate14.json"
dest.write_text(json.dumps(payload, indent=2), encoding="utf-8")
print(f"WROTE {dest} passing={payload['passing']}/14")
