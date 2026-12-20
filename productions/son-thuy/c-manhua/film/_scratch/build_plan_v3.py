"""Build film/takes.json + film/edl.json for the brief3-camera plan (moving 3D action camera, end frames).

Takes in film order: T0 (new moving-camera opener), P (existing pilot, 1.83 s excerpt only), T2, T3, T4,
T5 (camtest, x4 mid-air), T6, T7, T8 (new moving-camera closer). T1 (flat opener, already shot) is retired.
"""
import json
from pathlib import Path

FILM = Path(__file__).resolve().parent.parent
f = lambda n: round(n / 24.0, 3)

EXCHANGES = [
    {"id": "setup", "title": "Mở màn — lễ cầu hôn", "direction": "L→R"},
    {"id": "x1", "title": "Hiệp 1 — Nước trào, núi chặn (Thủy Tinh đánh)", "direction": "R→L"},
    {"id": "x2", "title": "Hiệp 2 — Sơn Tinh giật núi phản công", "direction": "L→R"},
    {"id": "x3", "title": "Hiệp 3 — Sóng thần dâng, vách núi lên (Thủy Tinh đánh)", "direction": "R→L"},
    {"id": "x4", "title": "Hiệp 4 — Giao đấu giữa không trung", "direction": "L→R"},
    {"id": "x5", "title": "Hiệp 5 — Mỵ Nương gõ trống, mũi giáo nước (Thủy Tinh đánh)", "direction": "R→L"},
    {"id": "x6", "title": "Hiệp 6 — Núi dâng như nắm đấm, nước thoái", "direction": "L→R"},
    {"id": "close", "title": "Kết — Mùa nước lại dâng", "direction": "R→L"},
]

STYLE_REF = {"file": "look/style.png", "role": "style only (manhua ink, airbrushed ochre/teal, halftone grain)"}
LOC_REF = {"file": "look/location.png", "role": "Văn Lang delta place and dusk split-light (ochre left, teal right)"}
SHEET = {
    "son-tinh": {"file": "look/son-tinh.png", "role": "Sơn Tinh face, topknot with two feathers, ochre pullover tunic, bronze clasp, staff"},
    "thuy-tinh": {"file": "look/thuy-tinh.png", "role": "Thủy Tinh face, wet loose hair, teal-black pullover tunic, riverweed sash, wave tattoos"},
    "my-nuong": {"file": "look/my-nuong.png", "role": "Mỵ Nương face, gold/crimson dress, bronze Đông Sơn drum, betrothal sash"},
}

