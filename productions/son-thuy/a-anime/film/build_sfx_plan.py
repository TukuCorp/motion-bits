# -*- coding: utf-8 -*-
"""Rebuild audio/sfx_plan.json for the locked brief-4 EDL (real windows for all 9 takes, t07 retake t07b).
Offsets are frames from the cut's first timeline frame, retimed to actual events/contact frames on strips."""
import json
from pathlib import Path

FILM = Path(__file__).resolve().parent
old = json.loads((FILM / "audio" / "sfx_plan.json").read_text(encoding="utf-8-sig"))
meta = old["meta"]
meta["how_to_use"] = ("assemble.py reads this file in full-film mode: each cue is placed at program_frame = "
                      "start(cut) + offset_frames, trimmed to duration_s, delayed, gained and mixed under the score, "
                      "then loudnorm I=-14 TP=-1.5, limiter. Cues whose cut is absent from a preview are skipped. "
                      "Offsets retimed to actual beat/contact frames from the 3/6 fps strips (see takes.md).")
meta["score_gain_db"] = -4.0
meta["takes_audio"] = ("Not used: every Veo take is muted in assemble.py; all sound comes from the selected score "
                       "candA-Amber-Dusk (audio/score.wav) and this licensed SFX pack.")

P = "pack:"
cues = []


def cue(cid, off, file, gain, dur, role, source_in=0.0, fade=0):
    d = {"id": "", "cut": cid, "offset_frames": off, "file": P + file,
         "gain_db": gain, "source_in_s": source_in, "duration_s": dur, "role": role}
    if fade:
        d["fade_out_ms"] = fade
    cues.append(d)


# t01 opening
cue("c01", 2, "gong.wav", -6.0, 2.6, "opening bronze gong under caption 1", fade=1200)
cue("c01", 6, "whoosh.wav", -4.0, 1.4, "warm wind over the causeway", fade=500)
cue("c01", 14, "coins.wav", -8.0, 0.8, "amber ornaments shimmer on the palanquin", fade=300)
cue("c02", 2, "coins.wav", -5.0, 1.1, "palanquin bells as Mỵ Nương turns", fade=400)
cue("c02", 8, "whoosh.wav", -6.0, 1.0, "silk curtain lifts", fade=350)
cue("c03", 6, "stomp.wav", -5.0, 0.5, "Sơn Tinh's stride toward the dais")
cue("c03", 14, "whoosh.wav", -3.0, 1.9, "Thủy Tinh's swell curling up at right", source_in=0.2, fade=500)
cue("c03", 34, "coins.wav", -9.0, 1.6, "water swirl and ribbons sparkling", fade=700)

# t02b retake
cue("c04", 0, "whoosh.wav", -2.0, 1.1, "Thủy Tinh whips the coiled water ribbon up", fade=200)
cue("c04", 8, "stomp.wav", -4.0, 0.5, "Sơn Tinh plants his feet, staff braced")
cue("c04", 20, "hit.wav", -3.0, 0.8, "CONTACT: bodies lock into a grapple", fade=250)
cue("c05", 4, "chain.wav", -6.0, 1.1, "wet arm-lock struggle", source_in=0.2, fade=200)
cue("c05", 28, "whoosh.wav", -3.0, 1.2, "Sơn Tinh twists his hips and heaves", source_in=0.2, fade=300)
cue("c05", 34, "stomp.wav", -2.0, 0.5, "Sơn Tinh's bare feet drive as Thủy Tinh lifts off")
cue("c06", 2, "whoosh.wav", -1.0, 1.1, "Thủy Tinh hurled up and over", fade=200)
cue("c06", 21, "boom.wav", 0.0, 1.6, "CONTACT: Thủy Tinh's back slams into the flooded causeway", fade=700)
cue("c06", 23, "whoosh.wav", -2.0, 1.4, "white sheet of splash spreading", fade=500)
cue("c06", 34, "coins.wav", -9.0, 1.0, "flood settles around Thủy Tinh", fade=400)
cue("c06", 46, "chain.wav", -4.0, 0.9, "Thủy Tinh pushes up in the foam", source_in=0.2, fade=250)

