"""Omni shot tool on real clips made by ffmpeg, and its credit guard on Flow's real wording. No browser, no credits.

Run: python -X utf8 -m pytest -p no:cacheprovider tests
"""
import contextlib
import json
import subprocess
import sys
from pathlib import Path

import pytest

ROOT = Path(__file__).resolve().parents[1]
sys.dont_write_bytecode = True
sys.path.insert(0, str(ROOT / "scripts"))
import motion_check  # noqa: E402
import omni_shot  # noqa: E402

flow = omni_shot.omni.flow
ASK = ("I'll generate 1 video using Omni 1.2 Flash at 720p, 16:9, and 10 seconds with your attached image as a reference.\n"
       "Would you like me to kick off this 1 video generation, costing {} credits?\nApprove\nReject")


def ffmpeg(*args):
    subprocess.run(["ffmpeg", "-y", "-loglevel", "error", *map(str, args)], check=True)


def clip(path, picture, seconds=2):
    ffmpeg("-f", "lavfi", "-i", f"{picture}=s=1280x720:r=24:d={seconds}", "-f", "lavfi", "-i", f"sine=440:d={seconds}", "-pix_fmt", "yuv420p", "-shortest", path)


def shot(folder, head="refs: ref.png\n", still="STILL\na man\n", take="TAKE\nhe walks\n", cap=60):
    p = folder / "walk.txt"
    p.write_text(f"project: t\ncap: {cap}\n{head}{still}{take}", encoding="utf-8")
    return p


@pytest.fixture
def desk(tmp_path, monkeypatch):
    """A private ledger, and a stand-in browser that quotes `price` and records which button was pressed."""
    seen = {"price": 30, "pressed": []}
    monkeypatch.setattr(flow, "HOME", tmp_path / "banana")
    monkeypatch.setattr(flow, "LEDGER", tmp_path / "banana/ledger.jsonl")
    monkeypatch.setattr(flow, "one_tab", lambda url, *a: contextlib.nullcontext("tab"))
    monkeypatch.setattr(flow, "stage", lambda paths: list(paths))
    monkeypatch.setattr(flow, "listing", lambda ext: set())
    monkeypatch.setattr(flow, "browse", lambda *a, **k: pytest.fail("reached the real browser"))

    def new_file(before, ext):
        clip(tmp_path / "download.mp4", "testsrc2")
        return tmp_path / "download.mp4"

    def step(tab, name, *a, **k):
        if name == "decide":
            seen["pressed"].append(k["decision"])
        if name == "video_start":
            seen["prompt"] = k["prompt"]
        return {"submitted": True, "url": "chat", "question": ASK.format(seen["price"]), "label": "720p Original size"}
    monkeypatch.setattr(flow, "new_file", new_file)
    monkeypatch.setattr(flow, "step", step)
    ffmpeg("-f", "lavfi", "-i", "testsrc2=s=1280x720", "-frames:v", "1", tmp_path / "walk.png")
    return seen


def run(capsys, *args):
    code = omni_shot.main([str(a) for a in args])
    return code, json.loads(capsys.readouterr().out)


def test_paid_take_is_logged_checked_and_never_bought_twice(tmp_path, desk, capsys):
    s = shot(tmp_path)
    code, out = run(capsys, s, "--pay", 30)
    assert code == 0 and desk["pressed"] == ["Approve"] and flow.spent("t") == 30
    assert "he walks" in desk["prompt"] and "a man" not in desk["prompt"]
    assert out["frames"] == 48 and (tmp_path / "walk.sheet.jpg").exists() and (tmp_path / "walk.check.json").exists()
    (tmp_path / "walk.mp4").unlink()  # a lost file must lead to --fetch, not to a second purchase
    code, out = run(capsys, s, "--pay", 30)
    assert code == 2 and "already bought" in out["stopped"] and flow.spent("t") == 30


@pytest.mark.parametrize("price", [29, 31, 300])
def test_any_other_live_price_is_rejected(tmp_path, desk, capsys, price):
    desk["price"] = price
    code, out = run(capsys, shot(tmp_path), "--pay", 30)
    assert code == 2 and desk["pressed"] == ["Reject"] and flow.spent("t") == 0 and not (tmp_path / "walk.mp4").exists()


def test_cap_is_rejected(tmp_path, desk, capsys):
    flow.log(kind="video", project="t", out="other.mp4", credits=31)
    code, out = run(capsys, shot(tmp_path, cap=60), "--pay", 30)
    assert code == 2 and desk["pressed"] == ["Reject"] and flow.spent("t") == 31


