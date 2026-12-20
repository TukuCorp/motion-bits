#!/usr/bin/env python3
"""Lint the c-manhua (lane stfc) film plan: film/takes.json + film/edl.json.

Rules enforced (stage 1 of brief2-common.md, lane stfc angle):
  takes  : 8 new takes + 1 paid pilot (<= 10 takes, <= 8 new, 80 of 100 credits);
           one opener (first), one closer (last), 6 new fight takes + pilot = 7;
           energy 1-5 escalating across the fight takes; screen direction alternates;
           each new take has a 1920x1080 start frame, a prompt file (LOCK/MOTION),
           named reference roles (style, sheets of those in shot, location);
           planned usable seconds <= 8 s and equal to the cuts drawn from it.
  edl    : 60-70 s at 1920x1080 / 24 fps; 27 cuts, each take feeds 2-3 cuts;
           every cut 0.8-3.5 s of real-time (speed 1.0) take footage;
           source ranges inside the take's usable windows, ordered, non-overlapping;
           size varies with punch-in crops in [1.0, 1.35], every take has >= 2 sizes,
           >= 2 crop scales and a punch-in >= 1.2, film max in [1.25, 1.35];
           beats: every action is immediately followed by its reaction, each fight
           take has action + reaction, opener starts with establish, closer ends resolve;
           <= 3 code-set Vietnamese captions with correct diacritics;
           <= 4 red-and-black impact frames of 2-3 frames each;
           code-built panel transitions only (no dissolves, ripples, warps, freezes).

Usage: python -X utf8 film/lint_film.py [--no-files] [--quiet]
Exit 0 = LINT PASS, 1 = LINT FAIL.
"""
from __future__ import annotations

import json
import re
import struct
import sys
import unicodedata
from pathlib import Path

FILM = Path(__file__).resolve().parent
LANE = FILM.parent
FPS = 24
WIDTH, HEIGHT = 1920, 1080
SIZES = {"wide", "medium", "close"}
DIRECTIONS = {"L→R", "R→L"}
BEATS = {"establish", "action", "reaction", "resolve"}
FX_ALLOWED = {"panel_slam", "panel_shatter", "impact_frame", "speedlines", "ink_splash"}
FORBIDDEN_FX = ("dissolve", "crossfade", "cross-fade", "ripple", "heat-haze", "heat haze",
                "warp", "displacement", "freeze", "slow", "still")
WRAP_WORDS = ("explosion", "explode", "exploding", "ink spray")
# brief3-camera.md: no camera locks in video prompts (the "LOCK:" section label itself is stripped before scanning)
CAMERA_BANNED = ("keep", "keeps", "keeping", "hold", "holds", "holding", "held", "same", "fixed", "still",
                 "steady", "static", "side-on", "locked", "lock", "stays", "stay")
CAMERA_BANNED_RE = re.compile(r"\b(" + "|".join(re.escape(w) for w in CAMERA_BANNED) + r")\b", re.IGNORECASE)
ALLOWED_MOVES = {"crane-dive-orbit", "ride-flying-rock", "ride-the-wave", "fast-pullback-scale",
                 "half-orbit-clash", "whip-attacker-to-defender", "crane-dive-sky-to-ground", "glide-crane"}
LENS_WORDS = ("parallax", "past the lens", "across the lens", "past the camera", "close to the lens", "through the lens")
CAPTIONS = [
    "Đất Văn Lang, dưới triều Hùng Vương.",
    "Nước dâng bao nhiêu, núi lên bấy nhiêu.",
    "Hằng năm, nước lại dâng, núi Tản Viên lại cao hơn.",
]
ASCII_NAMES = re.compile(r"\b(Son[ _-]?Tinh|Thuy[ _-]?Tinh|My[ _-]?Nuong|SonTinh|ThuyTinh|MyNuong)\b", re.IGNORECASE)
EXCHANGES = ["setup", "x1", "x2", "x3", "x4", "x5", "x6", "close"]
FIGHT_EXCHANGES = ["x1", "x2", "x3", "x4", "x5", "x6"]


def _num(x):
    return isinstance(x, (int, float)) and not isinstance(x, bool)


def _int(x):
    return isinstance(x, int) and not isinstance(x, bool)


def _png_size(path: Path):
    """Return (w, h) of a PNG without Pillow, or None."""
    try:
        with open(path, "rb") as fh:
            head = fh.read(24)
        if head[:8] != b"\x89PNG\r\n\x1a\n":
            return None
        w, h = struct.unpack(">II", head[16:24])
        return w, h
    except OSError:
        return None


