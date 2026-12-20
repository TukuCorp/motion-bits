# -*- coding: utf-8 -*-
"""Apply t07 to takes.json / edl.json after opening 3/6 fps strips."""
import json
from pathlib import Path

FILM = Path(__file__).resolve().parent.parent
takes = json.loads((FILM / "takes.json").read_text(encoding="utf-8"))
edl = json.loads((FILM / "edl.json").read_text(encoding="utf-8"))
T = {t["id"]: t for t in takes["takes"]}
t = T["t07"]
t["status"] = "generated_kept"
t["usable_windows_frames"] = [[0, 191]]
t["usable_range_frames"] = [0, 191]
t["planned_usable_seconds"] = round(191 / 24, 3)
t["verdict"] = ("Generated 18:05 ICT, price 10, 1280x720 24 fps 8.0 s (first paid attempt at 18:03 stopped "
                "pre-submit at the Flow prompt box, nothing spent; retried immediately). 3 fps + 6 fps strips "
                "opened. Clean whole take src 0-191 (0-7.958 s), no blob, doubling or costume swap. Action as "
                "delivered: 0-1.0 s Sơn Tinh large near-left grips the staff against Thủy Tinh (center-right, "
                "teal-black) with a swirling water ring between them; 1.17-2.4 s Sơn Tinh drives his open right "
                "palm into Thủy Tinh's chest and holds the contact as Thủy Tinh folds and staggers; 2.5-4.5 s "
                "Thủy Tinh is flung backward and skids far across the flood in long white spray, Sơn Tinh's arm "
                "left extended; 5.5-7.4 s Sơn Tinh turns to the lens with his huge open palm filling the near-left "
                "foreground, rain and sea behind; 7.67-7.83 s the camera swings wide to show Thủy Tinh small and "
                "deep on the right. Camera: tight behind shoulder/contact -> tracks skid -> settles on open palm "
                "in near-left foreground (whip move present, slightly slower at tail). Kept, no retake.")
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

setcut("c19", 0, 26,
       framing="tight over-the-shoulder beside Sơn Tinh, depth staged: Sơn Tinh ochre large near-left foreground, Thủy Tinh teal-black midground right facing him, storm sea and lightning behind",
       content="Close over Sơn Tinh's shoulder on the left: Thủy Tinh (teal-black, midground right) grips the dark staff with both hands, pale water swirling up the wood between them; Sơn Tinh (ochre, large near-left foreground) plants his feet, releases his lower hand and draws his open right palm back to strike. Map: Sơn Tinh ochre left, Thủy Tinh teal-black right, storm wave behind right.")
setcut("c20", 26, 107,
       framing="close on the open-palm chest strike and the throw, depth staged: Sơn Tinh ochre left driving, Thủy Tinh teal-black right folded around the hand then hurled back across the flood",
       content="Sơn Tinh's open right palm drives into Thủy Tinh's chest with a hard smack (contact ~frame 27-29); Thủy Tinh folds around the hand, his eyes go wide and his grip tears off the staff; Sơn Tinh drives forward and hurls Thủy Tinh backward; Thủy Tinh flies back onto the flood on the right and begins to skid in white spray while lightning forks behind.")
setcut("c21", 107, 191,
       framing="wide skid across the flood and open palm, depth staged: Sơn Tinh ochre large near-left foreground with open right palm, Thủy Tinh teal-black skidding small and deep far right across the water",
       content="Thủy Tinh skids far across the flooded causeway to the right, ploughing two long furrows of white spray past drowned bamboo fences and a stilt roof; Sơn Tinh lowers his arm, turns, and raises his huge open right palm into the near-left foreground; rain and sea spray streak across the gap; at the end the camera swings wide to show Thủy Tinh small and deep on the right facing the extended palm.")
edl["meta"]["planned_duration_frames"] = sum(c["duration_frames"] for c in edl["cuts"])
edl["meta"]["planned_duration_s"] = round(edl["meta"]["planned_duration_frames"] / 24, 3)
(FILM / "edl.json").write_text(json.dumps(edl, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
print("t07 applied; total frames", edl["meta"]["planned_duration_frames"], edl["meta"]["planned_duration_s"])