TAKES = [
    dict(id="T0", role="opener", pilot=False, exchange="setup", move="crane-dive-orbit",
         move_text="crane drops from just under the palace roof beam past eaves and carved post into the courtyard, half-orbit to Mỵ Nương's shoulder",
         title="The suitors and Mỵ Nương — crane from the roof down into the sash-betrothal and the late arrival from the river",
         chars=["son-tinh", "my-nuong", "thuy-tinh"], direction="L→R", energy=1, inset=0.0, start="T0", end="T0-end",
         camera_axis="high-crane-to-shoulder"),
    dict(id="P", role="fight", pilot=True, exchange="x1", move="existing-pilot-excerpt",
         move_text="existing pilot take: only its best 1.83 s (serpent lash 0.92 s + staff-heel collision burst 0.92 s)",
         title="Pilot excerpt — the serpent-headed water whip lash, and the staff-heel collision burst",
         chars=["son-tinh", "thuy-tinh"], direction="R→L", energy=2, inset=0.0, start=None, end=None,
         camera_axis="existing-locked-wide"),
    dict(id="T2", role="fight", pilot=False, exchange="x2", move="ride-flying-rock",
         move_text="camera launches over Sơn Tinh's shoulder, chases the hurled karst pinnacle across the valley, ends low behind Thủy Tinh on the spout",
         title="Sơn Tinh hurls a torn karst pinnacle; Thủy Tinh's waterspout splits it; Lạc birds pour out",
         chars=["son-tinh", "thuy-tinh"], direction="L→R", energy=3, inset=0.0, start="T2", end="T2-end",
         camera_axis="over-shoulder-to-spout"),
    dict(id="T3", role="fight", pilot=False, exchange="x3", move="ride-the-wave",
         move_text="camera starts behind a flooded stilt roof, sweeps up onto the wave face and rides the crest over the flooded village",
         title="Thủy Tinh draws the flood back; the wave crest curls into a water-only serpent-dragon head and rides down on the village",
         chars=["thuy-tinh"], direction="R→L", energy=3, inset=0.0, start="T3", end="T3-end",
         camera_axis="roof-fg-to-wave-crest"),
    dict(id="T4", role="fight", pilot=False, exchange="x3", move="fast-pullback-scale",
         move_text="camera starts close above Sơn Tinh's staff slam, snaps back and up in a fast accelerating pull-back revealing the whole lifted ridge in echelon",
         title="Sơn Tinh slams his staff to one knee; the ridge rises in echelon shelves; the wave breaks on the rising wall",
         chars=["son-tinh"], direction="R→L", energy=4, inset=0.015, start="T4", end="T4-end",
         camera_axis="high-three-quarter-to-far-pullback"),
    dict(id="T5", role="fight", pilot=False, exchange="x4", move="half-orbit-clash", camtest=True,
         move_text="camera opens low behind Sơn Tinh's foreshortened fist, swings a fast rising half-orbit around the mid-air clash, ends high behind Thủy Tinh's shoulder as he plunges",
         title="CAMTEST — mid-air: Sơn Tinh's stone-dusted fist against Thủy Tinh's water-wrapped heel; both blown apart",
         chars=["son-tinh", "thuy-tinh"], direction="L→R", energy=5, inset=0.0, start="T5", end="T5-end",
         camera_axis="low-fist-to-high-over-shoulder"),
    dict(id="T6", role="fight", pilot=False, exchange="x5", move="whip-attacker-to-defender",
         move_text="camera starts behind Thủy Tinh's throwing arm on the wave, whips fast left across the river with the flying water spear, ends low beside Sơn Tinh's crushing fist on the terrace",
         title="Thủy Tinh hurls the sky-long water spear; Sơn Tinh leaps into its path, takes it through the left shoulder and crushes the shaft; Mỵ Nương drums",
         chars=["son-tinh", "my-nuong", "thuy-tinh"], direction="R→L", energy=5, inset=0.0, start="T6", end="T6-end",
         camera_axis="behind-thrower-to-terrace-close"),
    dict(id="T7", role="fight", pilot=False, exchange="x6", move="crane-dive-sky-to-ground",
         move_text="camera starts high in the storm sky over the valley, dives steeply down to ground level just behind Sơn Tinh's shoulder on the summit as the peaks surge forward",
         title="Thủy Tinh's last sky-high wall and water serpent head; Sơn Tinh's mountain range surges like a fist and breaks it",
         chars=["son-tinh", "thuy-tinh"], direction="L→R", energy=5, inset=0.0, start="T7", end="T7-end",
         camera_axis="aerial-wide-to-summit-low"),
    dict(id="T8", role="closer", pilot=False, exchange="close", move="glide-crane",
         move_text="camera glides low past a wet stilt roof over the rising paddies, then cranes smoothly up across the valley to the cliff foot looking up at Sơn Tinh on the summit shelf",
         title="The waters return — the river rises again toward Tản Viên, the far wave breaks on the same cliffs, Sơn Tinh unmoved",
         chars=["son-tinh"], direction="R→L", energy=1, inset=0.0, start="T8", end="T8-end",
         camera_axis="low-glide-to-cliff-foot"),
]

