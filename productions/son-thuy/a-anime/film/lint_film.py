#!/usr/bin/env python3
"""Lint the stage-1 film plan for lane stfa (a-anime): takes.json + edl.json.

Rules checked (phase 2 brief, stage 1):
  * 8 new takes + the already-paid pilot = 9 takes; 1 opens, 1 closes, 6 new + pilot are fight.
  * Per take: id, exchange, start frame, prompt file, planned usable seconds, cuts, axis, energy 1-5.
  * Start frames exist at 1920x1080; new takes cite style + the sheets of those in shot + location,
    with every image's role named by position in the frame prompt; prompts carry LOCK + MOTION and
    the no-slow-motion / no-pause / no-freeze / no-warp wording, and avoid banned hit words.
  * EDL runs 60-70 s at 24 fps on a frame grid; each take feeds 2-3 cuts; fight cuts 0.8-3.5 s.
  * Every action cut is immediately followed by its reaction cut (action -> reaction -> consequence).
  * Size varies with punch-in crops 1.00-1.35x (crop stays inside the frame).
  * No slow motion below 0.85x; at most 2 painted stills of <= 2.5 s, only outside the fight and
    only fully under a title/caption; at most 3 Vietnamese captions with exact diacritics.

Usage:
  python -X utf8 film/lint_film.py            # lint the real plan
  python -X utf8 film/lint_film.py --selftest # lint + planted-fault self-test
"""
from __future__ import annotations

import copy
import json
import re
import sys
import tempfile
from pathlib import Path

FILM = Path(__file__).resolve().parent
FPS = 24
W, H = 1920, 1080
TAKE_FRAMES = 192  # 8.0 s at 24 fps

ALLOWED_CAMERA_MOVES = [
    "half orbit around the clash",
    "chase cam low behind a runner",
    "rides the wave or flying rock to its target",
    "crane dive from the sky to ground level",
    "whip from attacker to defender",
    "fall beside the falling man",
    "under-the-leap worm's-eye pass",
    "fast pull-back revealing the giant scale",
    "spiral up the mountain as it rises",
]

# brief3-camera: camera locks are banned. Words like keep/same/stays are fine for
# faces, clothes, weather and place, so patterns only bite when they touch the camera.
LOCK_CAMERA_WORDS = r"\b(cameras?|lens|lenses|shot|shots|angle|angles|view|views|framing|zoom|pan|tilt)\b"
BANNED_CAMERA_PATTERNS = [
    (r"\bside[- ]on\b", "side-on"),
    (r"\bstatic\b", "static"),
    (r"\bsteady\b", "steady"),
    (r"\bfixed\s+(camera|lens|shot|angle|view|frame)\b", "fixed camera/shot"),
    (r"\b(camera|lens)\b[^.;!?]{0,45}\b(fixed|steady|static|locked|still|hold|holds|holding|stays?|remains?|same|keeps?)\b",
     "camera + lock word"),
    (r"\b(keep|keeps|keeping|hold|holds|holding|lock|locked|fix|fixed|maintain|maintains|stay|stays|remain|remains)\b"
     r"[^.;!?]{0,45}\b(camera|lens|shot|angle|view|framing)\b", "lock word + camera"),
    (r"\b(same camera|locked camera|fixed camera|still camera|static camera|steady cam|locked-off)\b", "camera lock phrase"),
    (r"\b(camera|shot|frame|view)\s+(holds?|stays?|remains?|is held|is fixed|is locked)\b", "camera holds/stays"),
]


def camera_prompt_errors(txt: str):
    """Validate a rewritten prompt against brief3-camera.md rules."""
    errs = []
    m = re.search(r"LOCK:\s*(.*?)\s*MOTION:\s*(.*)", txt, flags=re.S | re.I)
    if not m:
        return ["missing LOCK: / MOTION: sections"]
    lock, motion = m.group(1), m.group(2)
    if re.search(LOCK_CAMERA_WORDS, lock, flags=re.I):
        errs.append(f"LOCK mentions camera/framing words; LOCK covers style, faces, clothes, weather and place only")
    for pat, label in BANNED_CAMERA_PATTERNS:
        if re.search(pat, txt, flags=re.I | re.S):
            errs.append(f"camera-lock wording banned by brief3-camera: {label}")
    if not re.match(r"\s*CAMERA\s*:", motion, flags=re.I):
        errs.append("MOTION must open with CAMERA: (the camera move opens the MOTION text)")
        return errs
    parts = re.split(r"\bACTION\s*:", motion, maxsplit=1, flags=re.I)
    if len(parts) != 2:
        errs.append("MOTION needs CAMERA: ... then ACTION: ...")
        cam = parts[0].split(":", 1)[1]
    else:
        cam = parts[0].split(":", 1)[1]
    cam_l = cam.lower()
    if len(cam.split()) < 30:
        errs.append("CAMERA opening is too thin: needs where it starts, what it passes, where it ends, at speed")
    if not re.search(r"\b(starts?|begins?|starting|beginning)\b", cam_l):
        errs.append("CAMERA opening needs a start position (starts/begin)")
    if not re.search(r"\b(ends?|ending|finish(es)?)\b", cam_l):
        errs.append("CAMERA opening needs an end position (ends/to end)")
    if not re.search(r"\bdegrees?\b", cam_l):
        errs.append("CAMERA opening must state the turn in degrees (>=60)")
    if not re.search(r"\bmeters?\b", cam_l):
        errs.append("CAMERA opening must state the travel in meters (>=15)")
    if not re.search(r"\b(orbit|chase|rides?|riding|crane|dives?|drives?|whips?|falls?|falling|worm'?s-eye|pull-back|"
                     r"pulls? back|spirals?|spiralling|spiraling|tracks?|sweeps?|skims?|glides?|arcs?)\b", cam_l):
        errs.append("CAMERA opening names no physical camera move")
    if "slow push" in cam_l or "zoom" in cam_l:
        errs.append("CAMERA opening is a slow push-in/zoom, not a camera move")
    return errs

