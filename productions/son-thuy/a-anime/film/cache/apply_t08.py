# -*- coding: utf-8 -*-
"""Apply t08 to takes.json / edl.json after opening 3/6 fps strips."""
import json
from pathlib import Path

FILM = Path(__file__).resolve().parent.parent
takes = json.loads((FILM / "takes.json").read_text(encoding="utf-8"))
edl = json.loads((FILM / "edl.json").read_text(encoding="utf-8"))
T = {t["id"]: t for t in takes["takes"]}
t = T["t08"]
t["status"] = "generated_kept"
t["usable_windows_frames"] = [[0, 192]]
t["usable_range_frames"] = [0, 192]
t["planned_usable_seconds"] = 8.0
t["verdict"] = ("Generated 18:14 ICT, price 10, 1280x720 24 fps 8.0 s (first dry-run at 18:09 hit an old "
                "project tab and rejected nothing; second dry-run 18:11 price 10). 3 fps + 6 fps strips opened. "
                "Clean whole take src 0-192 (0-8.0 s). Actually: 0-1.0 s extreme wide valley view, Sơn Tinh tiny "
                "on the summit ledge left, Thủy Tinh lower right on the wave spur with arms raised, colossal wave "
                "filling the right; 1.17-1.67 s both spring (Sơn Tinh up off summit, Thủy Tinh off the wave lip); "
                "1.83-3.17 s they fly at each other with white diagonal speed lines, collide mid-air and lock staff "
                "against forearms; 3.33-4.0 s thrown apart, Sơn Tinh lands on summit left, Thủy Tinh drops to the "
                "wave face; 4.17-5.5 s Sơn Tinh braces on the summit while Thủy Tinh climbs the wave; 5.67-6.9 s "
                "Sơn Tinh rams his staff into the falling crest in a huge white radial flash (intended white-out) "
                "with both figures silhouetted; 7.0-7.83 s the wave splits into two glassy curtains around the "
                "lifted peak with Sơn Tinh on the peak and Thủy Tinh small lower right. Defect/notes: white speed "
                "lines during the mid-air flight and a large star flash 6.0-6.8 s (kept as the film's biggest hit, "
                "matches white-out brief); no doubling/costume swap. Camera: wide low valley -> rises under the "
                "leap -> high beneath the splitting crest (move works). Kept, no retake.")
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

setcut("c22", 0, 42,
       framing="extreme wide from the flooded valley floor, depth staged: spray and leaning bamboo fence near foreground, Thủy Tinh teal-black at lower-right wave spur, Sơn Tinh ochre tiny and deep on the left summit, colossal wave filling right",
       content="Extreme wide from the flooded valley: Thủy Tinh (teal-black, lower-right) throws his arms up on the wave spur; the sea rears behind him on the right into a colossal thuồng luồng wave curling left toward Tản Viên, fish shoals up its glassy face and lightning in its hollow; on the far-left summit ledge Sơn Tinh (ochre, tiny and deep) raises his staff; Thủy Tinh sprints up the wave face and leaps off the lip while Sơn Tinh springs off the summit ledge toward him. Map: summit left, wave and Thủy Tinh right, wave curls right-to-left.")
setcut("c23", 42, 108,
       framing="punch-in on the mid-air collision, depth staged: Sơn Tinh ochre airborne left, Thủy Tinh teal-black airborne right, wave face and summit deep below",
       content="They fly at each other across the sky with white diagonal speed lines; Sơn Tinh's staff meets Thủy Tinh's crossed water-wrapped forearms mid-air and the impact bursts into spray; both are thrown apart in a spin, Thủy Tinh plunging down onto the wave face on the right while Sơn Tinh drops back onto a rising slab of the summit on the left; the summit begins to lift beneath him.")
setcut("c24", 108, 192,
       framing="high beneath the splitting wave crest, depth staged: lifted karst summit with Sơn Tinh ochre midground centre-left, colossal wave splitting into two glassy curtains around the peak, Thủy Tinh teal-black small deep lower right on the receding wave face",
       content="The summit lifts one more tier under Sơn Tinh as Thủy Tinh rides the whole wave down at him; Sơn Tinh runs up the last slab, leaps and rams his staff into the falling crest: a huge white radial flash fills the air (biggest hit, 6.0-6.8 s), the wave splits around the lifted peak into two glassy curtains of water peeling apart, and sheets of spray pour down; Sơn Tinh stands on the peak, Thủy Tinh small and deep riding the falling wave lower right.")
edl["meta"]["planned_duration_frames"] = sum(c["duration_frames"] for c in edl["cuts"])
edl["meta"]["planned_duration_s"] = round(edl["meta"]["planned_duration_frames"] / 24, 3)
(FILM / "edl.json").write_text(json.dumps(edl, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
print("t08 applied; total frames", edl["meta"]["planned_duration_frames"], edl["meta"]["planned_duration_s"])