def test_nothing_reaches_the_browser_without_a_still_or_with_a_wrong_amount(tmp_path, desk, capsys):
    s = shot(tmp_path)
    assert run(capsys, s, "--pay", 15)[0] == 2
    (tmp_path / "walk.png").unlink()
    assert run(capsys, s, "--pay", 30)[0] == 2
    assert run(capsys, s, "--fetch")[0] == 2
    assert desk["pressed"] == [] and "prompt" not in desk


@pytest.mark.parametrize("bad", [dict(take=""), dict(still=""), dict(head="start: a.mp4 3\n"), dict(head="colour: red\n")])
def test_a_broken_shot_file_stops(tmp_path, desk, capsys, bad):
    code, out = run(capsys, shot(tmp_path, **bad))
    assert code == 2 and out["stopped"] and desk["pressed"] == []


def test_a_shot_can_open_on_a_frame_of_the_last_one(tmp_path, desk, capsys):
    clip(tmp_path / "first.mp4", "testsrc2")
    (tmp_path / "walk.png").unlink()
    s = shot(tmp_path, head="start: first.mp4 30\n", still="")
    assert run(capsys, s)[0] == 0
    frame = motion_check.frames(tmp_path / "walk.png")[0]
    away = [motion_check.step(frame, f) for f in motion_check.frames(tmp_path / "first.mp4")]
    assert away.index(min(away)) == 30
    ffmpeg("-ss", 30 / 24, "-i", tmp_path / "first.mp4", tmp_path / "walk.mp4")  # a take that really does start on that frame
    code, out = run(capsys, s, "--check")
    assert code == 0 and out["join"]["join_at"] == round(31 / 24, 2) and out["join"]["step_over_join"] < 3 * out["join"]["median_step_before"]
    assert (tmp_path / "walk.joined.mp4").exists()


def test_motion_check_finds_a_freeze_and_a_jump(tmp_path):
    ffmpeg("-f", "lavfi", "-i", "testsrc2=s=1280x720:r=24:d=1", "-vf", "tpad=stop_mode=clone:stop_duration=1", "-pix_fmt", "yuv420p", tmp_path / "freeze.mp4")
    still = motion_check.motion(motion_check.frames(tmp_path / "freeze.mp4"))["still"]
    assert len(still) == 1 and still[0]["from"] == pytest.approx(1, abs=0.1) and still[0]["to"] > 1.8
    ffmpeg("-f", "lavfi", "-i", "color=c=gray:s=1280x720:r=24:d=1", "-f", "lavfi", "-i", "color=c=white:s=1280x720:r=24:d=1", "-filter_complex", "concat=n=2", "-pix_fmt", "yuv420p", tmp_path / "jump.mp4")
    assert [j["at"] for j in motion_check.motion(motion_check.frames(tmp_path / "jump.mp4"))["jumps"]] == [1.0]


def test_a_second_buyer_waiting_for_the_browser_is_refused(tmp_path, desk, capsys, monkeypatch):
    def tab(url, *a):  # the first run buys the shot while this one waits for the lock
        flow.log(kind="video", project="t", out=str(tmp_path / "walk.mp4"), credits=30, chat="chat")
        return contextlib.nullcontext("tab")
    monkeypatch.setattr(flow, "one_tab", tab)
    code, out = run(capsys, shot(tmp_path), "--pay", 30)
    assert code == 2 and "already bought" in out["stopped"] and desk["pressed"] == [] and flow.spent("t") == 30


def test_a_crash_right_after_approve_is_still_on_record(tmp_path, desk, capsys, monkeypatch):
    real = flow.step

    def step(tab, name, *a, **k):
        out = real(tab, name, *a, **k)
        if k.get("decision") == "Approve":
            raise flow.Stop("the browser stopped answering")
        return out
    monkeypatch.setattr(flow, "step", step)
    s = shot(tmp_path)
    assert run(capsys, s, "--pay", 30)[0] == 2 and flow.spent("t") == 30
    code, out = run(capsys, s, "--pay", 30)
    assert code == 2 and "already bought" in out["stopped"] and desk["pressed"] == ["Approve"]


def test_a_dot_in_the_name_does_not_borrow_another_shots_files(tmp_path):
    s = omni_shot.read(shot(tmp_path).rename(tmp_path / "walk.v2.txt"))
    assert [p.name for p in (s.png, s.mp4, s.sheet, s.joined)] == ["walk.v2.png", "walk.v2.mp4", "walk.v2.sheet.jpg", "walk.v2.joined.mp4"]


def test_a_start_too_early_to_measure_is_refused_before_paying(tmp_path, desk, capsys):
    code, out = run(capsys, shot(tmp_path, head="start: first.mp4 11\n", still=""), "--pay", 30)
    assert code == 2 and "12" in out["stopped"] and desk["pressed"] == []
