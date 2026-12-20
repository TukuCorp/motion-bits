"""Lint film/edl.json + film/takes.json + film/prompts/*.txt for lane stfb. Exit 0 = pass.

Run:  python -X utf8 film/lint_film.py              (from productions/son-thuy/b-elemental)
      python -X utf8 film/lint_film.py --selftest   (proves the camera rules catch bad prompts/moves)

Rules checked
  camera (brief3)
    * banned camera-lock words (keep, hold, same, fixed, still, steady, static, side-on, locked,
      stays, ...) nowhere in the 8 new video prompts or their camera/staging fields
    * LOCK paragraph covers style/faces/clothes/weather/place only (no camera words inside LOCK)
    * MOTION opens with the camera move sentence: names the camera, a movement, parallax,
      and a turn in degrees / travel in metres
    * depth staging language present (lens / foreground / foreshortened / parallax / deep / beyond)
    * each fight take uses a different move from the nine allowed moves; opening and closing
      takes travel too (glide / crane / arc) and every take's move is unique
  timeline   : starts at 0, no gaps/overlaps, frame-exact at 24 fps, total 60-70 s
  takes      : 8 new takes + the pilot = 9; 1 open, 6 new fight + pilot, 1 close;
               required fields; prompt + start frame (+ end frame when set) exist and are 1920x1080
  cuts       : fight cuts 0.8-3.5 s; open/close cuts 1.5-4.0 s; each take feeds 2-3 cuts;
               each take's cuts are its declared cuts, in its exchange, in film order
  sources    : src ranges inside the take's usable range, never overlapping, total used
               span <= planned usable seconds, nothing slower than 1.00x (min 0.85x)
  size       : punch-in crops 1.00-1.35x, varied sizes, focus inside frame
  pairing    : every action cut is followed immediately by a reaction cut; every fight
               take has at least one action and one reaction
  escalation : fight energy non-decreasing, summit throw = 5, open/close <= 2
  stills     : at most 2 painted stills, 2.5 s each, only under a title or caption
  captions   : at most 3, Vietnamese diacritics, inside the film, on their anchor cut
"""
import json
import re
import sys
from collections import defaultdict
from pathlib import Path

from PIL import Image

HERE = Path(__file__).resolve().parent
ROOT = HERE.parent.parent.parent.parent  # repo root (motion-bits)
BASE = HERE.parent  # productions/son-thuy/b-elemental
EPS = 1e-3

TAKE_FIELDS = ["id", "order", "role", "exchange", "title", "start_frame", "prompt_file",
               "take_file", "planned_usable_s", "usable_range_s", "cuts", "camera_move",
               "camera", "staging", "screen_direction", "energy", "characters", "references", "beats"]
CUT_FIELDS = ["id", "kind", "exchange", "beat", "size", "start_f", "dur_f", "end_f",
              "start", "dur", "end", "crop", "crop_to", "focus", "speed", "text"]
VIET = re.compile(r"[ăâđêôơưàảãạằắẳẵặầấẩẫậèẻẽẹềếểễệìỉĩịòỏõọồốổỗộờớởỡợùủũụừứửữựỳýỷỹỵ]", re.I)
ALLOWED_BEATS = {"action", "reaction", "setup", "resolution", "title", "end"}

# ---- brief3-camera vocabulary ---------------------------------------------------------------
FIGHT_MOVES = [
    "camera rides the wave or flying rock to its target",
    "half orbit around the clash",
    "chase cam low behind a runner",
    "crane dive from the sky to ground level",
    "whip from attacker to defender",
    "fall beside the falling man",
    "under-the-leap worm's-eye pass",
    "fast pull-back revealing the giant scale",
    "spiral up the mountain as it rises",
]
OPEN_CLOSE_MOVES = {
    "glide and rising crane": ("glide", "crane"),
    "sideways glide and arc": ("glide", "arc"),
}
PILOT_MOVE = "none (existing pilot clip; best 2 s only)"

