# -*- coding: utf-8 -*-
"""Iteration 2 fixes after watching final-strip.jpg v2 (check_final all green):
1) c03 amber silk cloud: tighter depth crop (punch 1.35 on right-hand swell) so the cloud edge sits at frame-left;
2) t09 c27 tail: cut at src 160 (6.67 s) removing the amber->green daylight morph at the end;
3) t02b c06: extend to src 156 (+20 f, clean frames 130-165 checked) — Thủy Tinh pushes up from the foam, Sơn Tinh stands over him;
4) t05 re-balanced to full 192 f (c13 0-34, c14 34-108, c15 108-192) putting the leap in c13 and the ridge grapple/hurl in c14.
Net total stays 1445 f = 60.208 s; captions re-timed inside c26/c27 bounds."""
import json
from pathlib import Path

FILM = Path(__file__).resolve().parent.parent
takes = json.loads((FILM / "takes.json").read_text(encoding="utf-8"))
edl = json.loads((FILM / "edl.json").read_text(encoding="utf-8"))
T = {t["id"]: t for t in takes["takes"]}

T["t02"]["usable_windows_frames"] = [[16, 40], [50, 156]]
T["t02"]["usable_range_frames"] = [16, 156]
T["t02"]["planned_usable_seconds"] = round((24 + 106) / 24, 3)
T["t02"]["verdict"] += " v3 fix: window B extended to src 156 (+20 f; frames 130-165 checked in cache/t02b-f130-165.png: clean, TT pushes up from foam)."

T["t05"]["usable_windows_frames"] = [[0, 192]]
T["t05"]["usable_range_frames"] = [0, 192]
T["t05"]["planned_usable_seconds"] = 8.0
T["t05"]["verdict"] += " v3 fix: full 192 f used, cuts rebalanced (c13 leap 0-34, c14 land/grapple/hurl 34-108, c15 aftermath 108-192)."

T["t09"]["usable_windows_frames"] = [[0, 160]]
T["t09"]["usable_range_frames"] = [0, 160]
T["t09"]["planned_usable_seconds"] = round((48 + 60 + 52) / 24, 3)
T["t09"]["verdict"] += " v3 fix: c27 cut ends at src 160 (6.67 s) to remove the amber->green daylight morph at the tail; ends on the warm amber delta."

(FILM / "takes.json").write_text(json.dumps(takes, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")

C = {c["id"]: c for c in edl["cuts"]}

def setcut(cid, si=None, so=None, **kw):
    c = C[cid]
    if si is not None:
        c["src_in_frame"], c["src_out_frame"] = si, so
        c["duration_frames"] = so - si
        c["duration_s"] = round((so - si) / 24, 3)
    for k, v in kw.items():
        c[k] = v

setcut("c03", punch_in=1.35, crop_focus=[0.62, 0.62],
       framing="medium wide, depth staged: tight crop on Thủy Tinh teal-black large right foreground rising inside the curling swell, Sơn Tinh ochre opened up on the left walking toward the dais",
       content="Thủy Tinh rises out of the flood on the right inside a tall curling swirl of water, leaning and splashing; Sơn Tinh in ochre walks ahead on the left toward the drum dais, staff on his shoulder; the palanquin with billowing amber silk sits at the top-left edge, Mỵ Nương no longer visible; storm bank right, amber dusk left.")
setcut("c06", 95, 156,
       content="Sơn Tinh hurls Thủy Tinh up and over; Thủy Tinh flips head-down through the air on the right and slams onto his back in the flooded causeway in a tall white splash; Sơn Tinh stands on the left while Thủy Tinh rolls in the foam, pushes up onto his knees and glares back as the white water spreads.")
setcut("c13", 0, 34,
       framing="low over-the-shoulder from behind Sơn Tinh, depth staged: Sơn Tinh ochre large near-left foreground, Thủy Tinh teal-black small deep right on the serpent's neck, broad flooded delta below",
       content="Storm teal rain: Sơn Tinh (ochre, large near-left foreground, staff in left hand, right hand raised) faces the colossal water-serpent rearing on the right; Thủy Tinh (teal-black, small and deep on the serpent's neck) leaps down from the serpent head toward Sơn Tinh through the rain as the serpent's neck arches overhead and lightning forks behind. Map: ridge and Sơn Tinh left, serpent and sea right.")
setcut("c14", 34, 108,
       framing="punch-in on the ridge grapple and off-edge throw, depth staged: Sơn Tinh ochre left, Thủy Tinh teal-black right, the serpent's arched neck and storm sea behind",
       content="Thủy Tinh lands facing Sơn Tinh on the ridge; they lock in a close grapple, legs braced on the wet rock, pale water curling between them; Sơn Tinh twists his hips and flings Thủy Tinh over the cliff edge toward the right, and Thủy Tinh drops out of frame into the flooded causeway below. Map: Sơn Tinh ochre left, Thủy Tinh teal-black right.")
setcut("c15", 108, 192,
       framing="wider high pull-back on the new ridge, depth staged: Sơn Tinh ochre near-left on the crest with a few villagers and bronze drum, flooded delta and white splash small deep right",
       content="A tall white spout rises and collapses on the flooded causeway at the right where Thủy Tinh fell; Sơn Tinh stands braced on the new karst ridge in the left foreground as one more tier thrusts up with soil pouring off, a few tiny villagers beat a bronze drum on the crest, and he raises his staff toward the sea; the camera pulls back high over the ridge. Map: ridge left, flood right.")
setcut("c27", 108, 160,
       content="High wide crane over the delta: the rebuilt ridge village with fresh thatch, new bamboo stakes and a timber dais glows warm on the left, a few tiny villagers gathered by the round bronze drum, stilt houses reflected in calm pools; the terraces step away across the frame under warm amber dusk; far out on the lone teal swell a tiny silhouette of Thủy Tinh walks toward the mountain again with a thin water ribbon trailing. Caption 3.")

caps = edl["meta"]["captions"]
caps[1]["start_frame"] = 1340
caps[1]["end_frame"] = 1404
caps[2]["start_frame"] = 1408
caps[2]["end_frame"] = 1438
edl["meta"]["planned_duration_frames"] = sum(c["duration_frames"] for c in edl["cuts"])
edl["meta"]["planned_duration_s"] = round(edl["meta"]["planned_duration_frames"] / 24, 3)
(FILM / "edl.json").write_text(json.dumps(edl, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
print("v3 fixes applied; total", edl["meta"]["planned_duration_frames"], edl["meta"]["planned_duration_s"])