ALLOWED_CAPTIONS = [
    "Phong Châu — đời Hùng Vương thứ mười tám",
    "Nước dâng bao nhiêu,",
    "…núi cao bấy nhiêu.",
]

REQUIRED_TAKE_FIELDS = [
    "id", "exchange", "kind", "title", "start_frame", "prompt_file",
    "planned_usable_seconds", "usable_range_frames", "cuts",
    "screen_direction", "energy", "camera", "characters", "summary",
]
REQUIRED_CUT_FIELDS = [
    "id", "take", "exchange", "kind", "purpose", "framing", "punch_in",
    "crop_focus", "speed", "src_in_frame", "src_out_frame",
    "duration_frames", "duration_s", "screen_direction", "content",
]


def image_size(path: Path):
    """Return (w, h) for PNG/JPEG without requiring Pillow's full import cost, or None."""
    try:
        from PIL import Image
        with Image.open(path) as im:
            return im.size
    except Exception:
        pass
    try:
        with open(path, "rb") as fh:
            head = fh.read(26)
        if head[:8] == b"\x89PNG\r\n\x1a\n":
            return int.from_bytes(head[16:20], "big"), int.from_bytes(head[20:24], "big")
    except Exception:
        pass
    return None


def approx(a, b, tol=0.01):
    return abs(float(a) - float(b)) <= tol


def is_num(v):
    return isinstance(v, (int, float)) and not isinstance(v, bool)


