# -*- coding: utf-8 -*-
"""Apply the t07 retake (takes/t07-retake.mp4) after opening 3/6 fps strips + 24 fps frames 0-35, 60-77."""
import json
from pathlib import Path

FILM = Path(__file__).resolve().parent.parent
takes = json.loads((FILM / "takes.json").read_text(encoding="utf-8"))
edl = json.loads((FILM / "edl.json").read_text(encoding="utf-8"))
T = {t["id"]: t for t in takes["takes"]}
t = T["t07"]
t["status"] = "retake_kept_t07b"
t["video_file"] = "takes/t07-retake.mp4"
t["executed_prompt"] = "prompts/t07-video-retake.txt"
t["usable_windows_frames"] = [[0, 191]]
t["usable_range_frames"] = [0, 191]
t["planned_usable_seconds"] = round(191 / 24, 3)
t["verdict"] = ("Original t07 kept as backup (takes/t07.mp4) but REPLACED by retake t07b (takes/t07-retake.mp4, "
                "18:35 ICT, price 10, 1280x720, 8.0 s) after the old c21 palm tail (42.5-44.5 s) was ranked the "
                "weakest fight cut: ~1.5 s held alone on the palm with Thủy Tinh out of frame until 7.67 s. One "
                "change in prompt: bring the camera back to palm + Thủy Tinh visible small right by 6 s and have "
                "Sơn Tinh follow through. Retake 3/6 fps strips + 24 fps frames opened: 0-1.0 s Sơn Tinh draws back "
                "with water ring between them; 1.33-2.67 s open right palm drives into Thủy Tinh's chest and holds "
                "the contact; 2.7-2.9 s small white star glow at the contact; 2.9-3.83 s a swirling ring of water "
                "whips around them as Thủy Tinh is spun out; 4.0-5.3 s Thủy Tinh skids far right across the flood "
                "in white spray; 5.5-7.96 s Sơn Tinh holds his huge open right palm in the near-left foreground "
                "with Thủy Tinh clearly visible small and deep on the right in every frame, and the pose matches the "
                "approved end frame. Retake beats the old c21 on strips (opponent visible, composition stronger); "
                "defects: brief star glow 2.7-2.9 s + stylised water ring 2.9-3.8 s, both kept inside c20 as moving "
                "action; no doubling/costume swap. Kept retake.")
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

setcut("c19", 0, 31,
       framing="tight over-the-shoulder beside Sơn Tinh, depth staged: Sơn Tinh ochre large near-left foreground, Thủy Tinh teal-black midground right facing him, storm sea and lightning behind",
       content="Close over Sơn Tinh's shoulder on the left: Thủy Tinh (teal-black, midground right) grips the dark staff with both hands, pale water swirling up the wood between them; Sơn Tinh (ochre, large near-left foreground) plants his feet, releases his lower hand and draws his open right palm back to strike. Map: Sơn Tinh ochre left, Thủy Tinh teal-black right, storm wave behind right.")
setcut("c20", 31, 115,
       framing="close on the open-palm chest strike and the spinning water throw, depth staged: Sơn Tinh ochre left driving, Thủy Tinh teal-black right folded around the hand then spun away inside the water ring across the flood",
       content="Sơn Tinh's open right palm drives into Thủy Tinh's chest with a hard smack and holds the contact as Thủy Tinh folds around the hand, eyes wide, his grip torn off the staff; a small white star glow pops at the contact; a swirling ring of white water whips around them as Sơn Tinh drives forward and Thủy Tinh is spun backward out of it onto the flood on the right, skidding away in spray while lightning forks behind.")
setcut("c21", 115, 191,
       framing="wide skid across the flood and open palm with Thủy Tinh in frame, depth staged: Sơn Tinh ochre large near-left foreground with open right palm, Thủy Tinh teal-black small and deep far right across the water visible in the same frame throughout",
       content="Thủy Tinh skids far across the flooded causeway to the right in long white spray; Sơn Tinh lowers his arm, turns, and brings his huge open right palm into the near-left foreground; Thủy Tinh is clearly visible small and deep on the right in every frame of the palm pose, skidding and halting in the rain while lightning and sea spray fill the gap; end composition matches the approved start/end pair.")
edl["meta"]["planned_duration_frames"] = sum(c["duration_frames"] for c in edl["cuts"])
edl["meta"]["planned_duration_s"] = round(edl["meta"]["planned_duration_frames"] / 24, 3)
(FILM / "edl.json").write_text(json.dumps(edl, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
print("t07 retake applied; total frames", edl["meta"]["planned_duration_frames"], edl["meta"]["planned_duration_s"])
