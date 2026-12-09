"""Scratch generator for edl-v5a/b/c.json (brief v5edl). Not shipped."""
import json, os

SB = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", ".."))
SLOTS = [("b01",4),("b02",5),("b03",4),("b04",4),("b05",4),("b06",4),("b07",4),
         ("b08",4),("b09a",4),("b09b",4),("b09c",4),("b10",6),("b11",4),("b12",5)]
V5 = "runs/ink/shots/%s.v5.mp4"
FLOW = "runs/ink/flow/%s.mp4"

def e(beat, src, tin, tl, speed, trans="cut", tdur=0.0, sub=True):
    span = round(tl * speed, 3)
    return {"beat": beat, "src": src, "in": tin, "out": round(tin + span, 3),
            "speed": speed, "transition": trans, "transition_dur": tdur,
            "subtitle": sub, "_tl": tl}

def E(entries):
    out = []
    for x in entries:
        tl = x.pop("_tl"); out.append(x)
    return out

# ---------- v5a restrained ink: one full-span entry per beat ----------
a = []
trans_a = {"b02": ("fade_black",0.3), "b03": ("ink_bleed",0.6), "b05": ("ink_bleed",0.6),
           "b10": ("fade_black",0.4), "b09a": ("ink_bleed",0.6), "b12": ("ink_bleed",0.7)}
for bid, dur in SLOTS:
    tr, td = trans_a.get(bid, ("cut",0.0))
    a.append(e(bid, V5 % bid, 0.0, dur, 1.0, tr, td, True))

# ---------- v5b action-forward ----------
b = [
 # b01: draw-back (f01t2 clean) -> v5 thrust sped -> f02 settled end pose only (smear 1.3-2.9s avoided)
 e("b01", FLOW % "f01t2_t2", 0.0, 1.5, 1.3, "cut", 0.0, False),
 e("b01", V5 % "b01", 0.9, 1.7, 1.3, "cut", 0.0, False),
 e("b01", FLOW % "f02_t1", 3.104, 0.8, 1.02, "cut", 0.0, False),
 # b02 breath
 e("b02", V5 % "b02", 0.0, 5.0, 1.0, "fade_black", 0.3, True),
 # b03 drawn v5, clean
 e("b03", V5 % "b03", 0.0, 4.0, 1.0, "cut", 0.0, False),
 # b04 bell/shatter at natural speed
 e("b04", V5 % "b04", 0.0, 4.0, 1.0, "cut", 0.0, True),
 # b05 fall: three Flow chain links sped 1.5x, hard cuts on each link
 e("b05", FLOW % "f12t2_t2", 0.0, 1.3, 1.5, "cut", 0.0, False),
 e("b05", FLOW % "f13_t1", 0.0, 1.3, 1.5, "cut", 0.0, False),
 e("b05", FLOW % "f14_t1", 0.0, 1.4, 1.5, "cut", 0.0, False),
 # b06 awe hold
 e("b06", V5 % "b06", 0.0, 4.0, 1.0, "cut", 0.0, True),
 # b07 chain: f19 whip -> f20 snap -> v5 settle hold
 e("b07", FLOW % "f19_t1", 0.0, 1.0, 1.8, "cut", 0.0, False),
 e("b07", FLOW % "f20_t1", 0.0, 1.0, 1.8, "cut", 0.0, False),
 e("b07", V5 % "b07", 2.2, 2.0, 0.9, "cut", 0.0, False),
 # b08 wonder breath
 e("b08", V5 % "b08", 0.0, 4.0, 1.0, "cut", 0.0, True),
 # b09a leap sped -> f24 axe swing full span
 e("b09a", V5 % "b09a", 0.0, 1.0, 1.6, "cut", 0.0, False),
 e("b09a", FLOW % "f24_t1", 0.0, 3.0, 1.0, "cut", 0.0, False),
 # b09b f26 mountain rise -> v5 clash hold
 e("b09b", FLOW % "f26_t1", 0.0, 2.0, 1.2, "cut", 0.0, False),
 e("b09b", V5 % "b09b", 1.0, 2.0, 1.0, "cut", 0.0, False),
 # b09c f27 wing up-beat after smear (2.2s+) -> v5 lineup
 e("b09c", FLOW % "f27_t1", 2.2, 1.0, 1.72, "cut", 0.0, False),
 e("b09c", V5 % "b09c", 0.0, 3.0, 1.0, "cut", 0.0, False),
 # b10 seal at natural speed over its 6s slot
 e("b10", V5 % "b10", 0.0, 6.0, 1.0, "fade_black", 0.4, True),
 # b11 f30 blink fast -> tear hold
 e("b11", FLOW % "f30_t1", 0.0, 1.0, 2.0, "cut", 0.0, False),
 e("b11", V5 % "b11", 0.5, 3.0, 1.0, "cut", 0.0, True),
 # b12 title boom cut
 e("b12", V5 % "b12", 0.0, 5.0, 1.0, "cut", 0.0, False),
]