BANNED_CAM = ["keep", "keeps", "keeping", "kept", "hold", "holds", "holding", "held", "same",
              "fixed", "fix", "still", "steady", "steadily", "static", "side-on", "locked",
              "lock", "locks", "stays", "stay", "staying", "remained", "remain", "remains",
              "stationary", "motionless", "unchanged", "exactly", "identical", "constant",
              "unmoved", "tripod"]
BANNED_RX = re.compile(r"(?<![A-Za-z])(" + "|".join(re.escape(w) for w in sorted(BANNED_CAM, key=len, reverse=True)) + r")(?![A-Za-z])", re.I)
LOCK_CAM_WORDS = ["camera", "lens", "shot", "framing", "angle", "focus", "close-up", "zoom", "pan",
                  "dolly", "orbit", "tilt", "crane", "aerial", "wide", "telephoto", "macro",
                  "depth of field", "point of view", "pov", "frame", "foreground", "background",
                  "foreshorten", "parallax"]
CAM_VERBS = ["starts", "begins", "drops", "dropping", "orbits", "rises", "sweeps", "spirals",
             "whips", "dives", "diving", "chases", "falls", "falling", "rides", "plunges",
             "glides", "cranes", "skims", "races", "circles", "pulls", "arcs", "runs", "flies"]
SPEED_WORDS = ["fast", "quick", "quickly", "sweeps", "sweeping", "swooping", "plunges", "plunging",
               "dives", "diving", "races", "racing", "spirals", "spiralling", "spiraling", "whips",
               "whip", "sweeps", "drops", "dropping", "falls", "falling", "chases", "glides"]
DEPTH_WORDS = ["lens", "foreground", "foreshorten", "foreshortened", "parallax", "deep", "deeper",
               "beyond", "past him", "toward the camera", "past the camera", "past the lens"]