# t03 camtest (c07 0-50, c08 50-106, c09 144-180)
cue("c07", 2, "whoosh.wav", -2.0, 1.6, "barrel swell rearing under the storm front", fade=400)
cue("c07", 12, "riser.wav", -4.0, 2.6, "barrel wave build", source_in=2.2, fade=300)
cue("c07", 4, "stomp.wav", -4.0, 0.5, "Sơn Tinh footfall kicking a karst cube")
cue("c07", 16, "stomp.wav", -5.0, 0.5, "second footfall, first cube")
cue("c07", 28, "whoosh.wav", -4.0, 1.2, "leap across the rising cubes", fade=250)
cue("c08", 2, "stomp.wav", -4.0, 0.5, "foot plants on the next cube")
cue("c08", 12, "stomp.wav", -5.0, 0.5, "last stride up the rock staircase")
cue("c08", 22, "hit.wav", -1.0, 1.0, "CONTACT: mid-air clash with Thủy Tinh in the barrel crest", fade=250)
cue("c08", 32, "chain.wav", -3.0, 1.1, "wrestle on the inner wave wall", source_in=0.2, fade=250)
cue("c08", 34, "whoosh.wav", -2.0, 1.3, "hollow barrel roar", fade=400)
cue("c09", 0, "whoosh.wav", -3.0, 1.5, "wave hollow settles after the burst", source_in=0.5, fade=500)
cue("c09", 6, "stomp.wav", -5.0, 0.5, "Thủy Tinh plants a foot on the water")
cue("c09", 12, "riser.wav", -6.0, 1.4, "Sơn Tinh recovers on the rock", source_in=3.8, fade=300)
cue("c09", 18, "thunder.wav", -5.0, 1.4, "lightning forks over the barrel", source_in=0.2, fade=500)

# t04 pilot
cue("c10", 4, "whoosh.wav", -3.0, 1.6, "rocks tumbling under Sơn Tinh's sprint", fade=400)
cue("c10", 16, "stomp.wav", -6.0, 0.5, "foot pushing a rock down")
cue("c10", 30, "stomp.wav", -6.0, 0.5, "next rock footfall")
cue("c10", 44, "whoosh.wav", -3.0, 1.0, "staff starts its downswing", fade=200)
cue("c11", 4, "whoosh.wav", -3.0, 1.5, "ring of water coils around Thủy Tinh", fade=400)
cue("c11", 22, "stomp.wav", -5.0, 0.5, "Sơn Tinh lands low on a rock")
cue("c11", 30, "whoosh.wav", -2.0, 1.3, "staff swing caught by the water rope", fade=300)
cue("c11", 42, "chain.wav", -3.0, 0.9, "water rope bursts into spray", source_in=0.2, fade=250)
cue("c12", 4, "whoosh.wav", -3.0, 1.8, "Thủy Tinh spins inside the curling water ring", fade=400)
cue("c12", 16, "stomp.wav", -5.0, 0.5, "Sơn Tinh braces on the rock")
cue("c12", 40, "chain.wav", -3.0, 0.7, "staff meets the water whip", source_in=0.2, fade=200)
cue("c12", 42, "hit.wav", -2.0, 0.8, "CONTACT: spray burst between them", fade=300)

# t05 The Raising (c13 0-34, c14 34-108, c15 108-192) - v3 rebalanced
cue("c13", 2, "clap.wav", -2.0, 0.4, "Thủy Tinh's arms sweep down from the serpent head")
cue("c13", 4, "thunder.wav", -2.0, 1.2, "thunder crack as the serpent rears", fade=500)
cue("c13", 10, "horn.wav", -3.0, 1.0, "water-serpent neck arches overhead", fade=400)
cue("c13", 12, "whoosh.wav", -3.0, 0.7, "Thủy Tinh leaps down from the serpent head", fade=200)
cue("c14", 4, "hit.wav", -1.0, 0.9, "CONTACT: Thủy Tinh lands and the grapple locks", fade=200)
cue("c14", 12, "chain.wav", -4.0, 1.0, "wet grapple on the ridge", source_in=0.2, fade=250)
cue("c14", 46, "whoosh.wav", -2.0, 1.4, "Sơn Tinh twists and flings Thủy Tinh off the edge", fade=300)
cue("c14", 60, "boom.wav", -2.0, 1.2, "Thủy Tinh drops toward the flood right", fade=500)
cue("c15", 4, "boom.wav", -1.0, 1.6, "CONTACT: white splash erupts where Thủy Tinh hits the flood", fade=600)
cue("c15", 8, "stomp.wav", -3.0, 0.5, "Sơn Tinh braced on the new ridge")
cue("c15", 8, "whoosh.wav", -2.0, 1.8, "tall white spout rises at right", fade=600)
cue("c15", 14, "boom.wav", -4.0, 1.6, "one more karst tier thrusts up", fade=500)
cue("c15", 18, "whoosh.wav", -4.0, 1.7, "soil pouring off the rising rock", fade=500)
cue("c15", 24, "stomp.wav", -5.0, 0.5, "crest bronze drum beat 1")
cue("c15", 40, "stomp.wav", -5.0, 0.5, "crest bronze drum beat 2")
cue("c15", 56, "stomp.wav", -6.0, 0.5, "crest bronze drum beat 3")
cue("c15", 64, "whoosh.wav", -4.0, 1.2, "Sơn Tinh raises his staff toward the sea", fade=400)

