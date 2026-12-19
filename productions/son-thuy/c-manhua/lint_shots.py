"""Lint shots.json for the c-manhua lane (productions/son-thuy/c-manhua).

Checks:
  - 22-32 shots, unique ids, contiguous starts from 0.0 with no gaps, total 75-90 s
  - required fields present and non-empty; method in {veo, sakuga, still, card}
  - action begins with wind-up / hit / aftermath
  - one screen_direction per exchange (no 180-degree flip inside an exchange)
  - at most 10 Veo takes; each take supplies 2-3 cuts and totals <= 8.0 s
  - no shot over 5.0 s except at most one hold (flagged "hold": true)
  - at most 3 captions; setup <= 12 s; fight >= 50 s; closing short
Usage: python -X utf8 lint_shots.py [shots.json]
Exit 0 = pass, 1 = errors printed.
"""
import json
import sys
from collections import Counter, defaultdict
from pathlib import Path

METHODS = {"veo", "sakuga", "still", "card"}
DIRECTIONS = {"L→R", "R→L"}
REQUIRED = ("id", "start", "dur", "framing", "camera", "action", "screen_direction",
            "characters", "start_frame", "end_frame", "method", "sfx", "music", "transition")
PHASES = ("wind-up", "hit", "aftermath")


def main():
    p = Path(sys.argv[1]) if len(sys.argv) > 1 else Path(__file__).resolve().parent / "shots.json"
    d = json.loads(p.read_text(encoding="utf-8"))
    shots = d.get("shots", [])
    exs = {e["id"]: e for e in d.get("exchanges", [])}
    err = []

    if not (22 <= len(shots) <= 32):
        err.append(f"shot count {len(shots)} outside 22..32")

    ids = [s.get("id") for s in shots]
    if len(set(ids)) != len(ids):
        err.append("duplicate shot ids: " + ", ".join(k for k, v in Counter(ids).items() if v > 1))

    total = round(sum(float(s.get("dur", 0)) for s in shots), 3)
    if not (75.0 <= total <= 90.0):
        err.append(f"total length {total} s outside 75..90")
    if abs(total - float(d.get("total_s", -1))) > 1e-6:
        err.append(f"total_s {d.get('total_s')} != sum of durations {total}")

    # contiguous timeline
    t = 0.0
    for s in shots:
        sid = s.get("id", "?")
        st = float(s.get("start", -1))
        if abs(st - t) > 1e-6:
            err.append(f"{sid}: start {st} != cumulative {round(t, 3)} (gap/overlap)")
        t = round(st + float(s.get("dur", 0)), 6)

    # fields and method
    for s in shots:
        sid = s.get("id", "?")
        for k in REQUIRED:
            v = s.get(k)
            if v is None or v == "" or v == []:
                err.append(f"{sid}: missing {k}")
        if s.get("method") not in METHODS:
            err.append(f"{sid}: bad method {s.get('method')!r}")
        if s.get("screen_direction") not in DIRECTIONS:
            err.append(f"{sid}: bad screen_direction {s.get('screen_direction')!r}")
        action = str(s.get("action", ""))
        if not any(action.startswith(ph + " ") for ph in PHASES):
            err.append(f"{sid}: action must begin with wind-up / hit / aftermath")
        if not isinstance(s.get("characters"), list):
            err.append(f"{sid}: characters must be a list")
        dur = float(s.get("dur", 0))
        if dur > 5.0 and not s.get("hold"):
            err.append(f"{sid}: dur {dur} > 5.0 without hold:true")
        if s.get("hold") and dur <= 5.0:
            err.append(f"{sid}: hold:true but dur {dur} <= 5.0")

    # one hold only
    holds = [s["id"] for s in shots if s.get("hold")]
    if len(holds) > 1:
        err.append(f"more than one hold shot: {holds}")

    # screen direction kept within an exchange; exchanges contiguous too
    ex_order = [s.get("exchange") for s in shots]
    seen_ex = []
    for e in ex_order:
        if e is None:
            err.append("shot without exchange")
            continue
        if not seen_ex or seen_ex[-1] != e:
            if e in seen_ex:
                err.append(f"exchange {e} is not contiguous")
            seen_ex.append(e)
    dirs = defaultdict(set)
    for s in shots:
        dirs[s.get("exchange")].add(s.get("screen_direction"))
    for e, ds in dirs.items():
        if len(ds) != 1:
            err.append(f"exchange {e}: screen_direction flips inside the exchange: {sorted(ds)}")
        meta = exs.get(e)
        if not meta:
            err.append(f"exchange {e} missing from exchanges list")
        elif meta.get("direction") not in ds:
            err.append(f"exchange {e}: shots {sorted(ds)} != declared {meta.get('direction')}")

    # durations by exchange: setup <= 12, fight >= 50, close <= 12
    ex_dur = defaultdict(float)
    for s in shots:
        ex_dur[s.get("exchange")] += float(s.get("dur", 0))
    if ex_dur.get("setup", 0) > 12.0 + 1e-6:
        err.append(f"setup {ex_dur.get('setup')} s > 12")
    fight = round(sum(v for k, v in ex_dur.items() if k and k.startswith("x")), 3)
    if fight < 50.0 - 1e-6:
        err.append(f"fight total {fight} s < 50")
    if ex_dur.get("close", 0) > 12.0 + 1e-6:
        err.append(f"closing {ex_dur.get('close')} s is not short (>12)")

    # veo takes
    takes = defaultdict(list)
    for s in shots:
        if s.get("method") == "veo":
            tk = s.get("take")
            if not tk:
                err.append(f"{s['id']}: veo shot missing take")
            else:
                takes[tk].append(s)
        elif s.get("take"):
            err.append(f"{s['id']}: non-veo shot has take {s.get('take')}")
    if len(takes) > 10:
        err.append(f"{len(takes)} veo takes > 10")
    for tk, rows in takes.items():
        td = round(sum(float(r["dur"]) for r in rows), 3)
        if not (2 <= len(rows) <= 3):
            err.append(f"take {tk}: {len(rows)} cuts (expected 2-3)")
        if td > 8.0 + 1e-6:
            err.append(f"take {tk}: {td} s of cuts > 8.0 s take length")
        declared = d.get("takes", {}).get(tk)
        if declared:
            if declared.get("shots") != [r["id"] for r in rows]:
                err.append(f"take {tk}: declared shots {declared.get('shots')} != {[r['id'] for r in rows]}")
            if abs(float(declared.get("footage_s", 0)) - td) > 1e-6:
                err.append(f"take {tk}: declared footage_s {declared.get('footage_s')} != {td}")

    # captions
    caps = [s["id"] for s in shots if s.get("caption")]
    declared_caps = d.get("captions", [])
    if len(caps) > 3:
        err.append(f"{len(caps)} captions > 3")
    if len(declared_caps) > 3:
        err.append(f"captions list has {len(declared_caps)} > 3")
    for c in declared_caps:
        shot = next((s for s in shots if s["id"] == c.get("shot")), None)
        if not shot or shot.get("caption") != c.get("vi"):
            err.append(f"caption mismatch for {c.get('shot')}")

    if err:
        print("LINT FAILED:")
        for e in err:
            print("  -", e)
        sys.exit(1)

    methods = Counter(s["method"] for s in shots)
    print(f"LINT PASS: {len(shots)} shots, total {total:.1f} s")
    print(f"  setup {ex_dur['setup']:.1f} s | fight {fight:.1f} s | closing {ex_dur['close']:.1f} s")
    print("  methods: " + ", ".join(f"{k} {methods.get(k, 0)}" for k in ("veo", "sakuga", "still", "card")))
    print(f"  veo takes: {len(takes)} | " + " ".join(f"{k}={sum(r['dur'] for r in v):g}s/{len(v)}cuts" for k, v in takes.items()))
    print("  exchanges: " + " ".join(f"{e}:{ex_dur[e]:g}s {sorted(dirs[e])[0]}" for e in seen_ex))
    print(f"  holds: {holds or 'none'} | captions: {len(caps)}")


if __name__ == "__main__":
    main()