def camera_rule_errors(takes, prompts):
    """prompts: dict take_id -> prompt text. Returns list of error strings (brief3-camera rules)."""
    errs = []
    fight_moves = {}
    seen_moves = {}
    for t in takes:
        tid = t["id"]
        role = t["role"]
        mv = t.get("camera_move", "")
        if role == "pilot":
            if mv != PILOT_MOVE:
                errs.append(f"take {tid}: pilot camera_move must be '{PILOT_MOVE}'")
            if t.get("usable_range_s", [0, 99])[1] > 2.0 + 1e-9 or t.get("planned_usable_s", 99) > 2.0 + 1e-9:
                errs.append(f"take {tid}: pilot clip may only be used for its best 1-2 s (usable {t.get('usable_range_s')}, planned {t.get('planned_usable_s')})")
            continue
        # move vocabulary
        if role == "fight":
            if mv not in FIGHT_MOVES:
                errs.append(f"take {tid}: camera_move '{mv}' is not one of the nine allowed fight moves")
            if mv in fight_moves:
                errs.append(f"take {tid}: camera_move '{mv}' duplicates take {fight_moves[mv]} (two fight takes with the same move)")
            fight_moves[mv] = tid
        else:  # open / close
            if mv not in OPEN_CLOSE_MOVES:
                errs.append(f"take {tid}: {role} camera_move '{mv}' must be one of {sorted(OPEN_CLOSE_MOVES)}")
            else:
                cm = (t.get("camera", "") + " " + mv).lower()
                if not all(w in cm for w in OPEN_CLOSE_MOVES[mv]):
                    errs.append(f"take {tid}: {role} camera text must describe the travel ({OPEN_CLOSE_MOVES[mv]})")
        if mv in seen_moves:
            errs.append(f"take {tid}: camera_move '{mv}' duplicates take {seen_moves[mv]}")
        seen_moves[mv] = tid

        # banned camera words in fields
        for fld in ("camera_move", "camera", "staging"):
            txt = str(t.get(fld, ""))
            for m in BANNED_RX.finditer(txt):
                errs.append(f"take {tid}: banned camera word '{m.group(0)}' in field {fld}: ...{txt[max(0, m.start()-24):m.end()+24]}...")

        # prompt text checks
        prompt = prompts.get(tid)
        if prompt is None:
            errs.append(f"take {tid}: prompt file missing")
            continue
        scan = re.sub(r"^\s*LOCK\s*:", "SCENE:", prompt, count=1, flags=re.I)
        for m in BANNED_RX.finditer(scan):
            ctx = scan[max(0, m.start() - 28):m.end() + 28].replace("\n", " ")
            errs.append(f"take {tid}: banned camera word '{m.group(0)}' in prompt: ...{ctx}...")
        if re.search(r"as in the first frame|as drawn in the first frame", scan, re.I):
            errs.append(f"take {tid}: prompt refers to 'the first frame' (LOCK must describe style/faces/clothes/weather/place itself)")
        # LOCK paragraph
        m = re.search(r"LOCK\s*:\s*(.*?)(?:\n\s*\n|\n?\s*MOTION\s*:)", prompt, re.S | re.I)
        if not m:
            errs.append(f"take {tid}: prompt has no LOCK paragraph")
        else:
            lock = m.group(1).lower()
            for w in LOCK_CAM_WORDS:
                if re.search(r"(?<![a-z])" + re.escape(w) + r"(?![a-z])", lock):
                    errs.append(f"take {tid}: LOCK paragraph mentions camera term '{w}' (LOCK covers style, faces, clothes, weather, place only)")
            if "tunic" not in lock:
                errs.append(f"take {tid}: LOCK paragraph does not name the clothes (tunic)")
            if not any(w in lock for w in ("ink", "cel", "style", "painterly", "painted")):
                errs.append(f"take {tid}: LOCK paragraph does not name the style")
        # MOTION opens with the camera move
        mi = re.search(r"MOTION\s*:\s*(.*)$", prompt, re.S | re.I)
        if not mi:
            errs.append(f"take {tid}: prompt has no MOTION part")
            continue
        motion = mi.group(1).strip()
        first = motion.split(". ", 1)[0]
        low = first.lower()
        if "camera" not in low:
            errs.append(f"take {tid}: MOTION does not open with a camera move sentence")
        if not any(re.search(r"(?<![a-z])" + v + r"(?![a-z])", low) for v in CAM_VERBS):
            errs.append(f"take {tid}: MOTION opening sentence has no camera movement verb")
        if "parallax" not in low:
            errs.append(f"take {tid}: MOTION opening sentence does not promise strong parallax")
        if not re.search(r"\bdegrees?\b|°|\bmetres?\b|\bmeters?\b", low):
            errs.append(f"take {tid}: MOTION opening sentence gives no turn in degrees or travel in metres")
        if not any(w in motion.lower()[:420] for w in SPEED_WORDS):
            errs.append(f"take {tid}: MOTION camera move has no speed word (dive/sweep/race/spiral/fall/ride/glide fast)")
        # depth staging language
        ml = motion.lower()
        if sum(1 for w in DEPTH_WORDS if w in ml) < 3:
            errs.append(f"take {tid}: MOTION lacks depth staging language (foreground/deep/lens/foreshortened/parallax/beyond)")
        if "warping" not in scan.lower() and "no warps" not in scan.lower():
            errs.append(f"take {tid}: prompt does not forbid warping")
    return errs


def selftest(takes, prompts):
    print("selftest: camera rules must CATCH these bad cases")
    ok = True
    # 1. banned camera word injected into a prompt
    bad = dict(prompts)
    bad["t04-fist-in-ice"] = prompts["t04-fist-in-ice"].replace("MOTION: ", "MOTION: The camera keeps a fixed position and holds steady; ")
    e1 = camera_rule_errors(takes, bad)
    hit1 = any("banned camera word" in e for e in e1)
    print(f"  case 1 banned words in prompt      -> {'caught' if hit1 else 'MISSED'} ({len(e1)} errors)")
    ok &= hit1
    # 2. two fight takes with the same camera move
    t2 = json.loads(json.dumps(takes))
    a = next(t for t in t2 if t["id"] == "t05-levee-channel")
    b = next(t for t in t2 if t["id"] == "t06-mountain-climb")
    a["camera_move"] = b["camera_move"]
    e2 = camera_rule_errors(t2, prompts)
    hit2 = any("two fight takes with the same move" in e for e in e2)
    print(f"  case 2 duplicate fight camera move -> {'caught' if hit2 else 'MISSED'} ({len(e2)} errors)")
    ok &= hit2
    # 3. camera lock phrase in a LOCK paragraph
    bad = dict(prompts)
    bad["t02-ice-mat"] = prompts["t02-ice-mat"].replace("Full-speed real-time action", "Camera holds the wide side-on view. Full-speed real-time action")
    e3 = camera_rule_errors(takes, bad)
    hit3 = any("banned camera word" in e for e in e3) or any("LOCK paragraph mentions camera term" in e for e in e3)
    print(f"  case 3 camera lock in LOCK/MOTION  -> {'caught' if hit3 else 'MISSED'} ({len(e3)} errors)")
    ok &= hit3
    print("SELFTEST " + ("PASS" if ok else "FAIL"))
    return 0 if ok else 1