# t06 The Split Stone (c16 0-35, c17 43-107, c18 107-191) - retimed
cue("c16", 2, "thunder.wav", -5.0, 2.0, "lightning across the rain", source_in=0.2, fade=700)
cue("c16", 8, "chain.wav", -3.0, 0.9, "split cliff cracks open with ochre light", source_in=0.3, fade=250)
cue("c16", 18, "whoosh.wav", -2.0, 0.9, "Sơn Tinh bursts out of the cliff", fade=200)
cue("c16", 32, "hit.wav", -1.0, 0.8, "CONTACT: staff swing meets Thủy Tinh's guard", fade=250)
cue("c17", 2, "hit.wav", -2.0, 0.8, "arm lock and staff cross in close grapple", fade=200)
cue("c17", 8, "chain.wav", -3.0, 1.0, "Sơn Tinh traps Thủy Tinh's arm", source_in=0.2, fade=200)
cue("c17", 16, "whoosh.wav", -2.0, 1.1, "Sơn Tinh lifts and flips Thủy Tinh overhead", fade=250)
cue("c17", 37, "boom.wav", 0.0, 1.5, "CONTACT: Thủy Tinh slammed down into the flooded causeway", fade=500)
cue("c17", 41, "whoosh.wav", -1.0, 1.6, "tall white splash with kicking legs", fade=500)
cue("c17", 46, "plate.wav", -4.0, 1.1, "water sheets breaking around the impact", fade=350)
cue("c18", 2, "whoosh.wav", -3.0, 1.4, "splash collapsing", source_in=0.5, fade=500)
cue("c18", 12, "boom.wav", -4.0, 1.2, "Thủy Tinh sinks back into the flood", fade=450)
cue("c18", 24, "chain.wav", -4.0, 1.0, "Thủy Tinh pushes up from the water", source_in=0.2, fade=250)
cue("c18", 36, "stomp.wav", -4.0, 0.5, "Thủy Tinh comes up onto one knee")
cue("c18", 44, "stomp.wav", -5.0, 0.5, "Sơn Tinh plants his staff, standing tall")
cue("c18", 58, "whoosh.wav", -6.0, 1.4, "heavy rain across the causeway", fade=600)

# t07 The Open Palm - RETake t07b (c19 0-31, c20 31-115, c21 115-191) - retimed
cue("c19", 0, "suckback.wav", -2.0, 1.2, "pale water ring swirling up the staff", source_in=0.4, fade=200)
cue("c19", 6, "chain.wav", -3.0, 0.9, "staff wrenched between them", source_in=0.2, fade=200)
cue("c19", 22, "whoosh.wav", -3.0, 1.0, "Sơn Tinh lets go and draws back his open palm", fade=250)
cue("c20", 2, "hit.wav", 2.0, 1.4, "CONTACT: open right palm into Thủy Tinh's chest", fade=300)
cue("c20", 3, "boom.wav", -1.0, 1.4, "sub thump under the palm strike", fade=400)
cue("c20", 5, "stomp.wav", -3.0, 0.5, "hard body smack accent")
cue("c20", 34, "plate.wav", -6.0, 0.8, "small white star glow pops at the contact", fade=250)
cue("c20", 38, "whoosh.wav", -2.0, 1.6, "swirling ring of water whips around them", fade=400)
cue("c20", 46, "chain.wav", -2.0, 1.0, "Thủy Tinh spun backward through the water ring", source_in=0.2, fade=250)
cue("c20", 60, "whoosh.wav", -2.0, 1.4, "Thủy Tinh thrown out onto the flood", fade=300)
cue("c21", 2, "boom.wav", -3.0, 1.3, "Thủy Tinh hits the flood skidding", fade=400)
cue("c21", 4, "whoosh.wav", -1.0, 2.0, "long skid ploughing twin furrows of spray", source_in=0.2, fade=400)
cue("c21", 22, "whoosh.wav", -4.0, 1.8, "spray settling as he slows", fade=700)
cue("c21", 26, "whoosh.wav", -3.0, 1.1, "Sơn Tinh turns and raises his open right palm", fade=300)
cue("c21", 40, "stomp.wav", -6.0, 0.5, "Thủy Tinh's heels carve into the water")
cue("c21", 54, "whoosh.wav", -5.0, 1.4, "rain whipping across the gap", fade=500)