# ---------- v5c emotional/character: slowed holds, long ink bleeds ----------
c = [
 e("b01", V5 % "b01", 0.0, 4.0, 0.9, "cut", 0.0, True),                    # dread held (span 3.6)
 e("b02", V5 % "b02", 0.0, 5.0, 0.8, "ink_bleed", 0.7, True),             # tale slowed, bleed in
 e("b03", V5 % "b03", 0.0, 2.0, 0.8, "ink_bleed", 0.8, True),             # rise slow...
 e("b03", V5 % "b03", 1.6, 2.0, 1.2, "cut", 0.0, True),                   # ...point lands
 e("b04", V5 % "b04", 0.0, 2.5, 0.8, "cut", 0.0, True),                   # grief hold
 e("b04", V5 % "b04", 2.0, 1.5, 1.0, "cut", 0.0, True),
 e("b05", V5 % "b05", 0.0, 4.0, 0.85, "ink_bleed", 0.7, True),            # fall slowed (span 3.4)
 e("b06", V5 % "b06", 0.0, 2.0, 0.8, "cut", 0.0, True),
 e("b06", V5 % "b06", 1.6, 2.0, 1.2, "cut", 0.0, True),
 e("b07", V5 % "b07", 0.0, 4.0, 0.9, "cut", 0.0, True),                   # danger slowed (span 3.6)
 e("b08", V5 % "b08", 0.0, 3.0, 0.8, "ink_bleed", 0.8, True),             # wonder hold, bleed in
 e("b08", V5 % "b08", 2.4, 1.0, 1.0, "cut", 0.0, True),
 e("b09a", V5 % "b09a", 0.0, 4.0, 0.85, "cut", 0.0, True),                # fury slowed (span 3.4)
 e("b09b", FLOW % "f26_t1", 0.0, 2.4, 0.8, "cut", 0.0, True),             # mountain rises slow
 e("b09b", V5 % "b09b", 0.8, 1.6, 0.8, "cut", 0.0, True),
 e("b09c", V5 % "b09c", 0.0, 4.0, 0.8, "cut", 0.0, True),                 # lineup held (span 3.2)
 e("b10", V5 % "b10", 0.0, 4.0, 0.8, "fade_black", 0.4, True),            # seal slow push
 e("b10", V5 % "b10", 3.2, 2.0, 0.8, "cut", 0.0, True),                   # eye-open hold
 e("b11", FLOW % "f30_t1", 0.0, 2.0, 0.8, "ink_bleed", 0.8, True),        # blink slowed
 e("b11", V5 % "b11", 0.4, 2.0, 0.8, "cut", 0.0, True),                   # tear/reflection hold
 e("b12", V5 % "b12", 0.0, 4.0, 0.8, "ink_bleed", 0.8, False),            # title bg held
 e("b12", V5 % "b12", 1.6, 1.0, 0.8, "cut", 0.0, False),
]

VERSIONS = {
 "v5a": ("a", "Restrained ink: one full-span v5 shot per beat at natural speed, mood-shared ink-bleed morphs (b02->b03, b04->b05, b08->b09a, b11->b12 per PHASE-04), fade_black only on the score silences, subtitles as v4. The reference edit: bursts of subject motion inside unhurried slots.", a),
 "v5b": ("b", "Action-forward: hard cuts on hits, action beats split into sped takes (b05 fall = f12t2+f13+f14 chain at 1.5x; b07 = f19 whip + f20 snap + v5 settle; b09a = sped leap into f24 axe swing; b09b = f26 mountain rise), Flow spans trimmed to the clean parts (f02 tail pose only, f27 post-smear up-beat), subtitles off during bursts. Breath beats b02/b04/b06/b08/b10 kept natural so the hits land.", b),
 "v5c": ("c", "Emotional/character: character beats slowed to 0.8-0.9x and held (b02 tale, b03 rise-then-point, b04 grief, b08 wonder, b11 blink f30 slowed + tear hold), long 0.7-0.8s ink bleeds on mood joins, subtitles as v4. Action beats still read but at lowered speed so faces/poses carry.", c),
}

slotmap = dict(SLOTS)
for ver, (suf, notes, entries) in VERSIONS.items():
    shots = E([dict(x) for x in entries])
    # validate group sums (timeline dur = (out-in)/speed)
    tot = 0.0; groups = {}
    for s in shots:
        d = round((s["out"] - s["in"]) / s["speed"], 3)
        groups[s["beat"]] = groups.get(s["beat"], 0.0) + d; tot += d
    for bid, dur in SLOTS:
        assert abs(groups.get(bid,0) - dur) < 0.02, (ver, bid, groups.get(bid))
    assert abs(tot - 60.0) < 0.05, (ver, tot)
    edl = {"version": ver, "notes": notes, "music_cue": "assets/score-ink.wav full track, unchanged (beat slot times from beats.json preserved)",
           "shots": shots}
    p = os.path.join(SB, "runs/ink", "edl-%s.json" % ver)
    with open(p, "w", encoding="utf-8") as f:
        json.dump(edl, f, ensure_ascii=False, indent=2)
    print(ver, "shots", len(shots), "total", round(tot,3), "->", p)
print("OK")
