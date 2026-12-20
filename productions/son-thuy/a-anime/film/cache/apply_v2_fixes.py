# -*- coding: utf-8 -*-
"""Iteration 1 fixes after watching final-strip.jpg v1:
1) loudness fix is in assemble.py (TP -2.0, limiter 0.80); 2) c03 shorter + tighter depth crop right on Thủy Tinh's swirl;
3) c27 tail shortened to 7.67 s to trim the amber->green morph; 4-6) extend t05/t06/t07 last frames (+1 each, verified clean)."""
import json
from pathlib import Path

FILM = Path(__file__).resolve().parent.parent
takes = json.loads((FILM / "takes.json").read_text(encoding="utf-8"))
edl = json.loads((FILM / "edl.json").read_text(encoding="utf-8"))
T = {t["id"]: t for t in takes["takes"]}

T["t01"]["usable_windows_frames"] = [[2, 50], [112, 176]]
T["t01"]["usable_range_frames"] = [2, 176]
T["t01"]["planned_usable_seconds"] = round((48 + 64) / 24, 3)

T["t05"]["usable_windows_frames"] = [[0, 188]]
T["t05"]["usable_range_frames"] = [0, 188]
T["t05"]["planned_usable_seconds"] = round(188 / 24, 3)
T["t05"]["verdict"] += " v2 fix: last frame extended to src 188 (7.83 s), frames 184-191 verified clean in cache/t05-f184-191.png."

T["t06"]["usable_windows_frames"] = [[0, 35], [43, 192]]
T["t06"]["usable_range_frames"] = [0, 192]
T["t06"]["planned_usable_seconds"] = round((35 + 149) / 24, 3)
T["t06"]["verdict"] += " v2 fix: window B extended to src 192, frames 184-191 verified clean in cache/t06-f184-191.png."

T["t07"]["usable_windows_frames"] = [[0, 192]]
T["t07"]["usable_range_frames"] = [0, 192]
T["t07"]["planned_usable_seconds"] = 8.0
T["t07"]["verdict"] += " v2 fix: retake window extended to src 192, frames 184-191 verified clean in cache/t07r-f184-191.png."

T["t09"]["usable_windows_frames"] = [[0, 184]]
T["t09"]["usable_range_frames"] = [0, 184]
T["t09"]["planned_usable_seconds"] = round(184 / 24, 3)
T["t09"]["verdict"] += " v2 fix: tail trimmed to src 184 (7.67 s) to shorten the amber->green landscape morph in c27."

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

setcut("c03", 112, 176, punch_in=1.25, crop_focus=[0.60, 0.58],
       framing="medium wide, depth staged: Thủy Tinh teal-black large right foreground rising inside the curling swell, Sơn Tinh ochre smaller left walking toward the dais; crop favours the right-hand swell to keep the amber silk cloud at the frame edge",
       content="Thủy Tinh rises out of the flood on the right inside a tall curling swirl of water, leaning and splashing; Sơn Tinh in ochre walks ahead on the left toward the drum dais, staff on his shoulder; the palanquin with billowing amber silk stays at the left edge, Mỵ Nương no longer visible; storm bank right, amber dusk left.")
setcut("c15", 104, 188)
setcut("c18", 107, 192)
setcut("c21", 115, 192)
setcut("c27", 108, 184)
edl["meta"]["planned_duration_frames"] = sum(c["duration_frames"] for c in edl["cuts"])
edl["meta"]["planned_duration_s"] = round(edl["meta"]["planned_duration_frames"] / 24, 3)
(FILM / "edl.json").write_text(json.dumps(edl, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
print("v2 fixes applied; total", edl["meta"]["planned_duration_frames"], edl["meta"]["planned_duration_s"])
