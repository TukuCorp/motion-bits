#!/usr/bin/env python3
"""Lint shots.json for the a-anime lane (Son Tinh vs Thuy Tinh, theatrical anime action).

Checks from brief-common.md task 2 and Done-when:
  * total length 75-90 s, no gaps, starts at 0
  * schema fields present, method enum, action enum, sakuga fps 8-12
  * screen direction kept within an exchange
  * at most 10 Veo takes, each take 1-3 cuts, each take <= 8.0 s
  * no shot over 5 s except one hold
  * set-up <= 12 s, fight >= 50 s, at most 3 Vietnamese captions with diacritics
"""
import json
import sys
import unicodedata
from collections import defaultdict
from pathlib import Path

HERE = Path(__file__).resolve().parent
DATA = HERE / "shots.json"
EPS = 1e-6
REQUIRED = ["id", "start", "dur", "framing", "camera", "action", "screen_direction",
            "characters", "start_frame", "end_frame", "method", "sfx", "music", "transition"]
METHODS = {"veo", "sakuga", "still", "card"}
ACTIONS = {"wind-up", "hit", "aftermath"}
DIRECTIONS = {"ST-L", "ST-R"}
KNOWN_CHARS = {"Son Tinh", "Thuy Tinh", "My Nuong", "villagers", "water creatures", "thuong luong"}


def has_diacritic(text):
    return any(unicodedata.name(ch).startswith("LATIN SMALL LETTER") and ord(ch) > 127 for ch in text)