def validate(takes_doc, edl_doc, film_dir=FILM, check_files=True, prompt_overrides=None):
    """Return a list of human-readable rule violations (empty means pass)."""
    errs = []

    def err(msg):
        errs.append(msg)

    # ------------------------------------------------------------------ takes.json
    meta = takes_doc.get("meta", {}) if isinstance(takes_doc, dict) else {}
    takes = takes_doc.get("takes", []) if isinstance(takes_doc, dict) else []

    if meta.get("fps") != FPS or meta.get("width") != W or meta.get("height") != H:
        err(f"takes.meta: expected {W}x{H} @ {FPS} fps, got {meta.get('width')}x{meta.get('height')} @ {meta.get('fps')}")
    if meta.get("total_takes") != 9 or meta.get("new_takes") != 8 or meta.get("fight_takes") != 7:
        err("takes.meta: expected total_takes=9, new_takes=8, fight_takes=7")
    if len(takes) != 9:
        err(f"takes: expected 9 takes (8 new + pilot), got {len(takes)}")

    ids = [t.get("id") for t in takes]
    if len(set(ids)) != len(ids):
        err("takes: duplicate take ids")
    orders = [t.get("order") for t in takes]
    if orders != sorted(orders):
        err("takes: takes are not in ascending 'order'")
    if sorted(orders) != list(range(1, len(takes) + 1)):
        err(f"takes: 'order' must be 1..{len(takes)}, got {orders}")

    new_takes = [t for t in takes if t.get("new_take") is True]
    pilots = [t for t in takes if t.get("pilot") is True]
    if len(new_takes) != 8:
        err(f"takes: expected exactly 8 new takes, got {len(new_takes)}")
    if len(pilots) != 1:
        err(f"takes: expected exactly 1 paid pilot take, got {len(pilots)}")
    for p in pilots:
        if p.get("new_take") is not False:
            err(f"take {p.get('id')}: pilot must have new_take=false")
        if p.get("credits_spent") != 10:
            err(f"take {p.get('id')}: pilot credits_spent must be 10, got {p.get('credits_spent')}")
        if not p.get("frame_origin"):
            err(f"take {p.get('id')}: pilot needs frame_origin describing the extracted start frame")
        if p.get("refs"):
            err(f"take {p.get('id')}: pilot has no generated frame, refs should be empty")
    if new_takes:
        planned_credits = sum(t.get("credits_planned", 0) for t in new_takes)
        if planned_credits > meta.get("new_take_allowance", 80):
            err(f"takes: new take credits planned {planned_credits} exceed allowance {meta.get('new_take_allowance')}")
        if planned_credits != 80:
            err(f"takes: expected 8 new takes x 10 credits = 80 planned, got {planned_credits}")
        if meta.get("new_take_allowance", 0) + meta.get("retake_allowance", 0) != meta.get("credits_allowance", 100):
            err("takes.meta: new_take_allowance + retake_allowance must equal credits_allowance (100)")

    kinds = [t.get("kind") for t in takes]
    if kinds.count("opening") != 1 or kinds.count("closing") != 1 or kinds.count("fight") != 7:
        err(f"takes: expected 1 opening, 7 fight, 1 closing; got {kinds.count('opening')} opening, "
            f"{kinds.count('fight')} fight, {kinds.count('closing')} closing")
    if takes:
        if takes[0].get("kind") != "opening":
            err("takes: the first take must be the opening take")
        if takes[-1].get("kind") != "closing":
            err("takes: the last take must be the closing take")
    opening_new = [t for t in takes if t.get("kind") == "opening" and t.get("new_take") is True]
    closing_new = [t for t in takes if t.get("kind") == "closing" and t.get("new_take") is True]
    fight_new = [t for t in takes if t.get("kind") == "fight" and t.get("new_take") is True]
    fight_pilot = [t for t in takes if t.get("kind") == "fight" and t.get("pilot") is True]
    if len(opening_new) != 1 or len(closing_new) != 1:
        err("takes: opening and closing must be new takes")
    if len(fight_new) != 6 or len(fight_pilot) != 1:
        err(f"takes: expected 6 new fight takes + 1 pilot fight take, got {len(fight_new)} + {len(fight_pilot)}")

    fight_energies = [t.get("energy") for t in takes if t.get("kind") == "fight"]
    for i, e in enumerate(fight_energies):
        if not isinstance(e, int) or isinstance(e, bool) or not (1 <= e <= 5):
            err(f"takes: fight energy must be an integer 1-5, got {e!r}")
    if len(fight_energies) >= 2 and all(isinstance(e, (int, float)) for e in fight_energies):
        if any(b < a for a, b in zip(fight_energies, fight_energies[1:])):
            err(f"takes: fight energy must escalate (non-decreasing), got {fight_energies}")
        if not any(b > a for a, b in zip(fight_energies, fight_energies[1:])):
            err(f"takes: fight energy never rises, got {fight_energies}")
        if max(fight_energies) != 5:
            err(f"takes: the fight must peak at energy 5, got {fight_energies}")
        if min(fight_energies) > 4:
            err(f"takes: the fight starts too high ({min(fight_energies)}), no room to escalate")

    axis = meta.get("screen_direction", "")
    if "DEPTH" not in axis.upper():
        err("takes.meta.screen_direction: must state the brief3-camera DEPTH staging (left/right axis is cancelled)")
    allowed_moves = meta.get("camera_moves_allowed", [])
    if set(allowed_moves) != set(ALLOWED_CAMERA_MOVES):
        err("takes.meta.camera_moves_allowed must list the nine brief3-camera moves")
    for t in takes:
        tid = t.get("id", "?")
        for field in REQUIRED_TAKE_FIELDS:
            if field not in t or t[field] in (None, "", []):
                err(f"take {tid}: missing required field '{field}'")
        if t.get("screen_direction") != axis:
            err(f"take {tid}: screen_direction {t.get('screen_direction')!r} breaks the axis {axis!r}")
        e = t.get("energy")
        if not isinstance(e, int) or isinstance(e, bool) or not (1 <= e <= 5):
            err(f"take {tid}: energy must be an integer 1-5, got {e!r}")
        elif t.get("kind") in ("opening", "closing") and e >= 5:
            err(f"take {tid}: non-fight take energy {e} should stay below the fight peak 5")

        ur = t.get("usable_range_frames")
        uw = t.get("usable_windows_frames")
        if not (isinstance(ur, list) and len(ur) == 2 and all(isinstance(x, int) for x in ur)):
            err(f"take {tid}: usable_range_frames must be [in, out] integers")
        else:
            a, b = ur
            if not (0 <= a < b <= TAKE_FRAMES):
                err(f"take {tid}: usable_range_frames {ur} outside a 0..{TAKE_FRAMES} frame take")
            if uw is None:
                if is_num(t.get("planned_usable_seconds")) and not approx(t.get("planned_usable_seconds"), (b - a) / FPS):
                    err(f"take {tid}: planned_usable_seconds {t.get('planned_usable_seconds')} != "
                        f"(usable out - in)/{FPS} = {(b - a) / FPS:.3f}")
        if uw is not None:
            ok_uw = (isinstance(uw, list) and len(uw) > 0 and all(
                isinstance(w, list) and len(w) == 2 and all(isinstance(v, int) and not isinstance(v, bool) for v in w)
                for w in uw))
            if not ok_uw:
                err(f"take {tid}: usable_windows_frames must be a non-empty list of [in, out] integer pairs")
            else:
                prev = -1
                for wa, wb in uw:
                    if not (0 <= wa < wb <= TAKE_FRAMES):
                        err(f"take {tid}: usable window [{wa},{wb}] outside a 0..{TAKE_FRAMES} frame take")
                    if wa < prev:
                        err(f"take {tid}: usable_windows_frames overlap or are unsorted: {uw}")
                    prev = wb
                if isinstance(ur, list) and len(ur) == 2 and isinstance(ur[0], int) and isinstance(ur[1], int):
                    if ur[0] != uw[0][0] or ur[1] != uw[-1][1]:
                        err(f"take {tid}: usable_range_frames {ur} must equal first window in / last window out "
                            f"[{uw[0][0]},{uw[-1][1]}]")
                if is_num(t.get("planned_usable_seconds")) and not approx(
                        t.get("planned_usable_seconds"), sum(wb - wa for wa, wb in uw) / FPS):
                    err(f"take {tid}: planned_usable_seconds {t.get('planned_usable_seconds')} != "
                        f"sum of usable windows/{FPS} = {sum(wb - wa for wa, wb in uw) / FPS:.3f}")

        tcuts = t.get("cuts")
        if not (isinstance(tcuts, list) and 2 <= len(tcuts) <= 3):
            err(f"take {tid}: must feed 2-3 cuts, got {tcuts!r}")

        if check_files:
            sf = film_dir / str(t.get("start_frame", ""))
            if not sf.is_file():
                err(f"take {tid}: start frame missing: {t.get('start_frame')}")
            else:
                size = image_size(sf)
                if size != (W, H):
                    err(f"take {tid}: start frame {t.get('start_frame')} is {size}, expected {W}x{H}")
            txt_raw = None
            if prompt_overrides and tid in prompt_overrides:
                txt_raw = prompt_overrides[tid]
            elif check_files:
                pf = film_dir / str(t.get("prompt_file", ""))
                if not pf.is_file():
                    err(f"take {tid}: video prompt file missing: {t.get('prompt_file')}")
                else:
                    txt_raw = pf.read_text(encoding="utf-8")
            if txt_raw is not None:
                txt = txt_raw.lower()
                for token in ("lock:", "motion:", "full-speed real-time", "never slow motion",
                              "no pause", "no freeze", "no warping", "heat-haze"):
                    if token not in txt:
                        err(f"take {tid}: video prompt lacks '{token}'")
                for banned in ("explosion", "ink spray"):
                    if banned in txt:
                        err(f"take {tid}: video prompt uses banned word '{banned}'")
                if len(txt.split()) < 120:
                    err(f"take {tid}: video prompt looks too thin ({len(txt.split())} words)")
                if not t.get("pilot"):
                    for ce in camera_prompt_errors(txt_raw):
                        err(f"take {tid}: {ce}")

            ef = t.get("end_frame")
            if ef:
                efp = film_dir / str(ef)
                if not efp.is_file():
                    err(f"take {tid}: end frame missing: {ef}")
                else:
                    esize = image_size(efp)
                    if esize != (W, H):
                        err(f"take {tid}: end frame {ef} is {esize}, expected {W}x{H}")
                if ef == t.get("start_frame"):
                    err(f"take {tid}: end frame must be a different image from the start frame")
                efpr = t.get("end_frame_prompt_file")
                if efpr and not (film_dir / str(efpr)).is_file():
                    err(f"take {tid}: end frame prompt file missing: {efpr}")

            if t.get("new_take") is True:
                fp = film_dir / str(t.get("frame_prompt_file", ""))
                refs = t.get("refs", [])
                if not fp.is_file():
                    err(f"take {tid}: frame prompt file missing: {t.get('frame_prompt_file')}")
                else:
                    ftxt = fp.read_text(encoding="utf-8")
                    low = ftxt.lower()
                    if "image 1 is the style only" not in low:
                        err(f"take {tid}: frame prompt must name 'Image 1 is the style only'")
                    if "no text" not in low:
                        err(f"take {tid}: frame prompt must end with the no-text instruction")
                    for i in range(2, len(refs) + 1):
                        if f"image {i} is the" not in low:
                            err(f"take {tid}: frame prompt does not name the role of Image {i}")
                    if refs and refs[0] != "../look/style.png":
                        err(f"take {tid}: refs[0] must be ../look/style.png (style only)")
                    if "../look/location.png" not in refs:
                        err(f"take {tid}: refs must include ../look/location.png")
                    chars = t.get("characters", [])
                    if "Sơn Tinh" in chars and "../look/son-tinh.png" not in refs:
                        err(f"take {tid}: Sơn Tinh is in the shot but his sheet is not in refs")
                    if "Thủy Tinh" in chars and "../look/thuy-tinh.png" not in refs:
                        err(f"take {tid}: Thủy Tinh is in the shot but his sheet is not in refs")
                    for r in refs:
                        if not (film_dir / r).is_file():
                            err(f"take {tid}: reference image missing: {r}")

    # ---------------------------------------------------- brief3-camera checks
    takes_by_id_local = {t.get("id"): t for t in takes}
    fight_move_owner = {}
    for t in takes:
        tid = t.get("id", "?")
        cm = t.get("camera_move")
        if not cm:
            err(f"take {tid}: missing camera_move")
            continue
        if t.get("kind") == "fight" and not t.get("pilot") and cm not in ALLOWED_CAMERA_MOVES:
            err(f"take {tid}: camera_move {cm!r} is not an allowed brief3-camera move")
        if t.get("kind") == "fight":
            if cm in fight_move_owner:
                err(f"takes {fight_move_owner[cm]} and {tid} share camera_move {cm!r}; two fight takes may not use the same move")
            else:
                fight_move_owner[cm] = tid
    ctid = meta.get("camera_test_take")
    if not ctid or ctid not in takes_by_id_local:
        err("takes.meta.camera_test_take must name the camera-test take")
    else:
        tc = takes_by_id_local[ctid]
        if not tc.get("camera_test"):
            err(f"take {ctid}: camera test take must have camera_test=true")
        if not tc.get("end_frame"):
            err(f"take {ctid}: camera test needs an end_frame")
        if not tc.get("end_frame_prompt_file"):
            err(f"take {ctid}: camera test needs an end_frame_prompt_file")
        if check_files:
            cj = film_dir / "camtest.jpg"
            if not cj.is_file():
                err("film/camtest.jpg (1600 px wide, frames at 0/2/4/6/7.5 s) is missing")
            else:
                cs = image_size(cj)
                if not cs or cs[0] != 1600:
                    err(f"film/camtest.jpg must be 1600 px wide, got {cs}")

    # ------------------------------------------------------------------ edl.json
    emeta = edl_doc.get("meta", {}) if isinstance(edl_doc, dict) else {}
    cuts = edl_doc.get("cuts", []) if isinstance(edl_doc, dict) else []
    rules = emeta.get("rules", {})

    if emeta.get("fps") != FPS or emeta.get("width") != W or emeta.get("height") != H:
        err(f"edl.meta: expected {W}x{H} @ {FPS} fps")
    if emeta.get("screen_direction") != axis:
        err("edl.meta.screen_direction must match takes.meta.screen_direction")

    expected_rules = {
        "fight_cut_min_s": 0.8, "fight_cut_max_s": 3.5, "take_cuts_min": 2, "take_cuts_max": 3,
        "punch_in_min": 1.0, "punch_in_max": 1.35, "min_speed": 0.85,
        "max_painted_stills": 2, "max_still_s": 2.5, "max_captions": 3,
    }
    for k, v in expected_rules.items():
        if not approx(rules.get(k, -1), v, 1e-9):
            err(f"edl.meta.rules.{k}: expected {v}, got {rules.get(k)}")
    if rules.get("max_freeze_frames", 99) > 4:
        err(f"edl.meta.rules.max_freeze_frames must be <= 4, got {rules.get('max_freeze_frames')}")

    if not cuts:
        err("edl: no cuts")
        return errs
    cut_ids = [c.get("id") for c in cuts]
    if len(set(cut_ids)) != len(cut_ids):
        err("edl: duplicate cut ids")
    for c in cuts:
        cid = c.get("id", "?")
        for field in REQUIRED_CUT_FIELDS:
            if field not in c:
                err(f"cut {cid}: missing field '{field}'")

    take_by_id = {t.get("id"): t for t in takes}
    take_order = {t.get("id"): i for i, t in enumerate(takes)}
    take_bounds = {}
    stills = []
    walk = 0
    for idx, c in enumerate(cuts):
        cid = c.get("id", f"#{idx}")
        kind = c.get("kind")
        df = c.get("duration_frames")
        if not isinstance(df, int) or df <= 0:
            err(f"cut {cid}: duration_frames must be a positive integer, got {df!r}")
            df = 0
        take_bounds[cid] = (walk, walk + df)
        walk += df
        if kind not in ("opening", "fight", "closing", "still", "card"):
            err(f"cut {cid}: unknown kind {kind!r}")
        if c.get("screen_direction") != axis:
            err(f"cut {cid}: screen_direction {c.get('screen_direction')!r} breaks the axis {axis!r}")
        if c.get("take") is None:
            if kind not in ("still", "card"):
                err(f"cut {cid}: non-take cut must be a painted still or card")
            else:
                stills.append((idx, c))
            continue
        if c.get("take") not in take_by_id:
            err(f"cut {cid}: references unknown take {c.get('take')!r}")

    total_frames = walk
    total_s = total_frames / FPS
    if not (60 <= total_s <= 70):
        err(f"edl: total duration {total_s:.3f} s ({total_frames} f) outside 60-70 s")
    if emeta.get("planned_duration_frames") != total_frames:
        err(f"edl.meta.planned_duration_frames {emeta.get('planned_duration_frames')} != sum of cuts {total_frames}")
    if isinstance(emeta.get("planned_duration_s"), (int, float)) and not approx(emeta.get("planned_duration_s"), total_s):
        err(f"edl.meta.planned_duration_s {emeta.get('planned_duration_s')} != {total_s:.3f}")

    # take-cut grouping, order, counts, source ranges
    take_cuts = {}
    seen_take_sequence = []
    for c in cuts:
        tid = c.get("take")
        if tid is not None:
            take_cuts.setdefault(tid, []).append(c)
            if not seen_take_sequence or seen_take_sequence[-1] != tid:
                seen_take_sequence.append(tid)
    for tid in take_by_id:
        if tid not in take_cuts:
            err(f"take {tid}: feeds no cuts in edl.json")
    if len(seen_take_sequence) != len(set(seen_take_sequence)):
        err(f"edl: take cuts are interleaved instead of grouped: {seen_take_sequence}")
    if seen_take_sequence != [t.get("id") for t in takes]:
        err(f"edl: take cut groups {seen_take_sequence} do not follow take order {[t.get('id') for t in takes]}")
    for tid, t in take_by_id.items():
        group = take_cuts.get(tid, [])
        if not (2 <= len(group) <= 3):
            err(f"take {tid}: feeds {len(group)} cuts, must feed 2-3")
        if [c.get("id") for c in group] != t.get("cuts"):
            err(f"take {tid}: takes.json cuts {t.get('cuts')} != edl.json cuts {[c.get('id') for c in group]}")
        ur = t.get("usable_range_frames", [0, 0])
        uw_raw = t.get("usable_windows_frames")
        if (isinstance(uw_raw, list) and len(uw_raw) > 0 and all(
                isinstance(w, list) and len(w) == 2 and all(isinstance(v, int) for v in w) for w in uw_raw)):
            windows = uw_raw
        elif isinstance(ur, list) and len(ur) == 2 and all(isinstance(v, int) for v in ur):
            windows = [ur]
        else:
            windows = [[0, TAKE_FRAMES]]
        if group:
            if group[0].get("src_in_frame") != windows[0][0]:
                err(f"take {tid}: first cut src_in_frame {group[0].get('src_in_frame')} != usable start {windows[0][0]}")
            if group[-1].get("src_out_frame") != windows[-1][1]:
                err(f"take {tid}: last cut src_out_frame {group[-1].get('src_out_frame')} != usable end {windows[-1][1]}")
            # cuts must partition the logged usable windows in order: contiguous inside a window,
            # a jump allowed only across a logged defect gap between windows
            win_i, cursor = 0, windows[0][0]
            for c in group:
                cid = c.get("id")
                si, so = c.get("src_in_frame"), c.get("src_out_frame")
                if not (isinstance(si, int) and isinstance(so, int)):
                    err(f"cut {cid}: src_in_frame/src_out_frame must be integers")
                    continue
                while win_i < len(windows) and cursor >= windows[win_i][1]:
                    win_i += 1
                    if win_i < len(windows):
                        cursor = windows[win_i][0]
                if win_i < len(windows):
                    if si != cursor:
                        err(f"cut {cid}: source cuts are not contiguous inside usable window ({si} != {cursor})")
                    if so > windows[win_i][1]:
                        err(f"cut {cid}: source range [{si},{so}) runs past usable window end {windows[win_i][1]}")
                else:
                    err(f"cut {cid}: source range [{si},{so}) runs past the last usable window")
                cursor = so
                if not (0 <= si < so <= TAKE_FRAMES):
                    err(f"cut {cid}: source range [{si},{so}) outside a 0..{TAKE_FRAMES} frame take")
                if isinstance(c.get("duration_frames"), int) and c["duration_frames"] != so - si:
                    err(f"cut {cid}: duration_frames {c['duration_frames']} != src_out - src_in ({so - si})")
                if is_num(c.get("duration_s")) and not approx(c["duration_s"], (so - si) / FPS):
                    err(f"cut {cid}: duration_s {c.get('duration_s')} != {(so - si) / FPS:.3f}")

                dur_s = (so - si) / FPS
                if c.get("kind") == "fight":
                    if not (0.8 - 1e-9 <= dur_s <= 3.5 + 1e-9):
                        err(f"cut {cid}: fight cut {dur_s:.3f} s outside 0.8-3.5 s")
                else:
                    if not (0.8 - 1e-9 <= dur_s <= 3.5 + 1e-9):
                        err(f"cut {cid}: take cut {dur_s:.3f} s outside 0.8-3.5 s")

                p = c.get("punch_in")
                if not is_num(p) or not (1.0 - 1e-9 <= p <= 1.35 + 1e-9):
                    err(f"cut {cid}: punch_in {p!r} outside 1.00-1.35")
                else:
                    focus = c.get("crop_focus")
                    if not (isinstance(focus, list) and len(focus) == 2 and all(is_num(v) and 0 <= v <= 1 for v in focus)):
                        err(f"cut {cid}: crop_focus must be two numbers in [0,1], got {focus!r}")
                    else:
                        half = 0.5 / p
                        if not (half - 1e-9 <= focus[0] <= 1 - half + 1e-9 and half - 1e-9 <= focus[1] <= 1 - half + 1e-9):
                            err(f"cut {cid}: crop_focus {focus} at punch_in {p} leaves the 1920x1080 frame bounds")
                sp = c.get("speed")
                if not is_num(sp) or sp < 0.85 - 1e-9 or sp > 1.0 + 1e-9:
                    err(f"cut {cid}: speed {sp!r} outside 0.85-1.00 (no slow motion below 0.85x)")

        # purpose chain and action -> reaction adjacency
        kind = t.get("kind")
        purposes = [c.get("purpose") for c in group]
        if kind == "fight":
            allowed = (["action", "reaction", "consequence"], ["action", "reaction"])
            if purposes not in allowed:
                err(f"take {tid}: fight purposes must be action -> reaction -> consequence "
                    f"(or action -> reaction), got {purposes}")
        elif kind == "opening":
            ok = (len(purposes) == 3 and purposes == ["setup", "turn", "arrival"]) or \
                 (len(purposes) == 2 and purposes == ["setup", "arrival"])
            if not ok:
                err(f"take {tid}: opening purposes must be setup -> turn -> arrival, got {purposes}")
        elif kind == "closing":
            ok = (len(purposes) == 3 and purposes == ["aftermath", "return", "coda"]) or \
                 (len(purposes) == 2 and purposes == ["aftermath", "coda"])
            if not ok:
                err(f"take {tid}: closing purposes must be aftermath -> return -> coda, got {purposes}")

    for idx, c in enumerate(cuts):
        if c.get("purpose") == "action":
            nxt = cuts[idx + 1] if idx + 1 < len(cuts) else None
            if nxt is None or nxt.get("take") != c.get("take") or nxt.get("purpose") != "reaction":
                err(f"cut {c.get('id')}: action is not immediately followed by its reaction cut")
        if c.get("purpose") == "reaction":
            prv = cuts[idx - 1] if idx > 0 else None
            if prv is None or prv.get("take") != c.get("take") or prv.get("purpose") != "action":
                err(f"cut {c.get('id')}: reaction does not immediately follow an action cut of the same take")
        if c.get("purpose") == "consequence":
            prv = cuts[idx - 1] if idx > 0 else None
            if prv is None or prv.get("take") != c.get("take") or prv.get("purpose") != "reaction":
                err(f"cut {c.get('id')}: consequence does not immediately follow a reaction cut of the same take")

    # punch-in variety
    fight_punch = [c.get("punch_in") for c in cuts if c.get("kind") == "fight" and is_num(c.get("punch_in"))]
    all_punch = [c.get("punch_in") for c in cuts if c.get("take") is not None and is_num(c.get("punch_in"))]
    if fight_punch:
        if max(fight_punch) < 1.25:
            err(f"edl: fight punch-ins never go past 1.25x (max {max(fight_punch)})")
        if max(fight_punch) > 1.35 + 1e-9:
            err(f"edl: punch-in max {max(fight_punch)} exceeds 1.35x")
    if all_punch:
        if len({round(p, 3) for p in all_punch}) < 4:
            err(f"edl: too few distinct punch-in sizes ({len(set(all_punch))}); vary size")
        if not any(abs(p - 1.0) < 1e-9 for p in all_punch):
            err("edl: no cut at neutral 1.00x framing; keep at least one wide")
    for tid, group in take_cuts.items():
        vals = {round(c["punch_in"], 3) for c in group if is_num(c.get("punch_in"))}
        if len(vals) < 2:
            err(f"take {tid}: punch-in size does not vary across its cuts ({sorted(vals)})")

    # painted stills / cards outside the fight
    fight_positions = [i for i, c in enumerate(cuts) if c.get("kind") == "fight"]
    first_fight, last_fight = (min(fight_positions), max(fight_positions)) if fight_positions else (-1, -1)
    painted_stills = [x for x in stills if x[1].get("kind") == "still"]
    if len(painted_stills) > 2:
        err(f"edl: {len(painted_stills)} painted stills, at most 2 allowed")
    captions = emeta.get("captions", [])
    for idx, c in stills:
        cid = c.get("id")
        dur_s = (c.get("duration_frames") or 0) / FPS
        if dur_s > 2.5 + 1e-9:
            err(f"cut {cid}: still/card {dur_s:.2f} s exceeds 2.5 s")
        if first_fight <= idx <= last_fight:
            err(f"cut {cid}: still/card sits inside the fight")
        lo, hi = take_bounds[cid]
        if not any(cap.get("start_frame", 10**9) <= lo and cap.get("end_frame", -1) >= hi for cap in captions):
            err(f"cut {cid}: painted still/card is not fully under a title or caption")
    if len(stills) > 2:
        err(f"edl: {len(stills)} non-take cuts, at most two (painted stills) allowed")

    # captions
    if len(captions) > 3:
        err(f"edl: {len(captions)} captions, at most 3 allowed")
    seen_text, spans = set(), []
    for cap in captions:
        cid = cap.get("id", "?")
        text = cap.get("text")
        if text not in ALLOWED_CAPTIONS:
            err(f"caption {cid}: text {text!r} is not one of the three approved Vietnamese captions (check diacritics)")
        if text in seen_text:
            err(f"caption {cid}: duplicate caption text {text!r}")
        seen_text.add(text)
        sf, ef = cap.get("start_frame"), cap.get("end_frame")
        if not (isinstance(sf, int) and isinstance(ef, int) and 0 <= sf < ef <= total_frames):
            err(f"caption {cid}: frames [{sf},{ef}) invalid for a {total_frames}-frame film")
            continue
        spans.append((sf, ef, cid))
        cids = cap.get("cuts", [])
        if not cids or any(x not in take_bounds for x in cids):
            err(f"caption {cid}: references unknown cuts {cids!r}")
        else:
            try:
                idxs = [next(i for i, c in enumerate(cuts) if c.get("id") == x) for x in cids]
            except StopIteration:
                err(f"caption {cid}: cut reference missing")
                continue
            if idxs != list(range(idxs[0], idxs[0] + len(idxs))):
                err(f"caption {cid}: cuts {cids} are not consecutive")
            blo, bhi = take_bounds[cids[0]][0], take_bounds[cids[-1]][1]
            if not (blo <= sf < ef <= bhi):
                err(f"caption {cid}: frames [{sf},{ef}) fall outside its cuts {cids} spanning [{blo},{bhi})")
    spans.sort()
    for (s1, e1, a), (s2, e2, b) in zip(spans, spans[1:]):
        if s2 < e1:
            err(f"captions {a} and {b} overlap")
    if len({cap.get("text") for cap in captions}) == 3 and set(cap.get("text") for cap in captions) != set(ALLOWED_CAPTIONS):
        err("edl: captions should use the three approved lines")

    return errs


