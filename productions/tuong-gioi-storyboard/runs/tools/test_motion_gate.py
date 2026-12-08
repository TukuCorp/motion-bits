"""Golden tests for runs/tools/motion_gate.py (PHASE-01, TASK-01-02).

Run from productions/tuong-gioi-storyboard/:
    python -X utf8 runs/tools/test_motion_gate.py
Plain asserts, exits 0/1, no pytest dependency (ASM-004).
"""
import json
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]  # productions/tuong-gioi-storyboard
sys.path.insert(0, str(ROOT / "runs" / "tools"))

from motion_gate import gate, measure, shot_score  # noqa: E402

B03 = ROOT / "runs" / "ink" / "assets" / "shots" / "b03.mp4"
B07 = ROOT / "runs" / "ink" / "assets" / "shots" / "b07.mp4"
V4 = ROOT / "runs" / "ink" / "tuong-gioi-ink-v4.mp4"
REF = ROOT.parent.parent / "source" / "binh-ngo" / "ref_showcase.mp4"
STILL = ROOT / "runs" / "_tmp" / "v5" / "still.mp4"
PANEL_B03 = ROOT / "panels" / "ink" / "b03.png"


def approx(value, expected, tol):
    return abs(value - expected) <= tol


def ensure_still():
    """2 s static still from panels/ink/b03.png (created only if missing)."""
    if STILL.exists():
        return
    STILL.parent.mkdir(parents=True, exist_ok=True)
    cmd = [
        "ffmpeg", "-y", "-loop", "1", "-framerate", "30",
        "-i", str(PANEL_B03), "-t", "2",
        "-pix_fmt", "yuv420p", str(STILL),
    ]
    subprocess.run(cmd, check=True, stdout=subprocess.DEVNULL,
                   stderr=subprocess.DEVNULL)


def make_rows(moving_values, dt=0.125):
    return [(i * dt, 0.0, float(m)) for i, m in enumerate(moving_values)]


def test_shot_score_hold_removal():
    # Short hold (1.0 s run below 1%) is removed before the median.
    rows = make_rows([0.0] * 8 + [0.10] * 6 + [0.30] * 6)
    assert approx(shot_score(rows), 0.20, 1e-9), shot_score(rows)
    # Boundary: a 1.5 s run (12 samples at 8 fps) is also removed.
    rows = make_rows([0.0] * 12 + [0.10] * 6 + [0.30] * 6)
    assert approx(shot_score(rows), 0.20, 1e-9), shot_score(rows)
    # Long hold (3.0 s) is kept, so the median stays at the hold value.
    rows = make_rows([0.0] * 24 + [0.10] * 6 + [0.30] * 6)
    assert shot_score(rows) == 0.0, shot_score(rows)
    # Empty / all-held inputs score 0.0 rather than raising.
    assert shot_score([]) == 0.0
    assert shot_score(make_rows([0.0] * 8)) == 0.0
    print("PASS shot_score hold-removal (short removed, long kept, empty=0)")


def test_still_edge():
    ensure_still()
    result = gate(str(STILL), "C")
    assert result["score"] == 0.0, result
    assert result["cam_mean"] < 0.05, result
    assert result["threshold"] == 0.06 and result["pass"] is False, result
    result_b = gate(str(STILL), "B")
    assert result_b["threshold"] == 0.20 and result_b["pass"] is False, result_b
    print("PASS static still edge: score 0.0, cam_mean < 0.05")


def test_v4_shots_fail():
    result = gate(str(B03), "A+")
    assert result["pass"] is False, result
    assert result["score"] < 0.08, result
    print("PASS b03 tier A+ fails gate, score < 0.08: "
          f"score={result['score']:.4f} cam_mean={result['cam_mean']:.3f}")
    result = gate(str(B07), "B")
    assert result["pass"] is False, result
    print("PASS b07 tier B fails gate: "
          f"score={result['score']:.4f} cam_mean={result['cam_mean']:.3f}")


def test_v4_film_golden():
    score = shot_score(measure(str(V4)))
    assert approx(score, 0.035, 0.01), score
    print(f"PASS v4 film median 0.035 +/- 0.01: score={score:.4f}")


def test_ref_golden():
    if not REF.exists():
        print(f"SKIP ref showcase absent: {REF}")
        return
    score = shot_score(measure(str(REF)))
    assert approx(score, 0.249, 0.03), score
    print(f"PASS ref showcase median 0.249 +/- 0.03: score={score:.4f}")


def test_cli():
    ensure_still()
    script = ROOT / "runs" / "tools" / "motion_gate.py"
    proc = subprocess.run(
        [sys.executable, "-X", "utf8", str(script), str(STILL),
         "--tier", "C", "--json"],
        capture_output=True, text=True, encoding="utf-8",
    )
    assert proc.returncode == 1, (proc.returncode, proc.stdout, proc.stderr)
    payload = json.loads(proc.stdout)
    assert payload["score"] == 0.0 and payload["pass"] is False, payload
    assert payload["threshold"] == 0.06, payload
    print("PASS CLI --tier C --json on still: exit 1, JSON parses, pass=false")


def main():
    test_shot_score_hold_removal()
    test_still_edge()
    test_v4_shots_fail()
    test_v4_film_golden()
    test_ref_golden()
    test_cli()
    print("ALL PASS")


if __name__ == "__main__":
    main()
