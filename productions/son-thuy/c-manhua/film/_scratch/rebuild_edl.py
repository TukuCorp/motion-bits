"""Rebalance the plan after T1's take review (tunic drift after 2.375 s):
T1 plays only its clean window as 2 cuts; pilot beats become reaction/action/reaction
(Thuy Tinh's lash answers the sash; Son Tinh charges = action; collision = reaction);
all other takes extend to ~7.9 s so the film stays ~62.5 s."""
import json
from pathlib import Path

FILM = Path(__file__).resolve().parent.parent
edl = json.loads((FILM / "edl.json").read_text(encoding="utf-8"))
takes = json.loads((FILM / "takes.json").read_text(encoding="utf-8"))
f = lambda n: round(n / 24.0, 3)

# (cut id -> new values). src_in/src_out in frames; frames/24 in seconds.
NEW = {
    "c01": dict(fin=0, fr=28, scale=1.00, anchor=[0.50, 0.50], size="wide", beat="establish", fx=["panel_slam", "ink_splash"]),
    "c02": dict(fin=28, fr=28, scale=1.24, anchor=[0.42, 0.42], size="medium", beat="action", fx=[], caption="cap1"),
    "c04": dict(fin=0, fr=32, scale=1.00, anchor=[0.50, 0.50], size="wide", beat="reaction", fx=[]),
    "c05": dict(fin=72, fr=54, scale=1.15, anchor=[0.56, 0.46], size="medium", beat="action", fx=[]),
    "c06": dict(fin=127, fr=59, scale=1.25, anchor=[0.55, 0.46], size="close", beat="reaction", fx=["speedlines"]),
    "c07": dict(fin=2, fr=68, scale=1.00, anchor=[0.50, 0.50], size="medium", beat="action", fx=["panel_slam"]),
    "c08": dict(fin=70, fr=68, scale=1.12, anchor=[0.60, 0.45], size="wide", beat="reaction", fx=[]),
    "c09": dict(fin=138, fr=52, scale=1.30, anchor=[0.52, 0.42], size="close", beat="reaction", fx=[]),
    "c10": dict(fin=2, fr=78, scale=1.00, anchor=[0.50, 0.50], size="wide", beat="action", fx=["panel_slam"]),
    "c11": dict(fin=80, fr=58, scale=1.28, anchor=[0.60, 0.42], size="close", beat="reaction", fx=[]),
    "c12": dict(fin=138, fr=52, scale=1.10, anchor=[0.40, 0.45], size="medium", beat="reaction", fx=[]),
    "c13": dict(fin=2, fr=64, scale=1.00, anchor=[0.50, 0.50], size="wide", beat="action", fx=[]),
    "c14": dict(fin=66, fr=68, scale=1.18, anchor=[0.42, 0.50], size="medium", beat="reaction", fx=["impact_frame"]),
    "c15": dict(fin=134, fr=56, scale=1.32, anchor=[0.35, 0.52], size="close", beat="reaction", fx=[], caption="cap2"),
    "c16": dict(fin=2, fr=70, scale=1.00, anchor=[0.50, 0.50], size="wide", beat="action", fx=["panel_slam", "speedlines"]),
    "c17": dict(fin=72, fr=42, scale=1.32, anchor=[0.50, 0.45], size="close", beat="reaction", fx=["impact_frame", "panel_shatter"]),
    "c18": dict(fin=114, fr=76, scale=1.12, anchor=[0.50, 0.52], size="medium", beat="reaction", fx=[]),
    "c19": dict(fin=0, fr=62, scale=1.00, anchor=[0.50, 0.50], size="medium", beat="action", fx=["speedlines"]),
    "c20": dict(fin=62, fr=52, scale=1.25, anchor=[0.42, 0.50], size="close", beat="reaction", fx=["impact_frame"]),
    "c21": dict(fin=116, fr=74, scale=1.08, anchor=[0.45, 0.45], size="wide", beat="reaction", fx=[]),
    "c22": dict(fin=2, fr=66, scale=1.00, anchor=[0.50, 0.50], size="wide", beat="action", fx=[]),
    "c23": dict(fin=70, fr=44, scale=1.32, anchor=[0.50, 0.46], size="close", beat="reaction", fx=["impact_frame", "panel_shatter"]),
    "c24": dict(fin=114, fr=76, scale=1.10, anchor=[0.58, 0.50], size="medium", beat="reaction", fx=[]),
    "c25": dict(fin=2, fr=64, scale=1.00, anchor=[0.50, 0.50], size="wide", beat="reaction", fx=["ink_splash"]),
    "c26": dict(fin=68, fr=56, scale=1.30, anchor=[0.58, 0.42], size="close", beat="reaction", fx=[]),
    "c27": dict(fin=126, fr=64, scale=1.08, anchor=[0.32, 0.48], size="wide", beat="resolve", fx=[], caption="cap3"),
}

cuts = [c for c in edl["cuts"] if c["id"] != "c03"]
for c in cuts:
    n = NEW[c["id"]]
    c["src_in"], c["src_out"] = f(n["fin"]), f(n["fin"] + n["fr"])
    c["frames"], c["sec"] = n["fr"], round(n["fr"] / 24.0, 4)
    c["scale"], c["anchor"], c["size"], c["beat"], c["fx"] = n["scale"], n["anchor"], n["size"], n["beat"], n["fx"]
    if "caption" in n:
        c["caption"] = n["caption"]
    elif c["id"] == "c01":
        c["caption"] = "cap1"
    else:
        c.pop("caption", None)