def load(film_dir=FILM):
    takes = json.loads((film_dir / "takes.json").read_text(encoding="utf-8"))
    edl = json.loads((film_dir / "edl.json").read_text(encoding="utf-8"))
    return takes, edl


def summary(takes_doc, edl_doc):
    cuts = edl_doc["cuts"]
    total_f = sum(c["duration_frames"] for c in cuts)
    fdurs = [c["duration_frames"] / FPS for c in cuts if c["kind"] == "fight"]
    pins = [c["punch_in"] for c in cuts if "take" in c and c["take"]]
    fight_energy = [t["energy"] for t in takes_doc["takes"] if t["kind"] == "fight"]
    return (f"FILM LINT PASSED: {len(takes_doc['takes'])} takes (8 new + pilot), {len(cuts)} cuts, "
            f"{total_f / FPS:.3f} s ({total_f} f @ {FPS} fps), fight cuts {min(fdurs):.2f}-{max(fdurs):.2f} s, "
            f"punch-in {min(pins):.2f}-{max(pins):.2f}x ({len(set(pins))} sizes), "
            f"fight energy {fight_energy}, {len(edl_doc['meta'].get('captions', []))} captions")


def selftest():
    takes, edl = load()
    base = validate(takes, edl)
    if base:
        print("Cannot selftest: the real plan does not lint:")
        for e in base:
            print("  -", e)
        return 1

    def first_take(d, kind):
        return next(t for t in d["takes"] if t["kind"] == kind and t["new_take"])

    def cut_by_id(d, cid):
        return next(c for c in d["cuts"] if c["id"] == cid)

    tests = []

    # 1. film too short (drop the last cut)
    t, e = copy.deepcopy(takes), copy.deepcopy(edl)
    e["cuts"].pop()
    tests.append(("film shorter than 60 s", t, e, "outside 60-70 s"))

    # 2. fight cut too long
    t, e = copy.deepcopy(takes), copy.deepcopy(edl)
    c = cut_by_id(e, "c18")
    c["src_out_frame"] = c["src_in_frame"] + 85
    c["duration_frames"] = 85
    c["duration_s"] = round(85 / FPS, 3)
    tests.append(("fight cut over 3.5 s", t, e, "outside 0.8-3.5 s"))

    # 3. take feeds 4 cuts
    t, e = copy.deepcopy(takes), copy.deepcopy(edl)
    c = copy.deepcopy(cut_by_id(e, "c06"))
    c["id"] = "c06b"
    e["cuts"].insert([x["id"] for x in e["cuts"]].index("c06") + 1, c)
    tests.append(("take feeds 4 cuts", t, e, "must feed 2-3"))

    # 4. punch-in over 1.35x
    t, e = copy.deepcopy(takes), copy.deepcopy(edl)
    cut_by_id(e, "c05")["punch_in"] = 1.5
    tests.append(("punch-in over 1.35x", t, e, "outside 1.00-1.35"))

    # 5. action not followed by its reaction
    t, e = copy.deepcopy(takes), copy.deepcopy(edl)
    cut_by_id(e, "c05")["purpose"] = "consequence"
    tests.append(("action with no reaction next", t, e, "not immediately followed by its reaction"))

    # 6. staging axis flip inside a take
    t, e = copy.deepcopy(takes), copy.deepcopy(edl)
    cut_by_id(e, "c17")["screen_direction"] = "ST-L / TT-R side-on"
    tests.append(("staging axis flip", t, e, "breaks the axis"))

    # 7. fight energy stops escalating
    t, e = copy.deepcopy(takes), copy.deepcopy(edl)
    next(x for x in t["takes"] if x["id"] == "t07")["energy"] = 2
    tests.append(("fight energy drops", t, e, "must escalate"))

    # 8. caption loses its diacritics
    t, e = copy.deepcopy(takes), copy.deepcopy(edl)
    e["meta"]["captions"][1]["text"] = "Nuoc dang bao nhieu,"
    tests.append(("caption without diacritics", t, e, "approved Vietnamese captions"))

    # 9. painted still over 2.5 s
    t, e = copy.deepcopy(takes), copy.deepcopy(edl)
    e["cuts"].insert(0, {
        "id": "s01", "take": None, "exchange": "Opening", "kind": "still", "purpose": "title",
        "framing": "painted still", "punch_in": 1.0, "crop_focus": [0.5, 0.5], "speed": 1.0,
        "src_in_frame": 0, "src_out_frame": 61, "duration_frames": 61, "duration_s": 2.542,
        "screen_direction": e["meta"]["screen_direction"], "content": "title still",
    })
    tests.append(("painted still over 2.5 s", t, e, "exceeds 2.5 s"))

    # 10. slow motion below 0.85x
    t, e = copy.deepcopy(takes), copy.deepcopy(edl)
    cut_by_id(e, "c11")["speed"] = 0.8
    tests.append(("slow motion below 0.85x", t, e, "no slow motion below 0.85x"))

    # 11. only 7 new takes
    t, e = copy.deepcopy(takes), copy.deepcopy(edl)
    first_take(t, "fight")["new_take"] = False
    tests.append(("only 7 new takes", t, e, "exactly 8 new takes"))

    # 12. brief3-camera: LOCK mentions the camera
    t, e = copy.deepcopy(takes), copy.deepcopy(edl)
    pf5 = (FILM / "prompts" / "t05-video.txt").read_text(encoding="utf-8")
    bad = pf5.replace("MOTION: CAMERA:", "The camera holds fixed and stays steady. MOTION: CAMERA:", 1)
    tests.append(("camera lock in LOCK", t, e, "LOCK mentions camera", {"t05": bad}))

    # 13. brief3-camera: camera-lock wording in MOTION
    t, e = copy.deepcopy(takes), copy.deepcopy(edl)
    bad = pf5.replace("MOTION: CAMERA:", "MOTION: The camera holds still, stays fixed and side-on. CAMERA:", 1)
    tests.append(("banned camera-lock wording", t, e, "camera-lock wording banned", {"t05": bad}))

    # 14. brief3-camera: MOTION does not open with the camera move
    t, e = copy.deepcopy(takes), copy.deepcopy(edl)
    pf6 = (FILM / "prompts" / "t06-video.txt").read_text(encoding="utf-8")
    bad = pf6.replace("MOTION: CAMERA:", "MOTION: ", 1)
    tests.append(("MOTION opens without CAMERA:", t, e, "must open with CAMERA:", {"t06": bad}))

    # 15. brief3-camera: two fight takes share the same move
    t, e = copy.deepcopy(takes), copy.deepcopy(edl)
    by6 = next(x for x in t["takes"] if x["id"] == "t06")
    by6["camera_move"] = next(x for x in t["takes"] if x["id"] == "t05")["camera_move"]
    tests.append(("two fight takes share a move", t, e, "share camera_move"))

    # 16. brief3-camera: fight move outside the allowed nine
    t, e = copy.deepcopy(takes), copy.deepcopy(edl)
    next(x for x in t["takes"] if x["id"] == "t05")["camera_move"] = "slow push-in"
    tests.append(("fight move outside allowed nine", t, e, "not an allowed brief3-camera move"))

    # 17. brief3-camera: camera test without an end frame
    t, e = copy.deepcopy(takes), copy.deepcopy(edl)
    next(x for x in t["takes"] if x["id"] == "t03")["end_frame"] = None
    tests.append(("camera test without end frame", t, e, "camera test needs an end_frame"))

    failed = 0
    for item in tests:
        name, td, ed, needle = item[:4]
        ov = item[4] if len(item) > 4 else None
        errs = validate(td, ed, prompt_overrides=ov)
        joined = " | ".join(errs)
        if needle in joined:
            print(f"  ok  caught: {name}")
        else:
            failed += 1
            print(f"  FAIL missed: {name} (expected '{needle}', got: {joined[:300]})")
    if failed:
        print(f"SELFTEST FAILED: {failed} of {len(tests)} planted faults were not caught")
        return 1
    print(f"SELFTEST PASSED: {len(tests)} planted faults, all caught")
    return 0


def main():
    args = sys.argv[1:]
    if "--selftest" in args:
        takes, edl = load()
        errs = validate(takes, edl)
        if errs:
            print(f"FILM LINT FAILED: {len(errs)} errors")
            for e in errs:
                print("  -", e)
            return 1
        print(summary(takes, edl))
        return selftest()
    takes, edl = load()
    errs = validate(takes, edl)
    if errs:
        print(f"FILM LINT FAILED: {len(errs)} errors")
        for e in errs:
            print("  -", e)
        return 1
    print(summary(takes, edl))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
