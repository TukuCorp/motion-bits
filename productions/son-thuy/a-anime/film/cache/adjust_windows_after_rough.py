# -*- coding: utf-8 -*-
"""Refine t03 window B to src 144-180 (6.0-7.5 s) after opening 24 fps frames 136-151,
and stretch the five planned placeholder windows to [3,188] so lint stays >= 60 s."""
import json
from pathlib import Path

FILM = Path(__file__).resolve().parent.parent
takes = json.loads((FILM / "takes.json").read_text(encoding="utf-8"))
edl = json.loads((FILM / "edl.json").read_text(encoding="utf-8"))
T = {t["id"]: t for t in takes["takes"]}

t = T["t03"]
t["usable_windows_frames"] = [[0, 106], [144, 180]]
t["usable_range_frames"] = [0, 180]
t["planned_usable_seconds"] = 5.917
t["verdict"] = ("PASSED as camera test, kept in the cut (no retake). Real 3D camera move and >90 degree turn "
                "confirmed on camtest.jpg and 6 fps strips. Clean windows: src 0-106 (0-4.417 s: low behind "
                "Sơn Tinh's heels, chase over rising rock cubes, mid-air clash in the barrel crest) and "
                "src 144-180 (6.00-7.50 s: high over Thủy Tinh's shoulder, TT large right foreground, ST small "
                "left on rock). Defect: src 106-144 (4.417-6.00 s) white radial spray blob and dense foam still "
                "swallowing the bodies; 24 fps check of frames 136-151 shows frames 138-143 still foam-clouded, "
                "frames 144+ cleanly separated. No retake.")

for tid in ("t05", "t06", "t07", "t08", "t09"):
    t = T[tid]
    t["usable_range_frames"] = [3, 188]
    t["planned_usable_seconds"] = 7.708

(FILM / "takes.json").write_text(json.dumps(takes, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")

C = {c["id"]: c for c in edl["cuts"]}
c9 = C["c09"]
c9["src_in_frame"], c9["src_out_frame"] = 144, 180
c9["duration_frames"] = 36
c9["duration_s"] = 1.5
for cid in ("c15", "c18", "c21", "c24", "c27"):
    c = C[cid]
    c["src_out_frame"] = 188
    c["duration_frames"] = 188 - c["src_in_frame"]
    c["duration_s"] = round(c["duration_frames"] / 24, 3)
edl["meta"]["planned_duration_frames"] = 1444
edl["meta"]["planned_duration_s"] = round(1444 / 24, 3)
(FILM / "edl.json").write_text(json.dumps(edl, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
print("adjusted")
