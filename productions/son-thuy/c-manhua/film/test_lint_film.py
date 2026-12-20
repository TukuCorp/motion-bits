#!/usr/bin/env python3
"""Negative self-test for film/lint_film.py: each mutation of the real plan must trip its rule."""
from __future__ import annotations

import copy
import json
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))

from lint_film import FILM, LANE, lint  # noqa: E402

TAKES = json.loads((HERE / "takes.json").read_text(encoding="utf-8"))
EDL = json.loads((HERE / "edl.json").read_text(encoding="utf-8"))


def take(doc, tid):
    return next(t for t in doc["takes"] if t["id"] == tid)


def cut(doc, cid):
    return next(c for c in doc["cuts"] if c["id"] == cid)


def run(mutate, check_files=False):
    t = copy.deepcopy(TAKES)
    e = copy.deepcopy(EDL)
    mutate(t, e)
    errs, _ = lint(t, e, lane=LANE, check_files=check_files)
    return [c for c, _ in errs]


def expect(name, mutate, code, check_files=False):
    codes = run(mutate, check_files)
    ok = code in codes
    print(f"{'PASS' if ok else 'FAIL'}  {name:<52} expect {code:<4} got {sorted(set(codes))}")
    return ok


def baseline():
    errs, info = lint(TAKES, EDL, lane=LANE, check_files=False)
    return len(errs) == 0, info


# ---- tests --------------------------------------------------------------
def m_drop_take(t, e):
    t["takes"] = [x for x in t["takes"] if x["id"] != "T5"]
    e["cuts"] = [c for c in e["cuts"] if c["take"] != "T5"]
    t["takes"] = [x for x in t["takes"] if x["id"] != "T5"]
    for i, x in enumerate(t["takes"]):
        x["order"] = i + 1


def m_energy_dip(t, e):
    take(t, "T2")["energy"] = 1


def m_no_peak(t, e):
    take(t, "T7")["energy"] = 4
    take(t, "T6")["energy"] = 4
    take(t, "T5")["energy"] = 4


def m_adjacent_dir(t, e):
    cut(e, "c05")["direction"] = "L→R"


def m_same_dir(t, e):
    for x in t["takes"]:
        if x["id"] in ("T2",):
            x["screen_direction"] = "R→L"
    for x in t["exchanges"]:
        if x["id"] == "x2":
            x["direction"] = "R→L"


def m_long_fight_cut(t, e):
    c = cut(e, "c10")
    c["frames"], c["sec"], c["src_out"] = 90, 3.75, round(c["src_in"] + 90 / 24, 3)
    take(t, "T3")["planned_usable_seconds"] = 7.75


def m_scale_high(t, e):
    cut(e, "c17")["scale"] = 1.40


def m_scale_low(t, e):
    cut(e, "c17")["scale"] = 0.90


def m_slowmo(t, e):
    cut(e, "c12")["speed"] = 0.5


def m_one_cut_take(t, e):
    e["cuts"] = [c for c in e["cuts"] if c["id"] not in ("c26", "c27")]
    t8 = take(t, "T8")
    t8["cuts"] = ["c25"]
    t8["planned_usable_seconds"] = round(58 / 24, 3)
    e["captions"] = [c for c in e["captions"] if c["id"] != "cap3"]
    e["cuts"][-1]["beat"] = "resolve"


def m_action_no_reaction(t, e):
    cut(e, "c14")["beat"] = "action"


def m_ascii_caption(t, e):
    e["captions"][1]["vi"] = "Nuoc dang bao nhieu, nui len bay nhieu."


def m_ascii_name(t, e):
    e["captions"][1]["vi"] = "My Nuong go trong, nuoc dang bao nhieu, nuoi len bay nhieu."
    e["captions"][1]["vi"] = "Mỵ Nương gõ trống: nước dâng bao nhiêu, núi lên bấy nhiêu."
    t["takes"][0]["title"] = "My Nuong ties the sash on Son Tinh"


def m_caption_fourth(t, e):
    e["captions"].append({"id": "cap4", "cut": "c10", "vi": "Thêm một dòng.", "place": "x"})
    cut(e, "c10")["caption"] = "cap4"


def m_if_four_frames(t, e):
    e["impact_frames"][0]["frames"] = 4