def main():
    data = json.loads(DATA.read_text(encoding="utf-8"))
    meta, shots = data["meta"], data["shots"]
    errors, notes = [], []

    def bad(msg):
        errors.append(msg)

    if not isinstance(shots, list) or not shots:
        print("FAIL: no shots")
        return 1

    # --- schema + per-shot fields
    ids = set()
    for i, s in enumerate(shots):
        tag = s.get("id", f"#{i}")
        for k in REQUIRED:
            if k not in s or s[k] is None or s[k] == "" or (s[k] == [] and k != "characters"):
                bad(f"{tag}: missing/empty required field '{k}'")
        if tag in ids:
            bad(f"{tag}: duplicate id")
        ids.add(tag)
        if not isinstance(s.get("dur"), (int, float)) or s["dur"] <= 0:
            bad(f"{tag}: dur must be a positive number")
        if not isinstance(s.get("start"), (int, float)):
            bad(f"{tag}: start must be a number")
        if s.get("method") not in METHODS:
            bad(f"{tag}: method {s.get('method')!r} not in {sorted(METHODS)}")
        if s.get("action") not in ACTIONS:
            bad(f"{tag}: action {s.get('action')!r} not in {sorted(ACTIONS)}")
        if s.get("screen_direction") not in DIRECTIONS:
            bad(f"{tag}: screen_direction {s.get('screen_direction')!r} not in {sorted(DIRECTIONS)}")
        for ch in s.get("characters", []):
            if ch not in KNOWN_CHARS:
                bad(f"{tag}: unknown character {ch!r}")
        if s.get("method") == "sakuga":
            fps = s.get("fps")
            if not isinstance(fps, (int, float)) or not (8 <= fps <= 12):
                bad(f"{tag}: sakuga fps must be 8-12, got {fps!r}")
        if s.get("method") == "veo" and not s.get("take"):
            bad(f"{tag}: veo shot without a take id")
        if s.get("method") != "veo" and s.get("take"):
            bad(f"{tag}: non-veo shot carries take id {s.get('take')!r}")
        if s.get("method") == "card":
            for k in ("start_frame", "end_frame"):
                if not str(s.get(k, "")).startswith("code:"):
                    bad(f"{tag}: card {k} should start with 'code:'")
        else:
            if not isinstance(s.get("start_frame"), str) or not isinstance(s.get("end_frame"), str):
                bad(f"{tag}: start_frame/end_frame must be path strings")
            elif str(s["start_frame"]).startswith("code:") or str(s["end_frame"]).startswith("code:"):
                bad(f"{tag}: only card shots may use code: frames")
        if not isinstance(s.get("description", ""), str) or not s.get("description"):
            bad(f"{tag}: missing description")

    # --- timing: starts at 0, no gaps, 0.25 s grid, total 75-90
    t = 0.0
    over5 = []
    for s in shots:
        if abs(s["start"] - t) > EPS:
            bad(f"{s['id']}: start {s['start']} != running clock {t:.2f} (gap/overlap)")
        q = s["dur"] * 4
        if abs(q - round(q)) > 1e-6:
            bad(f"{s['id']}: dur {s['dur']} is not on a 0.25 s grid")
        if s["dur"] > 5.0 + EPS:
            over5.append((s["id"], s["dur"]))
        t = round(t + s["dur"], 6)
    total = t
    if not (75.0 - EPS <= total <= 90.0 + EPS):
        bad(f"total length {total:.2f} s outside 75-90 s")
    if abs(float(meta.get("total_duration", -1)) - total) > 1e-6:
        bad(f"meta.total_duration {meta.get('total_duration')} != computed {total:.2f}")
    allowed_holds = int(meta.get("holds_over_5s_allowed", 1))
    if len(over5) > allowed_holds:
        bad(f"{len(over5)} shots over 5 s but only {allowed_holds} hold allowed: {over5}")
    elif over5:
        notes.append(f"hold over 5 s: {over5}")
    if not (22 <= len(shots) <= 32):
        bad(f"{len(shots)} shots outside 22-32")

    # --- screen direction kept within an exchange
    by_ex = defaultdict(list)
    for s in shots:
        by_ex[s["exchange"]].append(s)
    for ex, group in by_ex.items():
        dirs = sorted({s["screen_direction"] for s in group})
        if len(dirs) != 1:
            bad(f"exchange {ex}: screen direction changes inside the exchange: {dirs}")
        notes.append(f"exchange {ex}: {len(group)} shots, {sum(s['dur'] for s in group):.2f} s, axis {dirs[0]}")
    for ex in ["prologue", "E1", "E2", "E3", "E4", "E5", "closing"]:
        if ex not in by_ex:
            bad(f"missing exchange '{ex}'")

    # --- Veo takes: <=10, 1-3 cuts, <= 8.0 s each
    takes = defaultdict(list)
    for s in shots:
        if s.get("method") == "veo":
            takes[s["take"]].append(s)
    if len(takes) > 10:
        bad(f"{len(takes)} veo takes, max 10")
    for tk, group in sorted(takes.items()):
        d = sum(s["dur"] for s in group)
        if not (1 <= len(group) <= 3):
            bad(f"take {tk}: {len(group)} cuts, expected 1-3")
        if d > 8.0 + EPS:
            bad(f"take {tk}: {d:.2f} s exceeds one 8 s take")
    veo_cuts = sum(len(g) for g in takes.values())
    notes.append(f"veo: {len(takes)} takes supply {veo_cuts} cuts (max 10 takes); "
                 + ", ".join(f"{k}={sum(s['dur'] for s in g):.1f}s/{len(g)}" for k, g in sorted(takes.items())))

    # --- story shape
    setup_ids = {"prologue"}
    fight_ids = {"E1", "E2", "E3", "E4", "E5"}
    setup = sum(s["dur"] for s in shots if s["exchange"] in setup_ids)
    fight = sum(s["dur"] for s in shots if s["exchange"] in fight_ids)
    closing = sum(s["dur"] for s in shots if s["exchange"] == "closing")
    if setup > 12.0 + EPS:
        bad(f"set-up {setup:.2f} s > 12 s")
    if fight < 50.0 - EPS:
        bad(f"fight {fight:.2f} s < 50 s")
    notes.append(f"setup {setup:.2f} s (<=12), fight {fight:.2f} s (>=50), closing {closing:.2f} s, total {total:.2f} s")

    # --- captions: <=3, Vietnamese diacritics
    caps = [(s["id"], s["caption"]) for s in shots if s.get("caption")]
    if len(caps) > 3:
        bad(f"{len(caps)} captions, max 3: {[c[0] for c in caps]}")
    for sid, cap in caps:
        if not isinstance(cap, str) or not cap.strip():
            bad(f"{sid}: empty caption")
        elif not has_diacritic(cap):
            bad(f"{sid}: caption lacks Vietnamese diacritics: {cap!r}")
    notes.append("captions: " + " | ".join(f"{sid}: {cap}" for sid, cap in caps))

    # --- contact, hero links, cast appearance rule
    both = [s["id"] for s in shots if {"Son Tinh", "Thuy Tinh"} <= set(s.get("characters", []))]
    if not both:
        bad("no shot has both fighters")
    heroes = {s.get("hero"): s["id"] for s in shots if s.get("hero")}
    for h in ("hero-1", "hero-2", "hero-3"):
        if h not in heroes:
            bad(f"{h} not linked to a shot")
    notes.append(f"both fighters in {len(both)} shots: {', '.join(both)}; heroes: {heroes}")
    my_n = [s["id"] for s in shots if "My Nuong" in s.get("characters", [])]
    if len(my_n) > 1:
        bad(f"My Nuong appears in {len(my_n)} shots ({my_n}); sheet rule needs look/my-nuong.png if >1")
    elif len(my_n) == 1:
        notes.append(f"My Nuong appears in 1 shot only ({my_n[0]}): no separate sheet required")

    # --- method tally
    tally = defaultdict(int)
    for s in shots:
        tally[s["method"]] += 1
    notes.append("methods: " + ", ".join(f"{k}={tally[k]}" for k in sorted(tally)))
    notes.append(f"shots: {len(shots)}; per exchange: " + ", ".join(f"{k}={len(v)}" for k, v in by_ex.items()))

    for n in notes:
        print("  " + n)
    if errors:
        print(f"\nLINT FAILED ({len(errors)} problems)")
        for e in errors:
            print("  - " + e)
        return 1
    print(f"\nLINT PASSED: {len(shots)} shots, {total:.2f} s, {len(takes)} veo takes, "
          f"{len(caps)} captions, max dur {max(s['dur'] for s in shots):.2f} s")
    return 0


if __name__ == "__main__":
    sys.exit(main())