edl["cuts"] = cuts
edl["captions"] = [
    {"id": "cap1", "cut": "c01", "cuts": ["c01", "c02"], "vi": "Đất Văn Lang, dưới triều Hùng Vương.", "place": "lower third, code-set, held across the two opener cuts (2.33 s)"},
    {"id": "cap2", "cut": "c15", "vi": "Nước dâng bao nhiêu, núi lên bấy nhiêu.", "place": "lower third, code-set serif"},
    {"id": "cap3", "cut": "c27", "vi": "Hằng năm, nước lại dâng, núi Tản Viên lại cao hơn.", "place": "lower third, code-set serif"},
]
# tweak what-descriptions for the re-labelled opener & pilot cuts
WHAT = {
    "c01": "Storm dusk at King Hùng's stilt palace: Sơn Tinh strides in from screen-left with staff and mountain gifts, Mỵ Nương lifts the crimson betrothal sash on the steps, Thủy Tinh steps out of the flooded shallows at screen-right and watches.",
    "c02": "Mỵ Nương loops the crimson sash over Sơn Tinh's head and shoulder and knots it at his bronze clasp; he bows; at right Thủy Tinh steps up onto the wet flagstones, arms loose, eyes fixed on the sash.",
    "c04": "Thủy Tinh's answer: the serpent-headed water whip rears over him and lashes down right-to-left; Sơn Tinh plants his feet and swings his staff up to meet it; the lash strikes the staff in a burst of white spray.",
    "c04": "Thủy Tinh's answer: the serpent-headed water whip rears over him and lashes down right-to-left; Sơn Tinh plants his feet and swings his staff up overhead to meet it as the lash reaches the staff.",
    "c05": "Sơn Tinh charges through the falling spray across the rocks, staff swinging up; Thủy Tinh vaults off the wave crest and drives a flying kick at him.",
    "c06": "Staff and heel collide in a white-orange burst at centre; the shock throws both men apart and Thủy Tinh tumbles back into the flood at right while Sơn Tinh holds his ground.",
    "c14": "The cliff-high wave slams into the rising stone wall from the right; its crest bursts upward in white sheets and climbs both flanks, fish and foam spilling over the shelves; impact frame at 0.750 s.",
    "c17": "Fist and heel meet at centre: a white shock ring snaps outward, rain and spray blast flat, the panel border shatters into flying shards; both bodies lock at the contact; impact frame at 0.00 s.",
    "c20": "Sơn Tinh clamps his right hand on the water shaft and squeezes; it buckles and bursts apart between his fingers in thick white water; thin red blood threads down the wet ochre cloth; impact frame at 0.25 s.",
    "c23": "Peak after peak surges left-to-right like one stone fist and slams into the water wall; the water serpent head shatters on the cliffs into falling white sheets, foam and scattered fish; impact frame at 0.33 s.",
}
for c in cuts:
    if c["id"] in WHAT:
        c["what"] = WHAT[c["id"]]

# impact frames: same cuts, at_frame unchanged
for it in edl["impact_frames"]:
    pass

(FILM / "edl.json").write_text(json.dumps(edl, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")

# ---- takes.json
tmap = {t["id"]: t for t in takes["takes"]}
t1 = tmap["T1"]
t1["usable_ranges"] = [[0.0, 2.333]]
t1["planned_usable_seconds"] = 2.333
t1["cuts"] = ["c01", "c02"]
t1["status"] = "shot"
t1["note"] = ("Take rendered 12:18 (chat 3771d45b-9127-4dc3-b47b-99e8f137d162, 10 credits). Clean window 0.0-2.333 s only: "
              "from ~2.375 s Thủy Tinh's teal pullover opens into a bare-chested vest (frames 57-60) and stays off to the end; "
              "from ~5.2 s a second staff appears in his hands. Opener uses the clean window only; captions 1 spans c01-c02.")
p = tmap["P"]
p["usable_ranges"] = [[0.0, 1.333], [2.96, 7.75]]
p["note"] = ("Paid pilot take, already rendered (1280x720). Black smoke blob from the pilot's 'explodes' wording starts at f33 "
             "(1.375 s) and clears by ~3.0 s; excluded by usable_ranges. Tail after 7.75 s (f186) drifts, unused.")
for tid in ("P", "T2", "T3", "T4", "T5", "T6", "T7", "T8"):
    t = tmap[tid]
    fr = sum(c["frames"] for c in cuts if c["take"] == tid)
    t["planned_usable_seconds"] = round(fr / 24, 3)
# captions mirror in takes.json? (captions live in edl.json)
(FILM / "takes.json").write_text(json.dumps(takes, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
tot = sum(c["frames"] for c in cuts)
print("cuts", len(cuts), "frames", tot, "sec", round(tot / 24, 3))
for t in takes["takes"]:
    tc = [c for c in cuts if c["take"] == t["id"]]
    print(t["id"], len(tc), sum(c["frames"] for c in tc), round(sum(c["frames"] for c in tc) / 24, 3), t["planned_usable_seconds"], [c["id"] for c in tc])
