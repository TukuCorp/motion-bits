# -*- coding: utf-8 -*-
"""Apply t06 to takes.json / edl.json after opening 3 fps + 6 fps strips and 24 fps burst check."""
import json
from pathlib import Path

FILM = Path(__file__).resolve().parent.parent
takes = json.loads((FILM / "takes.json").read_text(encoding="utf-8"))
edl = json.loads((FILM / "edl.json").read_text(encoding="utf-8"))
T = {t["id"]: t for t in takes["takes"]}
t = T["t06"]
t["status"] = "generated_kept"
t["usable_windows_frames"] = [[0, 35], [43, 191]]
t["usable_range_frames"] = [0, 191]
t["planned_usable_seconds"] = round((35 + 148) / 24, 3)
t["verdict"] = ("Generated 17:57 ICT, price 10, 1280x720 24 fps 8.0 s. 3 fps + 6 fps strips plus 24 fps frames "
                "32-45 opened. Clean windows src 0-35 (0-1.458 s: Thủy Tinh large near-right foreground twists, "
                "Sơn Tinh bursts out of the split cliff on the left and lunges in, staff swinging) and src 43-191 "
                "(1.792-7.958 s: close grapple, Sơn Tinh lifts and flips Thủy Tinh overhead, slams him down into "
                "the flooded causeway 3.5-3.8 s in a tall splash with legs kicking up 4.0-4.8 s, Sơn Tinh stands "
                "over him and Thủy Tinh rises onto one knee from 5.0 s to a low standoff, camera low beside the "
                "water). Defect skipped: src 35-43 (1.458-1.792 s) radial white star-burst overlapping the contact "
                "(24 fps check cache/t06-f32-45.png shows frames 35-42 burst, 43+ clean). Kept, no retake; prompt "
                "not changed for t07-t09 (R7 check: t05/t06 both delivered one exchange; t06's star-burst is cut "
                "around at the cut boundary like t02b).")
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

setcut("c16", 0, 35,
       framing="low over-the-shoulder from behind Thủy Tinh, depth staged: Thủy Tinh teal-black large near-right foreground, Sơn Tinh ochre smaller midground left leaping out of the split cliff, drum dais centre deep",
       content="Storm rain: Thủy Tinh (teal-black, large near-right foreground, back to camera, water-coiled forearms raised) twists toward the split karst cliff with its glowing ochre seam on the left; Sơn Tinh (ochre, midground left) bursts out of the cliff in a leap, staff swinging overhead, and lunges in at Thủy Tinh; the bronze drum dais sits small in the centre distance. Map: cliff and Sơn Tinh left, storm wave and Thủy Tinh right.")
setcut("c17", 43, 107,
       framing="punch-in on the causeway grapple and overhead flip, depth staged: Sơn Tinh ochre left, Thủy Tinh teal-black right lifted and flipped above the flood",
       content="Punch-in after the contact burst: Sơn Tinh (ochre, left) locks Thủy Tinh (teal-black, right) in a close grapple, lifts and flips him upside down overhead with the staff across his shoulders, then slams him down into the flooded causeway; a tall white splash erupts around Thủy Tinh's kicking legs at 3.7-4.4 s; Sơn Tinh stands braced on the left, the drum dais and split cliff behind.")
setcut("c18", 107, 191,
       framing="low near water level beside Thủy Tinh, depth staged: Thủy Tinh teal-black large right foreground rolling up in the flood, Sơn Tinh ochre midground left standing tall with staff, drum dais and split cliff behind",
       content="Thủy Tinh sinks back-first into the churning flooded causeway on the right as the splash collapses (4.46-5.2 s), then pushes up from the water onto his knees, soaked teal-black tunic and wet hair, glaring left; Sơn Tinh stands tall on the left with his staff, watching him; the camera settles low beside the water with the drum dais, split cliff and storm wave in the same rain-heavy place. Map: cliff and Sơn Tinh left, wave and Thủy Tinh right.")
edl["meta"]["planned_duration_frames"] = sum(c["duration_frames"] for c in edl["cuts"])
edl["meta"]["planned_duration_s"] = round(edl["meta"]["planned_duration_frames"] / 24, 3)
(FILM / "edl.json").write_text(json.dumps(edl, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
print("t06 applied; total frames", edl["meta"]["planned_duration_frames"], edl["meta"]["planned_duration_s"])
