"""Lint shots.json for the stb film. Exit 0 = pass."""
import json
import re
import sys
from collections import defaultdict
from pathlib import Path

HERE = Path(__file__).resolve().parent
REQUIRED = [
    "id", "start", "dur", "framing", "camera", "action", "screen_direction",
    "characters", "start_frame", "end_frame", "method", "sfx", "music",
    "transition", "exchange",
]
METHODS = {"veo", "sakuga", "still", "card"}
DIRS = {"L>R", "R>L", "neutral"}
MAX_TAKES = 10
MAX_TAKE_SEC = 8.0
MAX_SHOT = 5.0
HOLD_MAX = 6.0


def main():
    data = json.loads((HERE / "shots.json").read_text(encoding="utf-8"))
    shots = data["shots"]
    caps = data.get("captions", [])
    errors = []
    notes = []

    # 1. count
    if not (22 <= len(shots) <= 32):
        errors.append(f"shot count {len(shots)} not in 22..32")
    notes.append(f"shots: {len(shots)}")

    # 2. fields, methods, action beats
    ids = set()
    for i, s in enumerate(shots):
        sid = s.get("id", f"#{i}")
        if sid in ids:
            errors.append(f"{sid}: duplicate id")
        ids.add(sid)
        for f in REQUIRED:
            if f not in s or s[f] in ("", None):
                errors.append(f"{sid}: missing field {f}")
        if s.get("method") not in METHODS:
            errors.append(f"{sid}: bad method {s.get('method')}")
        if s.get("screen_direction") not in DIRS:
            errors.append(f"{sid}: bad screen_direction {s.get('screen_direction')}")
        act = s.get("action", "").lower()
        for beat in ("wind-up", "hit", "aftermath"):
            if beat not in act:
                errors.append(f"{sid}: action missing '{beat}' beat")
        if s.get("method") == "veo" and not s.get("take"):
            errors.append(f"{sid}: veo shot without take id")

    # 3. timeline: no gaps, total length
    t = 0.0
    for s in shots:
        if abs(s["start"] - t) > 1e-6:
            errors.append(
                f"{s['id']}: start {s['start']} != previous end {t} (gap/overlap)"
            )
        if s["dur"] <= 0:
            errors.append(f"{s['id']}: non-positive dur")
        t = s["start"] + s["dur"]
    total = t
    if not (75.0 <= total <= 90.0):
        errors.append(f"total length {total:.2f}s not in 75..90")
    notes.append(f"total length: {total:.2f}s")

    # 4. shot length: none over 5 s except exactly one hold
    holds = []
    for s in shots:
        if s["dur"] > MAX_SHOT:
            if s.get("hold"):
                holds.append(s["id"])
                if s["dur"] > HOLD_MAX:
                    errors.append(f"{s['id']}: hold {s['dur']}s exceeds {HOLD_MAX}s")
            else:
                errors.append(f"{s['id']}: dur {s['dur']}s > {MAX_SHOT}s without hold flag")
    if len(holds) != 1:
        errors.append(f"expected exactly one hold shot over {MAX_SHOT}s, got {holds}")
    notes.append(f"hold: {holds}")

    # 5. screen direction kept within each exchange
    declared = data.get("exchange_directions", {})
    by_ex = defaultdict(list)
    for s in shots:
        by_ex[s["exchange"]].append(s)
    for ex, group in by_ex.items():
        dirs = {s["screen_direction"] for s in group}
        if len(dirs) != 1:
            errors.append(f"exchange {ex}: mixed screen directions {sorted(dirs)}")
        direction = next(iter(dirs))
        if ex in declared and declared[ex] != direction:
            errors.append(
                f"exchange {ex}: direction {direction} != declared {declared[ex]}"
            )
        if ex not in ("setup", "close") and direction == "neutral":
            errors.append(f"exchange {ex}: fight exchange cannot be neutral")
    for ex in declared:
        if ex not in by_ex:
            errors.append(f"exchange {ex} declared but has no shots")
    notes.append(
        "exchanges: "
        + ", ".join(f"{ex}:{next(iter({s['screen_direction'] for s in g}))}"
                    for ex, g in by_ex.items())
    )

    # 6. veo takes: at most 10 distinct, each <= 8 s of usable output
    take_dur = defaultdict(float)
    take_shots = defaultdict(list)
    for s in shots:
        if s["method"] == "veo":
            take_dur[s["take"]] += s["dur"]
            take_shots[s["take"]].append(s["id"])
    if len(take_dur) > MAX_TAKES:
        errors.append(f"{len(take_dur)} Veo takes > {MAX_TAKES}")
    for tk, d in take_dur.items():
        if d > MAX_TAKE_SEC + 1e-6:
            errors.append(f"take {tk}: {d:.2f}s of cuts exceeds {MAX_TAKE_SEC}s")
    notes.append(
        f"veo takes: {len(take_dur)} -> "
        + ", ".join(f"{tk}={d:.1f}s({'+'.join(take_shots[tk])})"
                    for tk, d in take_dur.items())
    )

    # 7. captions: at most 3, Vietnamese diacritics present, inside timeline
    if len(caps) > 3:
        errors.append(f"{len(caps)} captions > 3")
    for c in caps:
        if not (0 <= c["start"] < c["end"] <= total):
            errors.append(f"caption outside timeline: {c}")
        if not re.search(r"[ăâđêôơưàảãạằắẳẵặầấẩẫậèẻẽẹềếểễệìỉĩịòỏõọồốổỗộờớởỡợùủũụừứửữựỳýỷỹỵ]", c["text"], re.I):
            errors.append(f"caption has no Vietnamese diacritics: {c['text']}")
    notes.append(f"captions: {len(caps)}")

    # 8. method mix
    mix = defaultdict(int)
    for s in shots:
        mix[s["method"]] += 1
    notes.append("methods: " + ", ".join(f"{k}={v}" for k, v in sorted(mix.items())))

    for n in notes:
        print("  " + n)
    if errors:
        print("FAIL")
        for e in errors:
            print("  - " + e)
        return 1
    print("PASS: lint_shots.py")
    return 0


if __name__ == "__main__":
    sys.exit(main())
