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

from motion_gate import (  # noqa: E402
    POP_LOCAL_THRESHOLD,
    POP_THRESHOLD,
    gate,
    measure,
    pop_details,
    pop_score,
    shot_score,
)

B03 = ROOT / "runs" / "ink" / "assets" / "shots" / "b03.mp4"
B07 = ROOT / "runs" / "ink" / "assets" / "shots" / "b07.mp4"
V4 = ROOT / "runs" / "ink" / "tuong-gioi-ink-v4.mp4"
REF = ROOT.parent.parent / "source" / "binh-ngo" / "ref_showcase.mp4"
STILL = ROOT / "runs" / "_tmp" / "v5" / "still.mp4"
PANEL_B03 = ROOT / "panels" / "ink" / "b03.png"
B03_R1 = ROOT / "runs" / "_tmp" / "v5" / "b03.v5_r1.mp4"
B07_R1 = ROOT / "runs" / "_tmp" / "v5" / "b07.v5_r1.mp4"
B03_R2 = ROOT / "runs" / "_tmp" / "v5" / "b03.v5_r2.mp4"
B03_V5 = ROOT / "runs" / "ink" / "shots" / "b03.v5.mp4"
B03_JUDGED = ROOT / "runs" / "_tmp" / "v5" / "b03.v5_judged.mp4"
B07_V5 = ROOT / "runs" / "ink" / "shots" / "b07.v5.mp4"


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


def test_pop_gate():
    # v5tween golden (red first): the r1 pilots snap between held poses,
    # so pop_score must exceed the threshold on both copies; a still
    # must pass. Copies live in runs/_tmp/v5 (git-ignored, local only).
    ensure_still()
    for name, path in (("b03.r1", B03_R1), ("b07.r1", B07_R1)):
        if not path.exists():
            print(f"SKIP pop golden {name} absent: {path}")
            continue
        p = pop_score(str(path))
        assert p > POP_THRESHOLD, (name, p)
        print(f"PASS pop {name} FAILS as expected: pop={p:.3f} > {POP_THRESHOLD}")
    p_still = pop_score(str(STILL))
    assert p_still <= POP_THRESHOLD, p_still
    print(f"PASS pop still passes: pop={p_still:.3f} <= {POP_THRESHOLD}")
    # CLI --pop alone: still exits 0, r1 exits 1.
    script = ROOT / "runs" / "tools" / "motion_gate.py"
    for path, want in ((STILL, 0), (B03_R1, 1)):
        if not path.exists():
            continue
        proc = subprocess.run(
            [sys.executable, "-X", "utf8", str(script), str(path),
             "--pop-only", "--json"],
            capture_output=True, text=True, encoding="utf-8",
        )
        assert proc.returncode == want, (path, proc.returncode, proc.stdout)
        payload = json.loads(proc.stdout)
        assert payload["pop_pass"] is (want == 0), payload
    print("PASS CLI --pop-only: still exit 0, b03.r1 exit 1, JSON parses")
    # Combined gate: r1 motion passes but pop fails -> overall fail.
    if B03_R1.exists():
        res = gate(str(B03_R1), "A+", check_pop=True)
        assert res["score"] >= res["threshold"], res
        assert res["pop_pass"] is False and res["pass"] is False, res
        print(f"PASS gate --pop combined: motion {res['score']:.4f} passes "
              f"but pop {res['pop_score']:.3f} fails overall")


def test_pop_local_gate():
    # v5splice golden (TASK-02-09, red first): the round-2 pilot passed
    # the global pop check (1.74 <= 2.0) but the reviewer saw a 1-frame
    # lean->stand snap, because the snap is local and the whole-frame
    # mean dilutes it. The region-local check must FAIL the saved r2
    # copy (runs/_tmp/v5/b03.v5_r2.mp4, copied from the round-2 render
    # before re-rendering) and pass a static still.
    ensure_still()
    if not B03_R2.exists():
        print(f"SKIP pop_local golden r2 absent: {B03_R2}")
        return
    det = pop_details(str(B03_R2))
    assert det["pop_local_pass"] is False, det
    assert det["pop_local_score"] > POP_LOCAL_THRESHOLD, det
    print(f"PASS pop_local b03.r2 FAILS as expected: "
          f"pop_local={det['pop_local_score']:.3f} > {POP_LOCAL_THRESHOLD} "
          f"(global pop={det['pop_score']:.3f}, block={det.get('pop_local_block')}, "
          f"argmax_step={det.get('pop_local_argmax_step')})")
    det_still = pop_details(str(STILL))
    assert det_still["pop_local_pass"] is True, det_still
    print(f"PASS pop_local still passes: pop_local={det_still['pop_local_score']:.3f}")
    # v5popfix golden (red first): b07.v5's chain whips sustainedly
    # (~20 frames) through the quiet top-right block, so the active-span
    # rule must PASS it. The r2 snap above must still FAIL under the
    # same rule. The b03 golden is pinned to the frozen pre-fix1 copy
    # (runs/_tmp/v5/b03.v5_judged.mp4, pop_local 1.739 under this rule):
    # goldens test the detector on fixed inputs and must not be flipped
    # to match whatever the current shot render scores.
    for name, path, expect_pass in (("b07.v5", B07_V5, True),
                                    ("b03.v5_judged", B03_JUDGED, True)):
        if not path.exists():
            print(f"SKIP pop_local golden {name} absent: {path}")
            continue
        det_v5 = pop_details(str(path))
        assert det_v5["pop_local_pass"] is expect_pass, det_v5
        print(f"PASS pop_local {name} {'passes' if expect_pass else 'FAILS as expected'}: "
              f"pop_local={det_v5['pop_local_score']:.3f} "
              f"block={det_v5.get('pop_local_block')} "
              f"argmax_step={det_v5.get('pop_local_argmax_step')}")
    # Combined gate: r2 motion passes but pop_local fails -> overall fail.
    res = gate(str(B03_R2), "A+", check_pop=True)
    assert res["pop_local_pass"] is False and res["pass"] is False, res
    print(f"PASS gate --pop combined (local): motion {res['score']:.4f} "
          f"pop_local {res['pop_local_score']:.3f} fails overall")


def main():
    test_shot_score_hold_removal()
    test_still_edge()
    test_v4_shots_fail()
    test_v4_film_golden()
    test_ref_golden()
    test_pop_gate()
    test_pop_local_gate()
    test_cli()
    print("ALL PASS")


if __name__ == "__main__":
    main()