# cuts: (id, take, beat, size, scale, anchor, fin, frames, fx, caption, what)
CUTS = [
    ("c01", "T0", "establish", "wide", 1.00, [0.50, 0.50], 2, 56, ["panel_slam", "ink_splash"],
     "Opening crane: from under the palace roof eaves the camera drops into the courtyard where Sơn Tinh strides in with staff and mountain gifts, Mỵ Nương lifts the crimson sash on the steps and Thủy Tinh steps out of the flooded shallows at right.",
     "cap1"),
    ("c02", "T0", "action", "medium", 1.18, [0.42, 0.45], 60, 60, [],
     "The descending camera orbits to the steps as Mỵ Nương loops the crimson sash over Sơn Tinh's head and shoulder and knots it at his bronze clasp; he bows; attendants lower their cups; Thủy Tinh stands watching from the river's edge.",
     "cap1"),
    ("c03", "T0", "reaction", "close", 1.28, [0.62, 0.48], 124, 56, [],
     "Camera settles beside Mỵ Nương's shoulder: Thủy Tinh deep at right clenches his fist as the flooded shallows behind him bulge upward into a standing hump of teal water; Mỵ Nương grips her drum.",
     None),
    ("c04", "P", "action", "wide", 1.00, [0.50, 0.50], 0, 22, [],
     "Thủy Tinh's answer: the serpent-headed water whip rears and lashes down right-to-left; Sơn Tinh plants his feet and swings his staff up overhead to meet it.",
     None),
    ("c05", "P", "reaction", "close", 1.22, [0.55, 0.46], 130, 22, ["speedlines"],
     "Staff and heel collide in a white-orange burst at centre; the shock throws both men apart and Thủy Tinh tumbles back toward the flood at right.",
     None),
    ("c06", "T2", "action", "medium", 1.00, [0.50, 0.50], 2, 62, ["panel_slam"],
     "Over Sơn Tinh's shoulder: hips twisted on the ridge edge, he hurls the torn karst pinnacle right like a spear, foreshortened fist huge as the camera launches over it and chases the spinning rock across the flooded valley.",
     None),
    ("c07", "T2", "reaction", "wide", 1.12, [0.60, 0.45], 66, 62, [],
     "Riding beside the rock: Thủy Tinh spins on the flood and sweeps both arms up; a spiralling spout rises and the flying pinnacle slams into its rim and splits with a hard crack, shards spinning past the lens.",
     None),
    ("c08", "T2", "reaction", "close", 1.28, [0.52, 0.42], 132, 58, [],
     "The camera arcs around Thủy Tinh on the churning spout as Lạc birds pour out of the hollow split stone and stream right across the rain; far left Sơn Tinh drops into a braced crouch.",
     None),
    ("c09", "T3", "action", "wide", 1.00, [0.50, 0.50], 2, 74, ["panel_slam"],
     "From behind a flooded stilt roof: Thủy Tinh sweeps both arms up and back; the whole river peels into a cliff-high wall whose crest curls toward camera-left into a water-only serpent-dragon head, turtles and fish tumbling in the foam.",
     None),
    ("c10", "T3", "reaction", "close", 1.28, [0.60, 0.42], 80, 56, [],
     "He throws both arms forward; the camera sweeps up onto the lifting wave face and rides the crest as the water serpent head lunges down toward the flooded paddies, stilt roofs sliding past below.",
     None),
    ("c11", "T3", "reaction", "medium", 1.10, [0.40, 0.45], 138, 52, [],
     "High on the crest: the water serpent head rushes in over the dike and stilt houses, foam jaws wide, while villagers scatter and a bronze drum tips off a porch; Thủy Tinh small behind with arms wide.",
     None),
    ("c12", "T4", "action", "wide", 1.00, [0.50, 0.50], 2, 62, [],
     "Sơn Tinh drops to one knee and drives his staff across; the ridge splits along its seams and lifts in echelon shelves left-to-right, dust bursting; tiny villagers hammer bamboo stakes and beat a bronze drum on a ledge.",
     None),
    ("c13", "T4", "reaction", "medium", 1.18, [0.42, 0.50], 68, 62, ["impact_frame"],
     "The cliff-high wave slams into the rising stone wall from the right; its crest bursts upward in white sheets and climbs both flanks while the camera starts to snap back; impact frame at 0.750 s.",
     None),
    ("c14", "T4", "reaction", "close", 1.32, [0.35, 0.52], 132, 58, [],
     "Fast accelerating pull-back: Sơn Tinh slides back on his knee, blood threading from his fingers down the staff, as the whole lifted ridge in echelon and the wave splitting on its flank shrink into a wide high view.",
     "cap2"),
    ("c15", "T5", "action", "wide", 1.00, [0.50, 0.50], 2, 64, ["panel_slam", "speedlines"],
     "Camera opens low behind Sơn Tinh's foreshortened fist and arcs around the clash: he streaks in from the left, Thủy Tinh dives from upper right heel-first trailing a spiral of water, the gap between knuckles and heel closing fast.",
     None),
    ("c16", "T5", "reaction", "close", 1.28, [0.50, 0.45], 68, 44, ["impact_frame", "panel_shatter"],
     "Fist and heel meet at centre: a white shock ring snaps outward, rain and spray blast flat, the panel border shatters into flying shards as the camera sweeps around the contact through the burst; impact frame at 0.000 s.",
     None),
    ("c17", "T5", "reaction", "medium", 1.12, [0.50, 0.52], 116, 74, [],
     "Both men are hurled apart: Sơn Tinh flips back toward the left and catches a cliff edge one-handed, gravel skidding; Thủy Tinh spins down toward the flood as the camera climbs to end high behind his shoulder plunging after him.",
     None),
    ("c18", "T6", "action", "medium", 1.00, [0.50, 0.50], 0, 62, ["speedlines"],
     "From behind Thủy Tinh's throwing arm on the wave crest: he hurls the sky-long teal water spear left and the camera whips across the river beside it as Sơn Tinh leaps into its path in front of Mỵ Nương and takes it through the left shoulder.",
     None),
    ("c19", "T6", "reaction", "close", 1.25, [0.42, 0.50], 64, 52, ["impact_frame"],
     "Close on Sơn Tinh on the terrace: he clamps his right hand on the water shaft and squeezes; it buckles and bursts apart between his fingers in thick white water, thin red blood threading down the wet ochre cloth; impact frame at 0.250 s.",
     None),
    ("c20", "T6", "reaction", "wide", 1.08, [0.45, 0.45], 118, 72, [],
     "Sơn Tinh straightens, the shaft crumbling from his fist; Mỵ Nương strikes the bronze drum behind him as lightning opens the sky and the Tản Viên ridge lifts in tiers; Thủy Tinh recoils on the far wave crest at right.",
     None),
    ("c21", "T7", "action", "wide", 1.00, [0.50, 0.50], 2, 64, [],
     "Camera dives from high in the storm sky toward the summit ridge: Thủy Tinh flings both arms forward and the sky-high wall with its water serpent head heaves left; Sơn Tinh drives both palms into the rock on the summit.",
     None),
    ("c22", "T7", "reaction", "close", 1.32, [0.50, 0.46], 70, 44, ["impact_frame", "panel_shatter"],
     "Peak after peak surges like a stone fist into the water wall and the water serpent head shatters on the cliffs into falling white sheets, foam and fish bursting past the lens as the dive drops to ground level; impact frame at 0.333 s.",
     None),
    ("c23", "T7", "reaction", "medium", 1.10, [0.58, 0.50], 118, 72, [],
     "The flood is driven back down the valley toward the right, Thủy Tinh flung backward and swallowed in foam; drowned stilt rooftops emerge dripping; Sơn Tinh leans on his summit, palms on rock, small against the descending range.",
     None),
    ("c24", "T8", "reaction", "wide", 1.00, [0.50, 0.50], 2, 56, ["ink_splash"],
     "Camera glides low past a wet stilt roof and reeds over the flooded paddies: the river swells again from the right and pushes left; a far wave lifts its crest behind the flooded stilt houses; Sơn Tinh small on the Tản Viên summit shelf, staff planted.",
     None),
    ("c25", "T8", "reaction", "close", 1.30, [0.45, 0.45], 62, 52, [],
     "The far wave rears, curls and breaks against the foot of the Tản Viên cliff in a long climbing sheet of white spray and falling foam while the camera glides upward past the wet rock face.",
     None),
    ("c26", "T8", "resolve", "wide", 1.08, [0.32, 0.48], 118, 62, [],
     "The water slides back from the rock; on the summit shelf above, Sơn Tinh stands small and unmoved on the higher notch, staff planted, tunic and feathers stirring; a line of Lạc birds crosses the amber sky.",
     "cap3"),
]

