# -*- coding: utf-8 -*-
"""Apply t05 to takes.json / edl.json after opening 3 fps + 6 fps strips."""
import json
from pathlib import Path

FILM = Path(__file__).resolve().parent.parent
takes = json.loads((FILM / "takes.json").read_text(encoding="utf-8"))
edl = json.loads((FILM / "edl.json").read_text(encoding="utf-8"))
T = {t["id"]: t for t in takes["takes"]}
t = T["t05"]
t["status"] = "generated_kept"
t["usable_windows_frames"] = [[0, 187]]
t["usable_range_frames"] = [0, 187]
t["planned_usable_seconds"] = round(187 / 24, 3)
t["verdict"] = ("Generated 17:51 ICT, price 10, 1280x720 24 fps 8.0 s. Clean window src 0-187 "
                "(0-7.79 s), 3 fps + 6 fps strips opened. Action as delivered: Sơn Tinh large near-left on the "
                "ridge with staff and raised hand; the colossal serpent rears on the right; Thủy Tinh leaps down "
                "from the serpent's neck (1.2-1.7 s) and lands facing Sơn Tinh; they grapple on the ridge "
                "(1.9-3.3 s) with the serpent neck arched overhead; Sơn Tinh flings Thủy Tinh off the right edge "
                "(3.3-4.1 s); Thủy Tinh plunges into the flood right (4.0-4.3 s), a tall white spout rises and "
                "collapses (5.5-6.6 s); Sơn Tinh stands on the new ridge with a few villagers and a bronze drum "
                "and raises his staff (7.0-7.8 s). Defects/notes: prompt asked a mid-air collision and hurl; "
                "actual is a ridge grapple + off-edge throw, still one coherent exchange. Camera moves from low "
                "OTS to a wider high pull-back on the ridge, less of a full 150-degree spiral. No merged bodies, "
                "no duplication, no costume swap. Kept, no retake.")
(FILM / "takes.json").write_text(json.dumps(takes, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")

C = {c["id"]: c for c in edl["cuts"]}

def setcut(cid, si, so, framing=None, content=None):
    c = C[cid]
    c["src_in_frame"], c["src_out_frame"] = si, so
    c["duration_frames"] = so - si
    c["duration_s"] = round((so - si) / 24, 3)
    if framing is not None:
        c["framing"] = framing
    if content is not None:
        c["content"] = content

setcut("c13", 0, 42,
       framing="low over-the-shoulder from behind Sơn Tinh, depth staged: Sơn Tinh ochre large near-left foreground, Thủy Tinh teal-black small deep right on the serpent's neck, broad flooded delta below",
       content="Storm teal rain: Sơn Tinh (ochre, large near-left foreground, staff in left hand, right hand raised) faces the colossal water-serpent rearing on the right; Thủy Tinh (teal-black, small and deep on the serpent's neck) leaps down from the serpent head toward Sơn Tinh and lands facing him on the ridge as the serpent's neck arches overhead and lightning forks behind. Map: ridge and Sơn Tinh left, serpent and sea right.")
setcut("c14", 42, 104,
       framing="punch-in on the ridge grapple, depth staged: Sơn Tinh ochre left, Thủy Tinh teal-black right, the serpent's arched neck and storm sea behind",
       content="Punch-in on the ridge: Thủy Tinh's water-wrapped forearm meets Sơn Tinh's raised staff and they lock in a close grapple, legs braced on the wet rock, pale water curling between them; Sơn Tinh twists his hips and flings Thủy Tinh over the cliff edge toward the right. Map: Sơn Tinh ochre left, Thủy Tinh teal-black right.")
setcut("c15", 104, 187,
       framing="wider high pull-back on the new ridge, depth staged: Sơn Tinh ochre near-left on the crest with a few villagers and bronze drum, flooded delta and white splash small deep right",
       content="Thủy Tinh plunges off the ridge into the flooded causeway on the right, throwing up a tall white spout that rises and collapses (5.5-6.6 s); Sơn Tinh stands braced on the new karst ridge in the left foreground as one more tier thrusts up with soil pouring off, a few tiny villagers beat a bronze drum on the crest, and he raises his staff toward the sea; the camera pulls back high over the ridge. Map: ridge left, flood right.")
edl["meta"]["planned_duration_frames"] = sum(c["duration_frames"] for c in edl["cuts"])
edl["meta"]["planned_duration_s"] = round(edl["meta"]["planned_duration_frames"] / 24, 3)
(FILM / "edl.json").write_text(json.dumps(edl, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
print("t05 applied; total frames", edl["meta"]["planned_duration_frames"], edl["meta"]["planned_duration_s"])