def main():
    takes_doc = json.loads((HERE / "takes.json").read_text(encoding="utf-8"))
    edl = json.loads((HERE / "edl.json").read_text(encoding="utf-8"))
    takes = takes_doc["takes"]
    take_by_id = {t["id"]: t for t in takes}
    cuts = edl["cuts"]
    cut_by_id = {c["id"]: c for c in cuts}

    # ---- load prompt texts for the camera rules ----
    prompts = {}
    for t in takes:
        if t["role"] == "pilot":
            continue
        p = (BASE / t["prompt_file"]) if not t["prompt_file"].startswith("productions/") else (ROOT / t["prompt_file"])
        if p.exists():
            prompts[t["id"]] = p.read_text(encoding="utf-8")
    if "--selftest" in sys.argv:
        return selftest(takes, prompts)

    errors, notes = [], []

    def err(msg):
        errors.append(msg)

    # ---------------- format / timeline ----------------
    fps = edl.get("fps")
    if fps != 24:
        err(f"fps {fps} != 24")
    if [edl.get("width"), edl.get("height")] != [1920, 1080]:
        err(f"size {edl.get('width')}x{edl.get('height')} != 1920x1080")
    total_f = edl.get("total_frames", -1)
    dur_total = total_f / fps if fps else 0
    if abs(edl.get("duration", -1) - dur_total) > EPS:
        err(f"duration {edl.get('duration')} != total_frames/fps {dur_total:.4f}")
    if not (60.0 <= dur_total <= 70.0):
        err(f"total length {dur_total:.3f}s not in 60-70")
    notes.append(f"length: {dur_total:.3f} s = {total_f} frames @ {fps} fps, {len(cuts)} cuts")

    run = 0
    ids = set()
    for c in cuts:
        cid = c.get("id", "?")
        if cid in ids:
            err(f"{cid}: duplicate cut id")
        ids.add(cid)
        for f in CUT_FIELDS:
            if f not in c or c[f] in ("", None):
                err(f"{cid}: missing field {f}")
        if c["start_f"] != run:
            err(f"{cid}: start_f {c['start_f']} != running end {run} (gap/overlap)")
        if c["dur_f"] <= 0 or c["end_f"] - c["start_f"] != c["dur_f"]:
            err(f"{cid}: bad frame arithmetic")
        for k in ("start", "dur", "end"):
            if abs(c[k] - c[k + "_f"] / fps) > EPS:
                err(f"{cid}: {k}={c[k]} not frame-exact")
        if abs(c["start"] + c["dur"] - c["end"]) > 2e-3:
            err(f"{cid}: start+dur != end")
        if c["beat"] not in ALLOWED_BEATS:
            err(f"{cid}: bad beat {c['beat']}")
        run = c["end_f"]
    if run != total_f:
        err(f"last cut ends at frame {run} != total_frames {total_f}")

    # ---------------- takes ----------------
    new_takes = [t for t in takes if t["role"] != "pilot"]
    pilots = [t for t in takes if t["role"] == "pilot"]
    if len(pilots) != 1:
        err(f"expected exactly 1 pilot take, got {len(pilots)}")
    if len(new_takes) != 8:
        err(f"expected 8 new takes + pilot, got {len(new_takes)} new + {len(pilots)} pilot")
    roles = defaultdict(int)
    for t in takes:
        roles[t["role"]] += 1
    if roles != {"open": 1, "pilot": 1, "fight": 6, "close": 1}:
        err(f"role mix {dict(roles)} != open 1, pilot 1, fight 6, close 1")
    notes.append("takes: 9 = 1 open + 1 pilot + 6 new fight + 1 close")

    orders = sorted(t["order"] for t in takes)
    if orders != list(range(1, len(takes) + 1)):
        err(f"take order values {orders} not 1..{len(takes)}")
    tid_seen = set()
    for t in takes:
        tid = t.get("id", "?")
        if tid in tid_seen:
            err(f"take {tid}: duplicate id")
        tid_seen.add(tid)
        for f in TAKE_FIELDS:
            if f not in t or t[f] in ("", None, []):
                err(f"take {tid}: missing field {f}")
        if not (isinstance(t.get("energy"), int) and 1 <= t["energy"] <= 5):
            err(f"take {tid}: energy {t.get('energy')} not in 1..5")
        if not (2 <= len(t.get("cuts", [])) <= 3):
            err(f"take {tid}: {len(t.get('cuts', []))} cuts (needs 2-3)")
        prompt = BASE / t["prompt_file"] if not t["prompt_file"].startswith("productions/") else ROOT / t["prompt_file"]
        if not prompt.exists():
            err(f"take {tid}: prompt file missing: {prompt}")
        for key, label in (("start_frame", "start frame"), ("end_frame", "end frame")):
            rel = t.get(key)
            if not rel:
                continue
            frame = BASE / rel
            if not frame.exists():
                err(f"take {tid}: {label} missing: {frame}")
            else:
                with Image.open(frame) as im:
                    if im.size != (1920, 1080):
                        err(f"take {tid}: {label} {im.size} != 1920x1080")
        if t["role"] == "pilot":
            pf = ROOT / t["take_file"]
            if not pf.exists():
                err(f"take {tid}: pilot take file missing: {pf}")
            if t["prompt_file"] != "productions/son-thuy/pilot/B.txt":
                err(f"take {tid}: pilot prompt should be productions/son-thuy/pilot/B.txt")
        if t["role"] in ("open", "close") and t["energy"] > 2:
            err(f"take {tid}: {t['role']} energy {t['energy']} > 2")
    present = sum(1 for t in takes if (BASE / t["start_frame"]).exists())
    ends = [t["id"] for t in takes if t.get("end_frame")]
    notes.append(f"start frames: {present}/{len(takes)} present; end frames: {ends or 'none'}")

    # ---------------- brief3 camera rules on prompts + moves ----------------
    cam_errs = camera_rule_errors(takes, prompts)
    for e in cam_errs:
        err(e)
    notes.append("camera moves: " + "; ".join(f"{t['id']}={t['camera_move']}" for t in takes))

    # ---------------- cut -> take mapping ----------------
    edl_take_cuts = [c for c in cuts if c["kind"] == "take"]
    edl_stills = [c for c in cuts if c["kind"] == "still"]
    if len(edl_take_cuts) + len(edl_stills) != len(cuts):
        err("unknown cut kind")
    by_take = defaultdict(list)
    for c in cuts:
        if c["kind"] == "still":
            if c.get("take") is not None:
                err(f"{c['id']}: still must have take null")
            if not (BASE / c.get("still", "")).exists():
                err(f"{c['id']}: still file missing {c.get('still')}")
            continue
        tk = take_by_id.get(c.get("take"))
        if tk is None:
            err(f"{c['id']}: unknown take {c.get('take')}")
            continue
        by_take[tk["id"]].append(c)
        if c["exchange"] != tk["exchange"]:
            err(f"{c['id']}: exchange {c['exchange']} != take exchange {tk['exchange']}")
        if c.get("staging") != tk["staging"]:
            err(f"{c['id']}: staging field does not match take {tk['id']}")
    for t in takes:
        got = [c["id"] for c in by_take[t["id"]]]
        if got != t["cuts"]:
            err(f"take {t['id']}: EDL cuts {got} != declared {t['cuts']}")
        if not (2 <= len(got) <= 3):
            err(f"take {t['id']}: feeds {len(got)} cuts (needs 2-3)")
    seq_orders = []
    for c in cuts:
        if c["kind"] == "still":
            idx = cuts.index(c)
            if idx not in (0, len(cuts) - 1):
                err(f"{c['id']}: painted still only allowed at the very start or end")
        else:
            seq_orders.append(take_by_id[c["take"]]["order"])
    if seq_orders != sorted(seq_orders):
        err(f"takes out of story order in EDL: {seq_orders}")
    if sorted(set(seq_orders)) != list(range(1, len(takes) + 1)):
        err("not every take is used in the EDL")
    notes.append("cuts per take: " + ", ".join(f"{t['id']}={len(t['cuts'])}" for t in takes))

    # ---------------- durations, sources, crops, focus ----------------
    by_exchange = {e["id"]: e for e in edl["exchanges"]}
    used_ex = set()
    fight_cuts = []
    punch_cuts = 0
    crop_values = set()
    for c in cuts:
        ce = c["exchange"]
        used_ex.add(ce)
        ex = by_exchange.get(ce)
        if ex is None:
            err(f"{c['id']}: exchange {ce} not declared in edl.exchanges")
            continue
        kind = ex.get("kind")
        if c["kind"] == "still":
            continue
        tk = take_by_id.get(c["take"], {})
        role = tk.get("role")
        if kind == "fight":
            fight_cuts.append(c)
            if not (0.8 - 1e-9 <= c["dur"] <= 3.5 + 1e-9):
                err(f"{c['id']}: fight cut {c['dur']:.3f}s outside 0.8-3.5 s")
            if role not in ("fight", "pilot"):
                err(f"{c['id']}: fight exchange cut comes from {role} take")
            if c["beat"] not in ("action", "reaction"):
                err(f"{c['id']}: fight beat {c['beat']} not action/reaction")
        elif kind in ("setup", "close"):
            if not (1.5 <= c["dur"] <= 4.0):
                err(f"{c['id']}: {kind} cut {c['dur']:.3f}s outside 1.5-4.0 s")
            want = "setup" if kind == "setup" else "resolution"
            if c["beat"] != want:
                err(f"{c['id']}: {kind} cut beat {c['beat']} != {want}")
            want_role = "open" if kind == "setup" else "close"
            if role != want_role:
                err(f"{c['id']}: {kind} cut comes from {role} take, expected {want_role}")
        elif kind == "still":
            err(f"{c['id']}: take cut uses still exchange {ce}")

        if c["speed"] != 1.0 or c["speed"] < 0.85:
            err(f"{c['id']}: speed {c['speed']} must be 1.00 (never below 0.85)")
        if "src_in" not in c or "src_out" not in c:
            err(f"{c['id']}: missing src_in/src_out")
        else:
            if abs((c["src_out"] - c["src_in"]) - c["dur"]) > 2e-3:
                err(f"{c['id']}: src_out-src_in != dur at 1.00x")
            lo, hi = tk["usable_range_s"]
            if c["src_in"] < lo - 1e-9 or c["src_out"] > hi + 1e-9:
                err(f"{c['id']}: src {c['src_in']}-{c['src_out']} outside usable range {lo}-{hi}")
            if c["src_out"] > 8.0 + 1e-9:
                err(f"{c['id']}: src_out {c['src_out']} > 8.0 s clip length")

        cr, ct = c["crop"], c["crop_to"]
        if not (1.0 <= cr <= 1.35 and 1.0 <= ct <= 1.35):
            err(f"{c['id']}: crop {cr}->{ct} outside 1.00-1.35")
        fx, fy = c["focus"]
        if not (0.0 <= fx <= 1.0 and 0.0 <= fy <= 1.0):
            err(f"{c['id']}: focus {c['focus']} outside frame")
        if max(cr, ct) > 1.05:
            punch_cuts += 1
            crop_values.add(round(ct, 2))
        if abs(cr - ct) > 1e-9 and c["kind"] == "take":
            err(f"{c['id']}: take cuts keep crop constant within a cut (crop=crop_to)")

    for t in takes:
        tcuts = sorted(by_take[t["id"]], key=lambda c: c["src_in"])
        lo, hi = t["usable_range_s"]
        prev_out = None
        for c in tcuts:
            if prev_out is not None and c["src_in"] < prev_out - 1e-6:
                err(f"take {t['id']}: cuts {c['id']} overlaps previous source range")
            prev_out = c["src_out"]
        if tcuts:
            span = max(c["src_out"] for c in tcuts) - min(c["src_in"] for c in tcuts)
            total_used = sum(c["dur"] for c in tcuts)
            if total_used > t["planned_usable_s"] + 1e-6:
                err(f"take {t['id']}: {total_used:.3f}s used > planned {t['planned_usable_s']}")
            if span > t["planned_usable_s"] + 1e-6:
                err(f"take {t['id']}: source span {span:.3f}s > planned {t['planned_usable_s']}")
            if total_used > 8.0:
                err(f"take {t['id']}: {total_used:.3f}s of cuts > 8.0 s take length")
            if min(c["src_in"] for c in tcuts) < lo - 1e-9 or max(c["src_out"] for c in tcuts) > hi + 1e-9:
                err(f"take {t['id']}: source range outside usable_range_s {t['usable_range_s']}")

    # takes.json beat ranges must match the EDL cuts of that take
    for t in takes:
        beats = []
        for b in t.get("beats", []):
            try:
                a, z = (float(x) for x in b["src"].split("-"))
            except Exception:
                err(f"take {t['id']}: bad beat range {b.get('src')}")
                continue
            beats.append((a, z))
        for c in by_take[t["id"]]:
            if not any(abs(a - c["src_in"]) <= 0.006 and abs(z - c["src_out"]) <= 0.006 for a, z in beats):
                err(f"{c['id']}: src {c['src_in']}-{c['src_out']} not listed in take {t['id']} beats")

    if punch_cuts < 8:
        err(f"only {punch_cuts} punch-in cuts (>1.05x); vary size more (need >= 8)")
    if len(crop_values) < 5:
        err(f"only {len(crop_values)} distinct punch-in sizes {sorted(crop_values)}; need >= 5")
    notes.append(f"fight cuts: {len(fight_cuts)}, duration {min(c['dur'] for c in fight_cuts):.3f}-"
                 f"{max(c['dur'] for c in fight_cuts):.3f} s; punch-ins: {punch_cuts} cuts, sizes "
                 f"{sorted(crop_values)} (max {max(crop_values):.2f}x)")

    # ---------------- pairing: action -> reaction ----------------
    for i, c in enumerate(cuts):
        if c["exchange"] in by_exchange and by_exchange[c["exchange"]].get("kind") == "fight":
            if c["beat"] == "action":
                nxt = cuts[i + 1] if i + 1 < len(cuts) else None
                nxt_kind = by_exchange.get(nxt["exchange"], {}).get("kind") if nxt else None
                if nxt is None or nxt["beat"] != "reaction" or nxt_kind != "fight":
                    err(f"{c['id']}: action cut is not followed immediately by a reaction cut")
    for t in takes:
        if t["role"] in ("fight", "pilot"):
            beats = [c["beat"] for c in by_take[t["id"]]]
            if "action" not in beats or "reaction" not in beats:
                err(f"take {t['id']}: needs at least one action and one reaction cut, got {beats}")
    pairs = sum(1 for i, c in enumerate(cuts[:-1])
                if c["beat"] == "action" and cuts[i + 1]["beat"] == "reaction")
    notes.append(f"action->reaction pairs: {pairs}")

    # ---------------- escalation & story requirements ----------------
    fight_takes = [t for t in takes if t["role"] in ("fight", "pilot")]
    fight_takes.sort(key=lambda t: t["order"])
    energies = [t["energy"] for t in fight_takes]
    if energies != sorted(energies):
        err(f"fight energy not non-decreasing: {energies}")
    if energies and max(energies) != 5:
        err(f"fight energy never reaches 5: {energies}")
    top = [t["id"] for t in fight_takes if t["energy"] == 5]
    if len(top) != 1 or "summit" not in top[0]:
        err(f"energy 5 should sit on the summit throw only, got {top}")
    for must in ("ex4-cuff", "ex7-summit"):
        if must not in {t["exchange"] for t in takes}:
            err(f"required exchange missing: {must}")
    if not any("fist" in t["title"].lower() and "ice" in t["title"].lower() for t in takes):
        err("required beat missing: the fist caught in ice")
    if "summit throw" not in " ".join(t["title"].lower() for t in takes):
        err("required beat missing: the summit throw")
    notes.append(f"fight energy by order: {dict(zip([t['id'] for t in fight_takes], energies))}")

    for eid, ex in by_exchange.items():
        if eid not in used_ex:
            err(f"exchange {eid} declared but unused")
    take_exchanges = {t["exchange"] for t in takes}
    edl_take_ex = {c["exchange"] for c in edl_take_cuts}
    if take_exchanges != edl_take_ex:
        err(f"takes exchanges {sorted(take_exchanges)} != EDL take exchanges {sorted(edl_take_ex)}")

    # ---------------- stills, captions, title ----------------
    if len(edl_stills) > 2:
        err(f"{len(edl_stills)} painted stills > 2")
    caps = edl.get("captions", [])
    if len(caps) > 3:
        err(f"{len(caps)} captions > 3")
    for s in edl_stills:
        if s["dur"] > 2.5 + 1e-9:
            err(f"{s['id']}: still {s['dur']}s > 2.5 s")
        covered = any(not (c["end"] <= s["start"] or c["start"] >= s["end"]) for c in caps)
        ti = edl.get("title", {})
        titled = ti.get("start", 1e9) < s["end"] and ti.get("end", -1) > s["start"]
        if not (covered or titled):
            err(f"{s['id']}: still is not under any title or caption")
    cap_seen = set()
    for c in caps:
        cid = c.get("id")
        if cid in cap_seen:
            err(f"caption {cid}: duplicate id")
        cap_seen.add(cid)
        if not (0 <= c["start_f"] < c["end_f"] <= total_f):
            err(f"caption {cid}: outside timeline")
        if abs(c["start"] - c["start_f"] / fps) > EPS or abs(c["end"] - c["end_f"] / fps) > EPS:
            err(f"caption {cid}: not frame-exact")
        if not VIET.search(c["text"]):
            err(f"caption {cid}: no Vietnamese diacritics: {c['text']}")
        anchor = c.get("on_cut")
        if anchor not in cut_by_id:
            err(f"caption {cid}: anchor cut {anchor} missing")
        else:
            a = cut_by_id[anchor]
            if not (a["start"] - EPS <= c["start"] <= a["end"]):
                err(f"caption {cid}: does not start on its anchor cut {anchor}")
        if not any(not (c["end"] <= k["start"] or c["start"] >= k["end"]) for k in cuts):
            err(f"caption {cid}: not over any cut")
    caps_sorted = sorted(caps, key=lambda c: c["start"])
    for a, b in zip(caps_sorted, caps_sorted[1:]):
        if b["start"] < a["end"] - EPS:
            err(f"captions {a['id']} and {b['id']} overlap")
    ti = edl.get("title", {})
    if not ti.get("text"):
        err("title text missing")
    elif not (0 <= ti.get("start", -1) < ti.get("end", -1) <= (edl_stills[0]["end"] if edl_stills else 3.0) + EPS):
        err("title must sit inside the first 2.5 s card")
    still_desc = ", ".join(f"{s['id']}={s['still']} ({s['dur']}s)" for s in edl_stills)
    notes.append(f"stills: {still_desc}")
    notes.append("captions: " + " | ".join(f"{c['id']} {c['start']:.2f}-{c['end']:.2f} \"{c['text']}\"" for c in caps))

    for n in notes:
        print("  " + n)
    if errors:
        print("FAIL")
        for e in errors:
            print("  - " + e)
        return 1
    print("PASS: lint_film.py")
    return 0


if __name__ == "__main__":
    sys.exit(main())