IMPACT = [
    {"id": "IF1", "cut": "c13", "at_frame": 18, "frames": 3, "look": "red-and-black ink-rendered frame of the wave slamming the rising stone wall: crimson field, black-ink wave and slabs, bone-white spray edges; code-built from the take's contact frame"},
    {"id": "IF2", "cut": "c16", "at_frame": 0, "frames": 3, "look": "red-and-black ink-rendered frame of Sơn Tinh's fist locked on Thủy Tinh's heel at contact: crimson field, black-ink limbs, bone-white shock ring; code-built from the take's contact frame"},
    {"id": "IF3", "cut": "c19", "at_frame": 6, "frames": 2, "look": "red-and-black ink-rendered frame of the water shaft bursting apart inside Sơn Tinh's fist: crimson field, black-ink fingers and spray, bone-white edges; code-built from the take's contact frame"},
    {"id": "IF4", "cut": "c22", "at_frame": 8, "frames": 3, "look": "red-and-black ink-rendered frame of the water serpent head breaking on the karst ridge: crimson field, black-ink peaks and foam, bone-white spray; code-built from the take's contact frame"},
]


def main():
    # ---- takes
    takes_out = []
    cuts_by_take = {}
    for cid, tk, beat, size, scale, anchor, fin, fr, fx, what, cap in CUTS:
        cuts_by_take.setdefault(tk, []).append(dict(
            id=cid, take=tk, exchange=next(t["exchange"] for t in TAKES if t["id"] == tk), beat=beat, size=size,
            scale=scale, anchor=anchor, src_in=f(fin), src_out=f(fin + fr), frames=fr, sec=round(fr / 24.0, 4),
            direction=next(t["direction"] for t in TAKES if t["id"] == tk), speed=1.0, what=what, fx=fx,
            **({"caption": cap} if cap else {})))
    order = 0
    for t in TAKES:
        order += 1
        tid = t["id"]
        tc = cuts_by_take[tid]
        entry = {
            "id": tid, "order": order, "role": t["role"], "pilot": t["pilot"], "exchange": t["exchange"],
            "move": t["move"], "move_text": t["move_text"], "title": t["title"],
            "characters": t["chars"],
            "screen_direction": t["direction"], "energy": t["energy"],
            "cuts": [c["id"] for c in tc],
            "planned_usable_seconds": round(sum(c["frames"] for c in tc) / 24.0, 3),
            "usable_ranges": None, "src_inset": t["inset"],
        }
        if t.get("camtest"):
            entry["camtest"] = True
        if t["pilot"]:
            entry.update({
                "start_frame": None, "end_frame": None,
                "frame_prompt_file": None, "frame_end_prompt_file": None,
                "prompt_file": "../pilot/C.txt", "source_video": "../pilot/C.mp4", "strip": "../pilot/C.strip.png",
                "refs": [], "camera_axis": t["camera_axis"],
                "usable_ranges": [[0.0, 0.917], [5.417, 6.333]],
                "credits": 0, "status": "existing-excerpt",
                "note": "Existing pilot take (already paid). Brief3: existing takes may be used only for their best 1-2 seconds -> 2 excerpts, 1.833 s total: serpent lash f0-21, staff-heel collision burst f130-151. Black-smoke frames f33-~70 excluded.",
            })
        else:
            pre = t["start"]
            entry.update({
                "start_frame": f"film/frames/{pre}.png", "end_frame": f"film/frames/{t['end']}.png",
                "frame_prompt_file": f"film/prompts/frame-{pre}.txt",
                "frame_end_prompt_file": f"film/prompts/frame-{t['end']}.txt",
                "prompt_file": f"film/prompts/{tid}.txt", "source_video": f"film/takes/{tid}.mp4",
                "refs": [STYLE_REF] + [SHEET[c] for c in t["chars"]] + [LOC_REF],
                "camera_axis": t["camera_axis"],
                "usable_ranges": [[0.0, 7.95]],
                "credits": 10, "status": "camtest-shooting" if t.get("camtest") else "planned",
            })
        takes_out.append(entry)

    takes_doc = {
        "lane": "c-manhua",
        "film": "Sơn Tinh – Thủy Tinh: Nước Dâng, Núi Lên",
        "path_base": "productions/son-thuy/c-manhua",
        "fps": 24, "resolution": [1920, 1080],
        "camera_rule": "brief3-camera.md: flying 3D action camera; staged in depth; each new take has a distinct camera move and a start + end frame",
        "budget": {"new_takes_planned": 8, "new_takes_max": 10, "retired_takes": 1, "spare_takes_left": 1,
                   "credits_planned": 80, "credits_retired": 10, "credits_budget": 100, "price_per_take": 10},
        "exchanges": EXCHANGES,
        "retired_takes": [{
            "id": "T1", "reason": "brief3: flat fixed side-on camera; unusable under the moving-camera rule",
            "status": "shot 12:18", "credits": 10, "source_video": "film/takes/T1.mp4",
            "chat": "https://flow.google.com/u/1/project/3771d45b-9127-4dc3-b47b-99e8f137d162",
            "note": "Clean window was only 0-2.333 s (Thủy Tinh tunic drift after). Retired unused; 10 credits count toward the 100 cap.",
        }],
        "takes": takes_out,
    }
    (FILM / "takes.json").write_text(json.dumps(takes_doc, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")

    # ---- edl
    edl_doc = {
        "lane": "c-manhua",
        "film": "Sơn Tinh – Thủy Tinh: Nước Dâng, Núi Lên",
        "fps": 24, "resolution": [1920, 1080],
        "target_seconds": [60, 70],
        "style": "1990s Hong Kong martial-arts manhua in motion — weight and fury, flying 3D action camera",
        "fx_note": "Every cut plays Veo take footage inside a code-built panel. Panels may slam in (panel_slam) or shatter (panel_shatter) as code-built transitions; red-and-black impact frames are code-built 2-3 frame holds taken from the take's own contact frame (max four). No dissolves, no ripples, no heat-haze, no displacement warps, no frozen stills, no slow motion.",
        "captions": [
            {"id": "cap1", "cut": "c01", "cuts": ["c01", "c02"], "vi": "Đất Văn Lang, dưới triều Hùng Vương.", "place": "lower third, code-set, held across the first two opener cuts (4.83 s)"},
            {"id": "cap2", "cut": "c14", "vi": "Nước dâng bao nhiêu, núi lên bấy nhiêu.", "place": "lower third, code-set serif"},
            {"id": "cap3", "cut": "c26", "vi": "Hằng năm, nước lại dâng, núi Tản Viên lại cao hơn.", "place": "lower third, code-set serif"},
        ],
        "impact_frames": IMPACT,
        "cuts": [c for cids in cuts_by_take.values() for c in cids],
    }
    (FILM / "edl.json").write_text(json.dumps(edl_doc, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    tot = sum(c["frames"] for c in edl_doc["cuts"])
    print("cuts", len(edl_doc["cuts"]), "frames", tot, "sec", round(tot / 24, 3))
    for t in takes_out:
        print(f"  {t['id']:<3} {t['role']:<7} {t['exchange']:<5} {t['screen_direction']} E{t['energy']} cuts {t['cuts']} {t['planned_usable_seconds']} s  move {t['move']}")


if __name__ == "__main__":
    main()