def _walk_strings(obj, out):
    if isinstance(obj, str):
        out.append(obj)
    elif isinstance(obj, dict):
        for v in obj.values():
            _walk_strings(v, out)
    elif isinstance(obj, list):
        for v in obj:
            _walk_strings(v, out)


def lint(takes_doc, edl_doc, lane=LANE, check_files=True):
    """Return (errors, info). errors = list of (code, message)."""
    errs = []
    info = {}

    def E(code, msg):
        errs.append((code, msg))

    # ------------------------------------------------------------------ takes
    takes = takes_doc.get("takes")
    if not isinstance(takes, list) or not takes:
        return [("T00", "takes.json has no takes list")], info
    budget = takes_doc.get("budget", {})
    ids = [t.get("id") for t in takes]
    if len(set(ids)) != len(ids):
        E("T01", f"duplicate take ids: {ids}")
    new_takes = [t for t in takes if not t.get("pilot")]
    pilots = [t for t in takes if t.get("pilot")]

    retired = takes_doc.get("retired_takes", []) or []
    if budget.get("new_takes_max") != 10:
        E("T01", "budget must state the brief3 cap: new_takes_max 10")
    if len(new_takes) != 8:
        E("T01", f"new takes = {len(new_takes)}, must be 8")
    if len(pilots) != 1:
        E("T01", f"pilot takes = {len(pilots)}, must be 1")
    retired_credits = sum(int(r.get("credits", 0) or 0) for r in retired)
    used_or_planned = len(new_takes) + len(retired)
    if used_or_planned > 10:
        E("T01", f"new takes used + planned = {used_or_planned} > 10 cap")
    if any(t.get("credits") != 10 for t in new_takes):
        E("T01", "every planned new take must cost 10 credits")
    if any(t.get("credits") != 0 for t in pilots):
        E("T01", "pilot take is already paid (credits 0)")
    credits = sum(t.get("credits", 0) or 0 for t in takes) + retired_credits
    if credits > budget.get("credits_budget", 100):
        E("T01", f"planned + retired credits {credits} > budget 100")
    if credits != budget.get("credits_planned", 0) + budget.get("credits_retired", 0):
        E("T01", f"credits {credits} != credits_planned + credits_retired")

    # brief3-camera: one distinct camera move per new take, exactly one camtest take
    moves = []
    for t in new_takes:
        mv = t.get("move")
        if mv not in ALLOWED_MOVES:
            E("T10", f"{t.get('id')}: camera move {mv!r} not in allowed moves {sorted(ALLOWED_MOVES)}")
        moves.append(mv)
    if len(set(moves)) != len(moves):
        E("T10", f"two new takes share a camera move: {moves}")
    info["moves"] = moves
    cams = [t for t in new_takes if t.get("camtest")]
    if len(cams) != 1:
        E("T10", f"need exactly one camtest take, got {len(cams)}")
    for r in retired:
        if not str(r.get("reason", "")).strip():
            E("T01", f"retired take {r.get('id')}: reason missing")

    for i, t in enumerate(takes):
        tid = t.get("id", f"#{i}")
        for key in ("id", "role", "exchange", "title", "move", "move_text", "camera_axis", "usable_ranges",
                    "planned_usable_seconds", "cuts", "screen_direction", "energy", "refs"):
            if key not in t:
                E("T03", f"{tid}: missing field '{key}'")
        if t.get("order") != i + 1:
            E("T03", f"{tid}: order {t.get('order')} != film position {i + 1}")
        if t.get("screen_direction") not in DIRECTIONS:
            E("T04", f"{tid}: screen_direction {t.get('screen_direction')!r} not in {sorted(DIRECTIONS)}")
        if not _int(t.get("energy")) or not 1 <= t["energy"] <= 5:
            E("T04", f"{tid}: energy {t.get('energy')!r} must be an integer 1-5")
        if t.get("exchange") not in EXCHANGES:
            E("T04", f"{tid}: unknown exchange {t.get('exchange')!r}")

    roles = [t.get("role") for t in takes]
    if roles[0] != "opener":
        E("T02", "the first take must be the opener")
    if roles[-1] != "closer":
        E("T02", "the last take must be the closer")
    if roles.count("opener") != 1 or roles.count("closer") != 1:
        E("T02", "need exactly one opener and one closer")
    fighters = [t for t in takes if t.get("role") == "fight"]
    if len(fighters) != 7:
        E("T02", f"fight takes = {len(fighters)}, must be 6 new + pilot = 7")
    if sum(1 for t in fighters if t.get("pilot")) != 1 or sum(1 for t in fighters if not t.get("pilot")) != 6:
        E("T02", "fight takes must be 6 new takes plus the pilot")
    for t in takes:
        r, ex = t.get("role"), t.get("exchange")
        if r == "opener" and ex != "setup":
            E("T02", f"{t.get('id')}: opener must be exchange 'setup'")
        if r == "closer" and ex != "close":
            E("T02", f"{t.get('id')}: closer must be exchange 'close'")
        if r == "fight" and ex not in FIGHT_EXCHANGES:
            E("T02", f"{t.get('id')}: fight take exchange {ex!r} not in x1..x6")
    ex_dirs = {e["id"]: e.get("direction") for e in takes_doc.get("exchanges", []) if isinstance(e, dict) and "id" in e}
    if list(ex_dirs) != EXCHANGES:
        E("T04", f"exchanges must be {EXCHANGES}")
    for t in takes:
        if ex_dirs.get(t.get("exchange")) != t.get("screen_direction"):
            E("T04", f"{t.get('id')}: direction {t.get('screen_direction')} != exchange direction {ex_dirs.get(t.get('exchange'))}")
    for a, b in zip(takes, takes[1:]):
        if a.get("exchange") == b.get("exchange"):
            if a.get("screen_direction") != b.get("screen_direction"):
                E("T04", f"{a.get('id')}→{b.get('id')}: one exchange must keep one screen direction")
        elif a.get("screen_direction") == b.get("screen_direction"):
            E("T04", f"{a.get('id')}→{b.get('id')}: adjacent exchanges share screen direction {a.get('screen_direction')}")
    seq = []
    for t in takes:
        if not seq or seq[-1] != t.get("exchange"):
            seq.append(t.get("exchange"))
    if seq != EXCHANGES:
        E("T04", f"exchanges must appear in film order {EXCHANGES}; got {seq}")

    # energy escalation across the fight takes (film order)
    f_en = [t.get("energy") for t in fighters]
    if all(_int(x) for x in f_en):
        if any(b < a for a, b in zip(f_en, f_en[1:])):
            E("T05", f"fight energy must escalate (non-decreasing): {f_en}")
        if f_en[0] > 2:
            E("T05", f"first fight take energy {f_en[0]} should open light (<= 2)")
        if f_en[-1] != 5:
            E("T05", f"last fight take energy {f_en[-1]} must peak at 5")
        if len(set(f_en)) < 3:
            E("T05", f"fight energy needs at least 3 distinct levels: {f_en}")
    info["fight_energy"] = f_en

    # usable windows
    for t in takes:
        tid = t.get("id")
        rng = t.get("usable_ranges")
        if not isinstance(rng, list) or not rng:
            E("T03", f"{tid}: usable_ranges must be a non-empty list of [in, out]")
            continue
        for r in rng:
            if (not isinstance(r, list) or len(r) != 2 or not all(_num(x) for x in r)
                    or not (0.0 <= r[0] < r[1] <= 8.0 + 1e-9)):
                E("T03", f"{tid}: bad usable range {r!r}")
        ordered = sorted(rng, key=lambda r: r[0])
        for a, b in zip(ordered, ordered[1:]):
            if a[1] > b[0] + 1e-9:
                E("T03", f"{tid}: usable ranges overlap {a} {b}")

    # ------------------------------------------------------------------ edl
    cuts = edl_doc.get("cuts")
    if not isinstance(cuts, list) or not cuts:
        return errs + [("E00", "edl.json has no cuts list")], info
    if edl_doc.get("fps") != FPS:
        E("E02", f"fps {edl_doc.get('fps')} != 24")
    if edl_doc.get("resolution") != [WIDTH, HEIGHT]:
        E("E02", f"resolution {edl_doc.get('resolution')} != [1920, 1080]")
    take_by_id = {t.get("id"): t for t in takes}
    cut_ids = [c.get("id") for c in cuts]
    if len(set(cut_ids)) != len(cut_ids):
        E("E01", f"duplicate cut ids: {cut_ids}")
    idx = {c.get("id"): i for i, c in enumerate(cuts)}

    for i, c in enumerate(cuts):
        cid = c.get("id", f"#{i}")
        for key in ("id", "take", "exchange", "beat", "size", "scale", "anchor", "src_in", "src_out",
                    "frames", "sec", "direction", "speed", "what"):
            if key not in c:
                E("E03", f"{cid}: missing field '{key}'")
        t = take_by_id.get(c.get("take"))
        if t is None:
            E("E03", f"{cid}: unknown take {c.get('take')!r}")
            continue
        if c.get("exchange") != t.get("exchange"):
            E("E03", f"{cid}: exchange {c.get('exchange')!r} != take exchange {t.get('exchange')!r}")
        if c.get("direction") != t.get("screen_direction"):
            E("E08", f"{cid}: direction {c.get('direction')!r} != take direction {t.get('screen_direction')!r}")
        if c.get("speed") != 1.0:
            E("E07", f"{cid}: speed {c.get('speed')!r} must be 1.0 (real time, no slow motion)")
        if not _num(c.get("scale")) or not (1.0 - 1e-9 <= c["scale"] <= 1.35 + 1e-9):
            E("E05", f"{cid}: scale {c.get('scale')!r} outside [1.0, 1.35]")
        if c.get("size") not in SIZES:
            E("E05", f"{cid}: size {c.get('size')!r} not in {sorted(SIZES)}")
        anc = c.get("anchor")
        if not (isinstance(anc, list) and len(anc) == 2 and all(_num(x) and 0.0 <= x <= 1.0 for x in anc)):
            E("E05", f"{cid}: anchor {anc!r} must be [x, y] in [0, 1]")
        if not isinstance(c.get("what"), str) or len(c.get("what", "").strip()) < 20:
            E("E03", f"{cid}: 'what' description missing or too short")
        # timing
        fr = c.get("frames")
        if not _int(fr) or fr <= 0:
            E("E06", f"{cid}: frames {fr!r} must be a positive integer")
            continue
        sec = fr / FPS
        if not _num(c.get("sec")) or abs(c["sec"] - sec) > 0.0002:
            E("E06", f"{cid}: sec {c.get('sec')!r} != frames/24 = {sec:.4f}")
        if not (_num(c.get("src_in")) and _num(c.get("src_out"))):
            E("E06", f"{cid}: src_in/src_out must be numbers")
            continue
        if not (0.0 <= c["src_in"] < c["src_out"] <= 8.0 + 1e-9):
            E("E06", f"{cid}: source range {c['src_in']}-{c['src_out']} outside 0-8 s")
        if abs((c["src_out"] - c["src_in"]) - sec) > 0.0021:
            E("E06", f"{cid}: src_out-src_in = {c['src_out'] - c['src_in']:.4f} != frames/24 = {sec:.4f}")
        in_win = any(c["src_in"] >= r[0] - 0.002 and c["src_out"] <= r[1] + 0.002 for r in t.get("usable_ranges", []))
        if not in_win:
            E("E06", f"{cid}: source {c['src_in']}-{c['src_out']} outside {c['take']} usable windows {t.get('usable_ranges')}")
        # duration bounds
        if not (0.8 - 1e-9 <= sec <= 3.5 + 1e-9):
            E("E03", f"{cid}: cut {sec:.3f} s outside 0.8-3.5 s")
        if t.get("role") == "fight" and not (0.8 - 1e-9 <= sec <= 3.5 + 1e-9):
            E("E03", f"{cid}: fight cut {sec:.3f} s outside 0.8-3.5 s")
        # beats
        beat = c.get("beat")
        if beat not in BEATS:
            E("E09", f"{cid}: beat {beat!r} not in {sorted(BEATS)}")
        if t.get("role") == "fight" and beat not in {"action", "reaction"}:
            E("E09", f"{cid}: fight cuts must be action or reaction, got {beat!r}")
        # fx
        fx = c.get("fx", [])
        if not isinstance(fx, list):
            E("E13", f"{cid}: fx must be a list")
            fx = []
        for f in fx:
            if f not in FX_ALLOWED:
                E("E13", f"{cid}: fx {f!r} not allowed (only code-built {sorted(FX_ALLOWED)})")
            if any(bad in str(f).lower() for bad in FORBIDDEN_FX):
                E("E13", f"{cid}: forbidden effect {f!r}")

    # global beat rules
    for i, c in enumerate(cuts):
        if c.get("beat") == "action":
            nxt = cuts[i + 1] if i + 1 < len(cuts) else None
            if nxt is None or nxt.get("beat") != "reaction":
                E("E09", f"{c.get('id')}: action is not immediately followed by a reaction cut")
        if c.get("beat") == "establish" and take_by_id.get(c.get("take"), {}).get("role") != "opener":
            E("E09", f"{c.get('id')}: 'establish' may only appear in the opener")
        if c.get("beat") == "resolve" and take_by_id.get(c.get("take"), {}).get("role") != "closer":
            E("E09", f"{c.get('id')}: 'resolve' may only appear in the closer")
    if cuts and cuts[0].get("beat") != "establish":
        E("E09", "opener must start with an establish cut")
    if cuts and cuts[-1].get("beat") != "resolve":
        E("E09", "closer must end with a resolve cut")

    # per-take cut blocks
    order_seen = []
    for c in cuts:
        tk = c.get("take")
        if not order_seen or order_seen[-1] != tk:
            order_seen.append(tk)
    take_order = [t.get("id") for t in takes]
    if order_seen != take_order:
        E("T06", f"cuts must run through the takes in takes.json order; got {order_seen}")
    if cuts and cuts[0].get("take") != (take_order[0] if take_order else None):
        E("E14", "first cut must come from the opener take")
    if cuts and cuts[-1].get("take") != (take_order[-1] if take_order else None):
        E("E14", "last cut must come from the closer take")

    by_take = {tid: [] for tid in take_by_id}
    for c in cuts:
        if c.get("take") in by_take:
            by_take[c["take"]].append(c)

    for t in takes:
        tid = t.get("id")
        tc = by_take.get(tid, [])
        n = len(tc)
        if not 2 <= n <= 3:
            E("E04", f"{tid}: feeds {n} cuts, must be 2-3")
        if [c.get("id") for c in tc] != t.get("cuts"):
            E("T06", f"{tid}: take.cuts {t.get('cuts')} != edl order {[c.get('id') for c in tc]}")
        frames = sum(c.get("frames", 0) for c in tc if _int(c.get("frames")))
        want = frames / FPS
        if not _num(t.get("planned_usable_seconds")) or abs(t["planned_usable_seconds"] - want) > 0.01:
            E("T07", f"{tid}: planned_usable_seconds {t.get('planned_usable_seconds')} != cuts total {want:.3f}")
        if want > 8.0 + 1e-9:
            E("T07", f"{tid}: planned usable {want:.3f} s > 8.0 s take")
        if t.get("pilot") and not (1.0 - 1e-9 <= want <= 2.0 + 1e-9):
            E("T11", f"{tid}: existing pilot take may be used only for its best 1-2 seconds (got {want:.3f} s)")
        # source order / overlap
        prev_out = -1.0
        for c in tc:
            if not (_num(c.get("src_in")) and _num(c.get("src_out"))):
                continue
            if c["src_in"] < prev_out - 1e-9:
                E("E06", f"{c.get('id')}: source in {c['src_in']} precedes previous out {prev_out} in {tid}")
            prev_out = c["src_out"]
        # sizes & punch-ins
        sizes = {c.get("size") for c in tc}
        scales = [c.get("scale") for c in tc if _num(c.get("scale"))]
        if len(sizes) < 2:
            E("E05", f"{tid}: sizes {sorted(sizes)} need at least 2 distinct")
        if len(set(scales)) < 2:
            E("E05", f"{tid}: scales {scales} need at least 2 distinct")
        if scales and max(scales) < 1.2 - 1e-9:
            E("E05", f"{tid}: needs a punch-in crop >= 1.2 (max scale {max(scales)})")
        # beats per role
        beats = [c.get("beat") for c in tc]
        if t.get("role") == "fight":
            if "action" not in beats or "reaction" not in beats:
                E("E09", f"{tid}: fight take needs at least one action and one reaction cut")
        elif t.get("role") == "opener":
            if beats[0] != "establish" or "action" not in beats:
                E("E09", f"{tid}: opener needs establish then at least one action cut")
        elif t.get("role") == "closer":
            if beats[-1] != "resolve" or "reaction" not in beats:
                E("E09", f"{tid}: closer needs a reaction then resolve")

    all_scales = [c.get("scale") for c in cuts if _num(c.get("scale"))]
    if all_scales:
        if max(all_scales) > 1.35 + 1e-9:
            E("E05", "scale above 1.35")
        if max(all_scales) < 1.25 - 1e-9:
            E("E05", f"film max punch-in {max(all_scales)} should reach >= 1.25")
        if len(set(all_scales)) < 4:
            E("E05", f"film needs at least 4 distinct crop scales, got {sorted(set(all_scales))}")

    # total duration
    total_frames = sum(c.get("frames", 0) for c in cuts if _int(c.get("frames")))
    total_sec = total_frames / FPS
    info["total_frames"] = total_frames
    info["total_sec"] = total_sec
    info["cuts"] = len(cuts)
    lo, hi = (edl_doc.get("target_seconds") or [60, 70])[:2]
    if not (lo - 1e-9 <= total_sec <= hi + 1e-9):
        E("E01", f"total {total_sec:.3f} s outside {lo}-{hi} s")

    # captions
    caps = edl_doc.get("captions", [])
    if not isinstance(caps, list):
        E("E11", "captions must be a list")
        caps = []
    if len(caps) > 3:
        E("E11", f"{len(caps)} captions > 3")
    if [c.get("vi") for c in caps] != CAPTIONS:
        E("E11", f"captions must be exactly the three approved code-set texts, got {[c.get('vi') for c in caps]}")
    cap_ids = set()
    for cap in caps:
        cid = cap.get("id")
        if cid in cap_ids:
            E("E11", f"duplicate caption id {cid}")
        cap_ids.add(cid)
        vi = cap.get("vi", "")
        if unicodedata.normalize("NFC", vi) != vi:
            E("E11", f"{cid}: caption not NFC-normalised")
        # a caption may be held across consecutive cuts of the same take ("cuts" span); default is its single cut
        span_ids = cap.get("cuts") or [cap.get("cut")]
        if not isinstance(span_ids, list) or not span_ids or span_ids[0] != cap.get("cut"):
            E("E11", f"{cid}: caption span {span_ids!r} must start with 'cut'")
            span_ids = [cap.get("cut")] if cap.get("cut") else []
        span_idx = [idx[x] for x in span_ids if x in idx]
        if len(span_idx) != len(span_ids):
            E("E11", f"{cid}: caption cuts {span_ids} contain an unknown cut")
        elif span_idx and span_idx != list(range(span_idx[0], span_idx[0] + len(span_idx))):
            E("E11", f"{cid}: caption cuts {span_ids} must be consecutive in the edl")
        span_frames = 0
        for x in span_ids:
            cut = cuts[idx[x]] if x in idx else None
            if cut is None:
                continue
            span_frames += cut.get("frames", 0) if _int(cut.get("frames")) else 0
            if cut.get("caption") != cid:
                E("E11", f"{cid}: cut {x} does not carry caption {cid}")
        if span_ids and span_frames / FPS < 2.0 - 1e-9:
            E("E11", f"{cid}: caption span {span_ids} is {span_frames / FPS:.2f} s, shorter than 2.0 s")
    for c in cuts:
        if c.get("caption") is not None and c["caption"] not in cap_ids:
            E("E11", f"{c.get('id')}: caption {c['caption']!r} not declared")

    # ASCII name guard on prose fields (filenames/slugs like look/son-tinh.png are exempt)
    prose = [t.get("title", "") for t in takes]
    prose += [e.get("title", "") for e in takes_doc.get("exchanges", []) if isinstance(e, dict)]
    prose += [c.get("what", "") for c in cuts]
    prose += [cap.get("vi", "") + " " + cap.get("place", "") for cap in caps if isinstance(cap, dict)]
    prose += [f.get("look", "") for f in edl_doc.get("impact_frames", []) if isinstance(f, dict)]
    for s in prose:
        if not isinstance(s, str):
            continue
        m = ASCII_NAMES.search(s)
        if m:
            E("E11", f"ASCII name {m.group(0)!r} in text: {s[:70]!r}")
            break
        if unicodedata.normalize("NFC", s) != s:
            E("E11", f"text not NFC-normalised: {s[:70]!r}")
            break

    # impact frames
    ifs = edl_doc.get("impact_frames", [])
    if not isinstance(ifs, list):
        E("E12", "impact_frames must be a list")
        ifs = []
    if len(ifs) > 4:
        E("E12", f"{len(ifs)} impact frames > 4")
    if_count = {c.get("id"): sum(1 for f in c.get("fx", []) if f == "impact_frame") for c in cuts}
    used_if_cuts = set()
    for f in ifs:
        fid = f.get("id", "?")
        cut = cuts[idx[f.get("cut")]] if f.get("cut") in idx else None
        if cut is None:
            E("E12", f"{fid}: cut {f.get('cut')!r} not in edl")
            continue
        used_if_cuts.add(cut.get("id"))
        fr = f.get("frames")
        if not _int(fr) or fr not in (2, 3):
            E("E12", f"{fid}: {fr!r} frames, red/black impact frames must be 2-3 frames")
        af = f.get("at_frame")
        if not _int(af) or af < 0 or _int(fr) and af + fr > cut.get("frames", 0):
            E("E12", f"{fid}: at_frame {af!r} + frames {fr!r} outside cut {cut.get('id')} ({cut.get('frames')} f)")
        look = str(f.get("look", "")).lower()
        if "red" not in look or "black" not in look:
            E("E12", f"{fid}: look must describe a red-and-black impact frame")
        if if_count.get(cut.get("id"), 0) != 1:
            E("E12", f"{fid}: cut {cut.get('id')} must carry exactly one 'impact_frame' fx tag")
        if take_by_id.get(cut.get("take"), {}).get("role") != "fight":
            E("E12", f"{fid}: impact frame must sit on a fight cut")
        if cut.get("beat") != "reaction":
            E("E12", f"{fid}: impact frame should sit on a reaction (contact) cut")
    for c in cuts:
        if if_count.get(c.get("id"), 0) and c.get("id") not in used_if_cuts:
            E("E12", f"{c.get('id')}: fx has 'impact_frame' but no entry in impact_frames")

    # ------------------------------------------------------------------ files
    info["takes"] = len(takes)
    info["new_takes"] = len(new_takes)
    if check_files:
        for t in takes:
            tid = t.get("id")
            if t.get("pilot"):
                if t.get("start_frame") is not None or t.get("end_frame") is not None:
                    E("T08", f"{tid}: pilot take has no new start/end frame (already rendered)")
                for key in ("prompt_file", "source_video", "strip"):
                    p = lane / str(t.get(key, ""))
                    if not p.is_file():
                        E("T08", f"{tid}: {key} missing: {t.get(key)!r}")
                continue
            for fkey in ("start_frame", "end_frame"):
                sf = lane / str(t.get(fkey, ""))
                if not sf.is_file():
                    E("T08", f"{tid}: {fkey} missing: {t.get(fkey)!r}")
                else:
                    sz = _png_size(sf)
                    if sz != (WIDTH, HEIGHT):
                        E("T08", f"{tid}: {fkey} {t.get(fkey)} is {sz}, must be 1920x1080")
            for key in ("prompt_file", "frame_prompt_file", "frame_end_prompt_file"):
                pp = lane / str(t.get(key, ""))
                if not pp.is_file():
                    E("T08", f"{tid}: {key} missing: {t.get(key)!r}")
                    continue
                txt = pp.read_text(encoding="utf-8")
                if key == "prompt_file":
                    if "LOCK:" not in txt or "MOTION:" not in txt:
                        E("T08", f"{tid}: video prompt needs LOCK: and MOTION: sections")
                    if "never slow motion" not in txt or "no pause, no freeze" not in txt or "no warping" not in txt:
                        E("T08", f"{tid}: video prompt missing real-time/no-freeze/no-warp lock wording")
                    low = txt.lower()
                    for w in WRAP_WORDS:
                        if w in low:
                            E("T08", f"{tid}: video prompt uses {w!r}; describe hits by bodies and matter instead")
                    # brief3-camera rules
                    scan = txt.replace("LOCK:", " ").replace("MOTION:", " ")
                    m = CAMERA_BANNED_RE.search(scan)
                    if m:
                        E("T12", f"{tid}: banned camera word {m.group(0)!r} in video prompt")
                    mot = txt.split("MOTION:", 1)[1].strip() if "MOTION:" in txt else ""
                    if not re.match(r"(?i)^(the\s+)?camera\b", mot[:40]):
                        E("T12", f"{tid}: MOTION must open with the camera move")
                    if not any(w in low for w in LENS_WORDS):
                        E("T12", f"{tid}: camera move must mention foreground/parallax passing the lens")
                    if not re.search(r"(?i)(to end|ends\b|comes to rest|settles|finishes)", mot):
                        E("T12", f"{tid}: camera move must state where it ends")
                elif key == "frame_prompt_file":
                    if "STYLE ONLY" not in txt or "No text" not in txt:
                        E("T08", f"{tid}: start-frame prompt must name the style ref role and forbid text")
                else:
                    if "camera" not in txt.lower() or "No text" not in txt:
                        E("T08", f"{tid}: end-frame prompt must describe the changed camera position and forbid text")
            # reference roles
            refs = t.get("refs") or []
            files = [r.get("file") for r in refs if isinstance(r, dict)]
            want = {"look/style.png", "look/location.png"} | {f"look/{c}.png" for c in t.get("characters", [])}
            if set(files) != want or len(files) != len(want):
                E("T09", f"{tid}: refs {sorted(files)} != expected {sorted(want)} (style + sheets of those in shot + location)")
            for r in refs:
                if not isinstance(r, dict) or not str(r.get("role", "")).strip():
                    E("T09", f"{tid}: every ref needs a named role")
                elif not (lane / r.get("file", "")).is_file():
                    E("T09", f"{tid}: ref file missing: {r.get('file')!r}")
            # frame prompt's Image N role ordering must match refs order
            fp = lane / str(t.get("frame_prompt_file", ""))
            if fp.is_file():
                ftxt = fp.read_text(encoding="utf-8")
                for n in range(1, len(refs) + 1):
                    if f"Image {n} is" not in ftxt:
                        E("T09", f"{tid}: frame prompt does not name 'Image {n} is ...' for {refs[n - 1].get('file')}")
        if [e for e in errs if e[0] in ("T08", "T09")]:
            pass

    return errs, info