def m_if_five(t, e):
    e["impact_frames"].append({"id": "IF5", "cut": "c18", "at_frame": 0, "frames": 2,
                               "look": "red and black impact"})
    cut(e, "c18")["fx"] = ["impact_frame"]


def m_if_outside(t, e):
    c = cut(e, e["impact_frames"][0]["cut"])
    e["impact_frames"][0]["at_frame"] = c["frames"] - 1


def m_src_overlap(t, e):
    c = cut(e, "c02")
    c["src_in"] = 0.5
    c["src_out"] = round(0.5 + c["frames"] / 24, 3)


def m_pilot_window(t, e):
    c = cut(e, "c04")
    c["frames"], c["sec"], c["src_out"] = 46, 1.9167, 1.917


def m_forbidden_fx(t, e):
    cut(e, "c08")["fx"] = ["crossfade"]


def m_vanish_punchin(t, e):
    for c in e["cuts"]:
        if c["take"] == "T2":
            c["scale"] = 1.0


def m_process_wording(t, e):
    pass  # file-level check exercised below


def main():
    ok = True
    base_ok, info = baseline()
    print(f"{'PASS' if base_ok else 'FAIL'}  baseline plan lints clean ({info.get('total_sec'):.3f} s, {info.get('cuts')} cuts)")
    ok &= base_ok
    ok &= expect("drop a take", m_drop_take, "T01")
    ok &= expect("fight energy dips", m_energy_dip, "T05")
    ok &= expect("fight energy never peaks at 5", m_no_peak, "T05")
    ok &= expect("cut direction != take direction", m_adjacent_dir, "E08")
    ok &= expect("adjacent exchanges share direction", m_same_dir, "T04")
    ok &= expect("fight cut over 3.5 s", m_long_fight_cut, "E03")
    ok &= expect("punch-in over 1.35x", m_scale_high, "E05")
    ok &= expect("scale below 1.0", m_scale_low, "E05")
    ok &= expect("slow-motion speed", m_slowmo, "E07")
    ok &= expect("take feeds only one cut", m_one_cut_take, "E04")
    ok &= expect("two action cuts in a row", m_action_no_reaction, "E09")
    ok &= expect("caption without diacritics", m_ascii_caption, "E11")
    ok &= expect("ASCII character name in prose", m_ascii_name, "E11")
    ok &= expect("fourth caption", m_caption_fourth, "E11")
    ok &= expect("impact frame 4 frames long", m_if_four_frames, "E12")
    ok &= expect("fifth impact frame", m_if_five, "E12")
    ok &= expect("impact frame past cut end", m_if_outside, "E12")
    ok &= expect("overlapping source ranges", m_src_overlap, "E06")
    ok &= expect("pilot cut inside excluded smoke window", m_pilot_window, "E06")
    ok &= expect("forbidden transition fx", m_forbidden_fx, "E13")
    ok &= expect("take with no punch-in crop", m_vanish_punchin, "E05")

    # file checks: missing start frame + banned prompt wording
    def m_missing_frame(t, e):
        take(t, "T3")["start_frame"] = "film/frames/DOES-NOT-EXIST.png"

    ok &= expect("missing start frame (files on)", m_missing_frame, "T08", check_files=True)

    tmp_prompt = HERE / "_scratch" / "bad_prompt_probe.txt"
    tmp_prompt.parent.mkdir(exist_ok=True)
    t = copy.deepcopy(TAKES)
    t3 = take(t, "T3")
    tmp_prompt.write_text("LOCK: x. Full-speed real-time action, never slow motion, no pause, no freeze, no warping.\n"
                          "MOTION: the rock explodes into ink spray.\n", encoding="utf-8")
    orig = t3["prompt_file"]
    t3["prompt_file"] = "film/_scratch/bad_prompt_probe.txt"
    try:
        errs, _ = lint(t, copy.deepcopy(EDL), lane=LANE, check_files=True)
        codes = [c for c, _ in errs]
    finally:
        tmp_prompt.unlink(missing_ok=True)
        t3["prompt_file"] = orig
    hit = "T08" in codes
    print(f"{'PASS' if hit else 'FAIL'}  {'banned ' + repr('explosion/ink spray') + ' wording in video prompt':<52} expect T08  got {sorted(set(codes))}")
    ok &= hit

    print("SELFTEST PASS" if ok else "SELFTEST FAIL")
    return 0 if ok else 1


if __name__ == "__main__":
    sys.exit(main())
