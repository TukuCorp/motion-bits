# -*- coding: utf-8 -*-
"""Apply t09 to takes.json / edl.json after opening 3/6 fps strips and 24 fps tail check."""
import json
from pathlib import Path

FILM = Path(__file__).resolve().parent.parent
takes = json.loads((FILM / "takes.json").read_text(encoding="utf-8"))
edl = json.loads((FILM / "edl.json").read_text(encoding="utf-8"))
T = {t["id"]: t for t in takes["takes"]}
t = T["t09"]
t["status"] = "generated_kept"
t["usable_windows_frames"] = [[0, 192]]
t["usable_range_frames"] = [0, 192]
t["planned_usable_seconds"] = 8.0
t["verdict"] = ("Generated 18:22 ICT, price 10, 1280x720 24 fps 8.0 s (first paid attempt 18:19 stopped "
                "pre-submit at the Flow prompt box, nothing spent; retried immediately). 3 fps + 6 fps strips and "
                "24 fps tail frames 148-191 opened. Clean whole take src 0-192 (0-8.0 s). Actually: 0-1.5 s "
                "Thủy Tinh seen from behind chest-deep in teal water (right of center, teal-black tunic, wet hair) "
                "with one arm raised toward the village/terraces on the left; flooded terraces, storm clouds, "
                "amber glow opening at left; 1.5-2.5 s rain sheets sweep across, he sinks as the water swirls; "
                "2.5-4.5 s the storm breaks, amber sun opens from the left, Thủy Tinh's silhouette sinks arm-up "
                "while a close bamboo fence post slides through the near-left foreground (camera cranes up and "
                "back); 4.5-6.5 s high wide over the calm amber delta, rebuilt thatched house foreground left, "
                "terraces and pools, tiny dark dot of Thủy Tinh going under, far teal swell on horizon; "
                "6.5-8.0 s the sky/landscape eases from amber dusk into bright green-blue delta with clouds and "
                "rain over the hills and the far swell with a tiny dark speck on it. Defect/notes: 6.5-8.0 s has "
                "a painterly time-of-day/landscape morph (sun dissolves into green hills) — in the closing, not "
                "the fight; kept as coda because it gives the village/terraces glow and the far swell walker cue. "
                "Camera clearly cranes high and back over fence/village (strong 3D move). No doubling, costume swap, "
                "freeze or warp. Kept, no retake.")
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

setcut("c25", 0, 48,
       framing="high behind Thủy Tinh, depth staged: Thủy Tinh teal-black large near-right foreground from behind in ebbing water, mountain and terraced village small and deep left, flooded steps below",
       content="High behind Thủy Tinh: the flood collapses down the stepped terraces in white sheets while Thủy Tinh (teal-black, large near-right foreground, seen from behind, one arm raised toward the mountain on the left) sinks chest-deep into the teal swirl; rain sheets sweep across, the storm cloud begins to tear open and amber light shows at the left; village and drum dais small on the left ridge. Map: mountain/village left, terraces right.")
setcut("c26", 48, 108,
       framing="crane drift over a bamboo fence, depth staged: bamboo fence post large near-left foreground, Thủy Tinh teal-black silhouette sinking lower right, amber sky and reappearing terraces and village left-to-right",
       content="The storm breaks: amber sun and dusk open from the left, the storm cloud peels back to the upper right, rain thins to silver streaks; a close bamboo fence post slides past in the near-left foreground as the camera cranes up and back; Thủy Tinh's raised arm sinks below the swirl in the right foreground as the flood drains; wet green-brown terraces, ochre-grey rock and calm pools reappear, and a narrow strip of teal swell gathers on the far horizon. Caption 2.")
setcut("c27", 108, 192,
       framing="high wide over the calm delta, depth staged: rebuilt thatched stilt house and bamboo fence near foreground left, village terraces and far teal swell with lone tiny walker deep on the horizon right",
       content="High wide crane over the delta: the rebuilt ridge village with fresh thatch, new bamboo stakes and a timber dais glows warm on the left, a few tiny villagers gathered by the round bronze drum, stilt houses reflected in calm pools; the terraces step away across the frame; far out on the lone teal swell a tiny silhouette of Thủy Tinh walks toward the mountain again with a thin water ribbon trailing; the sky eases from amber dusk to bright green-blue daylight over the hills and rain on the far right. Caption 3.")
edl["meta"]["planned_duration_frames"] = sum(c["duration_frames"] for c in edl["cuts"])
edl["meta"]["planned_duration_s"] = round(edl["meta"]["planned_duration_frames"] / 24, 3)
(FILM / "edl.json").write_text(json.dumps(edl, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
print("t09 applied; total frames", edl["meta"]["planned_duration_frames"], edl["meta"]["planned_duration_s"])