def render_report(takes_doc, edl_doc, errs, info, quiet=False):
    lines = []
    cuts = edl_doc.get("cuts", [])
    takes = takes_doc.get("takes", [])
    tmap = {t["id"]: t for t in takes}
    if not quiet:
        lines.append(f"{'#':>3} {'cut':<4} {'take':<4} {'exch':<5} {'beat':<9} {'size':<6} {'scale':>5}  {'frames':>6} {'sec':>6} {'film@s':>7}  {'src':<13} {'fx'}")
        pos = 0
        for i, c in enumerate(cuts):
            if not (_int(c.get("frames")) and _num(c.get("src_in")) and _num(c.get("src_out"))):
                continue
            fx = ",".join(c.get("fx", []) + ([f"caption:{c['caption']}"] if c.get("caption") else []))
            lines.append(f"{i + 1:>3} {c.get('id', ''):<4} {c.get('take', ''):<4} {c.get('exchange', ''):<5} {c.get('beat', ''):<9} "
                         f"{c.get('size', ''):<6} {c.get('scale', 0):>5.2f}  {c['frames']:>6} {c['frames'] / FPS:>6.2f} {pos / FPS:>7.2f}  "
                         f"{c['src_in']:>5.2f}-{c['src_out']:<5.2f} {fx}")
            pos += c["frames"]
        lines.append("")
        for t in takes:
            tc = [c for c in cuts if c.get("take") == t.get("id")]
            fr = sum(c.get("frames", 0) for c in tc)
            scales = "/".join(f"{c.get('scale', 0):.2f}" for c in tc)
            lines.append(f"  {t.get('id'):<3} order {t.get('order')}  role {t.get('role'):<7} exch {t.get('exchange'):<5} "
                         f"dir {t.get('screen_direction'):<4} E{t.get('energy')}  cuts {len(tc)}  {fr / FPS:5.2f} s  scales {scales}  cred {t.get('credits')}")
        lines.append("")
    lines.append(f"takes: {info.get('takes')} ({info.get('new_takes')} new + 1 pilot), cuts: {info.get('cuts')}, "
                 f"total: {info.get('total_sec', 0):.3f} s ({info.get('total_frames')} f @ 24 fps)")
    lines.append(f"fight energy (film order): {info.get('fight_energy')}")
    caps = edl_doc.get("captions", [])
    lines.append(f"captions ({len(caps)}): " + " | ".join(f"{c.get('id')}→{c.get('cut')}: {c.get('vi')}" for c in caps))
    ifs = edl_doc.get("impact_frames", [])
    lines.append(f"impact frames ({len(ifs)}): " + ", ".join(f"{f.get('id')}@ {f.get('cut')}+{f.get('at_frame')}f×{f.get('frames')}" for f in ifs))
    if errs:
        lines.append("")
        lines.append(f"LINT FAIL: {len(errs)} error(s)")
        for code, msg in errs:
            lines.append(f"  [{code}] {msg}")
    else:
        lines.append("LINT PASS")
    return "\n".join(lines)


def main(argv=None):
    argv = list(sys.argv[1:] if argv is None else argv)
    check_files = "--no-files" not in argv
    quiet = "--quiet" in argv
    takes_doc = json.loads((FILM / "takes.json").read_text(encoding="utf-8"))
    edl_doc = json.loads((FILM / "edl.json").read_text(encoding="utf-8"))
    errs, info = lint(takes_doc, edl_doc, lane=LANE, check_files=check_files)
    print(render_report(takes_doc, edl_doc, errs, info, quiet=quiet))
    return 1 if errs else 0


if __name__ == "__main__":
    sys.exit(main())
