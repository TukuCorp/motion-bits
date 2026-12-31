"""The shared cutter on real clips made by ffmpeg.

Run: python -X utf8 -m pytest -p no:cacheprovider tests/test_cut.py
"""
import json
import subprocess
import sys
from pathlib import Path

import numpy as np
import pytest

ROOT = Path(__file__).resolve().parents[1]
sys.dont_write_bytecode = True
sys.path.insert(0, str(ROOT / "scripts"))
import cut  # noqa: E402


def ffmpeg(*args):
    subprocess.run(["ffmpeg", "-y", "-loglevel", "error", *map(str, args)], check=True)


@pytest.fixture(scope="module")
def takes(tmp_path_factory):
    """Two 3 s takes whose grey level names the frame (a: 20 + 2n, b: 230 - 2n), with a steady tone; and one short beep."""
    d = tmp_path_factory.mktemp("takes")
    for name, level, tone in (("a", "20+2*N", 440), ("b", "230-2*N", 660)):
        ffmpeg("-f", "lavfi", "-i", "color=c=gray:s=320x180:r=24:d=3", "-f", "lavfi", "-i", f"sine={tone}:d=3", "-vf", f"geq=lum='{level}':cb=128:cr=128", "-crf", 5, "-pix_fmt", "yuv420p", d / f"{name}.mp4")
    ffmpeg("-f", "lavfi", "-i", "sine=1000:d=0.1", d / "beep.wav")
    return d


def film(takes, name="film", **more):
    p = takes / f"{name}.json"
    p.write_text(json.dumps({"out": f"{name}.mp4", "size": [320, 180], **more}), encoding="utf-8")
    return p


def run(capsys, *args):
    code = cut.main([str(a) for a in args])
    return code, json.loads(capsys.readouterr().out)


def greys(path):
    raw = subprocess.run(["ffmpeg", "-loglevel", "error", "-i", str(path), "-f", "rawvideo", "-pix_fmt", "gray", "-"], capture_output=True, check=True).stdout
    return np.frombuffer(raw, np.uint8).reshape(-1, 180 * 320).mean(1)


def sound(path):
    raw = subprocess.run(["ffmpeg", "-loglevel", "error", "-i", str(path), "-ac", "1", "-ar", "48000", "-f", "f32le", "-"], capture_output=True, check=True).stdout
    return np.frombuffer(raw, np.float32)


def test_two_takes_become_one_film_with_the_right_frames_loudness_and_no_gap(takes, capsys):
    code, out = run(capsys, film(takes, shots=[{"take": "a.mp4", "parts": [[5, 41]]}, {"take": "b.mp4", "parts": [[10, 30, 2], [30, 54]], "gain": 0.5}], overlap=0.5))
    assert code == 0 and out["faults"] == [] and out["frames"] == 36 + 10 + 24 and out["cuts"] == [1.5]
    assert out["lufs"] == pytest.approx(-14, abs=0.5) and out["peak"] <= -1 and out["gaps_from"] == {"black": [], "frozen": [], "silent": []}
    # Every picture is the frame the list names: none lost, doubled or blended, at the cut or where the speed changes.
    a, b = greys(takes / "a.mp4"), greys(takes / "b.mp4")
    want = np.r_[a[5:41], b[10:30:2], b[30:54]]
    assert np.abs(greys(takes / "film.mp4") - want).max() < 1.0


def test_effects_land_on_their_part_and_black_ends_the_film(takes, capsys):
    shots = [{"take": "a.mp4", "gain": 0, "parts": [[0, 40, 2], [40, 60]], "sounds": [{"file": "beep.wav", "part": 1}]}, {"black": 6, "sounds": [{"file": "beep.wav", "at": 0.1}]}]
    code, out = run(capsys, film(takes, "hits", shots=shots, loudness=-20))
    assert out["frames"] == 20 + 20 + 6 and greys(takes / "hits.mp4")[-6:].max() < 20
    loud = np.abs(sound(takes / "hits.mp4")).reshape(-1, 480).max(1) > 0.02 if len(sound(takes / "hits.mp4")) % 480 == 0 else np.array([abs(x).max() > 0.02 for x in np.array_split(sound(takes / "hits.mp4"), 192)])
    on = np.flatnonzero(np.diff(np.r_[0, loud.astype(int)]) == 1) / len(loud) * len(sound(takes / "hits.mp4")) / 48000
    assert [round(float(x), 1) for x in on] == [0.8, 1.8]


def test_a_score_can_step_and_ramp(takes):
    assert cut.curve(0.4) == "volume=0.4"
    ffmpeg("-f", "lavfi", "-i", "anullsrc=r=48000:cl=mono:d=4", "-af", "aeval=1,asetnsamples=48," + cut.curve([[0, 0.2], [1, 0.2], [1, 0.6], [3, 1.0]]), "-c:a", "pcm_f32le", takes / "curve.wav")
    x = sound(takes / "curve.wav")
    assert [round(float(x[int(t * 48000)]), 2) for t in (0.5, 1.01, 2.0, 3.5)] == pytest.approx([0.2, 0.6, 0.8, 1.0], abs=0.02)


def test_a_film_on_disk_is_never_replaced_by_accident(takes, capsys):
    (takes / "kept.mp4").write_bytes(b"the accepted film")
    p = film(takes, "kept", shots=[{"take": "a.mp4", "parts": [[0, 24]]}])
    code, out = run(capsys, p)
    assert code == 2 and "already there" in out["stopped"] and (takes / "kept.mp4").read_bytes() == b"the accepted film"
    assert run(capsys, p, "--out", takes / "other.mp4")[0] == 0 and run(capsys, p, "--replace")[0] == 0


def test_sound_that_stops_early_is_a_fault(takes, capsys):
    p = film(takes, "short", shots=[{"take": "a.mp4", "parts": [[0, 72]]}])
    ffmpeg("-i", takes / "a.mp4", "-c:v", "copy", "-af", "atrim=0:1", takes / "short.mp4")
    code, out = run(capsys, p, "--check")
    assert code == 1 and any("sound stops at 1.0" in f for f in out["faults"])


@pytest.mark.parametrize("bad, says", [
    (dict(shots=[{"take": "a.mp4", "parts": [[0, 73]]}]), "72 frames"),
    (dict(shots=[{"take": "a.mp4", "parts": [[20, 40], [30, 50]]}]), "rising order"),
    (dict(shots=[{"take": "a.mp4", "parts": [[0, 20, 0.5]]}]), "speed 1 or more"),
    (dict(shots=[{"take": "a.mp4", "parts": [[0.5, 20]]}]), "whole frames"),
    (dict(shots=[{"take": "nowhere.mp4", "parts": [[0, 20]]}]), "missing file"),
    (dict(shots=[{"take": "a.mp4", "parts": [[0, 20]], "speed": 2}]), "unknown setting"),
    (dict(shots=[{"take": "a.mp4", "parts": [[0, 20]], "sounds": [{"file": "beep.wav", "part": 1}]}]), "no part 1"),
    (dict(shots=[]), "needs out and shots"),
])
def test_a_broken_list_stops_before_rendering(takes, capsys, bad, says):
    code, out = run(capsys, film(takes, "bad", **bad))
    assert code == 2 and says in out["stopped"] and not (takes / "bad.mp4").exists()