# t08 The Summit (c22 0-42, c23 42-108, c24 108-192) - retimed
cue("c22", 2, "riser.wav", -2.0, 2.2, "the sea stands up into a colossal wave", fade=400)
cue("c22", 6, "horn.wav", -4.0, 2.2, "thuồng luồng crest rises above Tản Viên", fade=600)
cue("c22", 12, "thunder.wav", -3.0, 1.8, "lightning inside the wave hollow", fade=500)
cue("c22", 24, "gong.wav", -4.0, 1.7, "colossal bronze gong under the crest", fade=500)
cue("c22", 28, "whoosh.wav", -3.0, 1.1, "Thủy Tinh leaps off the lip, Sơn Tinh springs", fade=200)
cue("c23", 4, "suckback.wav", -3.0, 1.0, "rush through the air with speed lines", source_in=0.2, fade=200)
cue("c23", 26, "hit.wav", -1.0, 1.0, "CONTACT: staff meets crossed forearms mid-air", fade=200)
cue("c23", 30, "chain.wav", -3.0, 1.0, "spray bursting at the mid-air clash", source_in=0.2, fade=250)
cue("c23", 34, "whoosh.wav", -2.0, 1.3, "both fighters thrown apart in a spin", fade=300)
cue("c23", 54, "stomp.wav", -4.0, 0.5, "Sơn Tinh drops onto a rising slab")
cue("c23", 58, "whoosh.wav", -3.0, 1.0, "Thủy Tinh plunges onto the wave face", fade=350)
cue("c24", 2, "boom.wav", -3.0, 1.6, "summit lifts one more tier under Sơn Tinh", fade=400)
cue("c24", 10, "stomp.wav", -5.0, 0.5, "Sơn Tinh runs up the last slab")
cue("c24", 32, "boom.wav", 0.0, 1.6, "CONTACT: staff rams into the falling crest", fade=300)
cue("c24", 34, "hit.wav", 2.0, 1.5, "biggest hit of the film: white-out flash", fade=300)
cue("c24", 34, "gong.wav", -1.0, 3.2, "bronze gong ringing through the white-out", fade=1200)
cue("c24", 36, "plate.wav", -3.0, 1.2, "wave splitting into two glass curtains", fade=300)
cue("c24", 54, "whoosh.wav", -1.0, 1.8, "two water curtains pouring apart", fade=600)
cue("c24", 64, "thunder.wav", -4.0, 2.0, "clouds tearing open, sheets of water dropping", source_in=0.2, fade=800)

# t09 The Waters Return (c25 0-48, c26 48-108, c27 108-192) - retimed
cue("c25", 2, "thunder.wav", -6.0, 2.6, "storm receding as the flood drains", source_in=0.2, fade=900)
cue("c25", 4, "whoosh.wav", -4.0, 1.8, "water cascading down the stepped terraces", fade=500)
cue("c25", 10, "thunder.wav", -8.0, 1.5, "rain sheets sweep across the terraces", source_in=0.6, fade=600)
cue("c25", 18, "suckback.wav", -6.0, 1.5, "teal swirl closing around Thủy Tinh", source_in=0.3, fade=400)
cue("c25", 28, "drone.wav", -9.0, 1.4, "low teal drone as he sinks", fade=500)
cue("c26", 2, "whoosh.wav", -5.0, 1.5, "rain thinning to silver streaks", source_in=0.6, fade=500)
cue("c26", 12, "gong.wav", -9.0, 2.2, "amber theme returns with a soft bronze gong", fade=700)
cue("c26", 20, "whoosh.wav", -4.0, 1.2, "close bamboo fence post slides past", source_in=0.4, fade=400)
cue("c26", 26, "drone.wav", -11.0, 1.8, "teal swell gathering on the horizon", source_in=0.5, fade=600)
cue("c26", 36, "coins.wav", -11.0, 1.2, "calm pools glinting amber", fade=500)
cue("c27", 2, "gong.wav", -8.0, 1.9, "final bronze gong over the rebuilt delta", fade=900)
cue("c27", 10, "stomp.wav", -7.0, 0.5, "distant village bronze drum beat 1")
cue("c27", 24, "stomp.wav", -8.0, 0.5, "village drum answer")
cue("c27", 36, "stomp.wav", -8.0, 0.5, "village drum beat 3")
cue("c27", 18, "whoosh.wav", -9.0, 1.2, "lone far swell and water ribbon", source_in=0.8, fade=500)
cue("c27", 4, "drone.wav", -10.0, 1.8, "uneasy low teal drone under the ending", fade=1200)
cue("c27", 30, "suckback.wav", -7.0, 0.7, "the yearly return rising on the far swell", source_in=0.3, fade=300)

by_cut = {}
for c in cues:
    by_cut[c["cut"]] = by_cut.get(c["cut"], 0) + 1
    c["id"] = f"{c['cut']}-{by_cut[c['cut']]:02d}"

out = {"meta": meta, "score_gain_db": -4.0, "cues": cues}
(FILM / "audio" / "sfx_plan.json").write_text(json.dumps(out, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
print(f"wrote {len(cues)} cues across {len(by_cut)} cuts")
