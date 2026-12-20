# -*- coding: utf-8 -*-
"""Brief 4 steps 1, 2 and 4: record real statuses/windows and rewrite EDL text."""
import json
from pathlib import Path

FILM = Path(__file__).resolve().parent.parent
takes = json.loads((FILM / "takes.json").read_text(encoding="utf-8"))
edl = json.loads((FILM / "edl.json").read_text(encoding="utf-8"))
T = {t["id"]: t for t in takes["takes"]}

# ---------------- takes.json: statuses + real windows
t = T["t01"]
t["status"] = "generated_kept"
t["usable_windows_frames"] = [[2, 50], [112, 190]]
t["usable_range_frames"] = [2, 190]
t["planned_usable_seconds"] = 5.25
t["verdict"] = ("Kept. Window A src 2-50 (0.08-2.08 s): Mỵ Nương in the amber palanquin, "
                "Sơn Tinh left, Thủy Tinh wading right, dais intact. Window B src 112-190 "
                "(4.67-7.92 s): Thủy Tinh rises in the curling swirl at right, Sơn Tinh walks "
                "left toward the dais, palanquin silk billowing centre-left, Mỵ Nương not visible. "
                "Cut around src 50-112 (2.1-4.7 s): giant orange silk cloud + duplicated Mỵ Nương.")

t = T["t02"]
t["status"] = "retake_kept_t02b"
t["video_file"] = "takes/t02b.mp4"
t["usable_windows_frames"] = [[16, 40], [50, 136]]
t["usable_range_frames"] = [16, 136]
t["planned_usable_seconds"] = 4.583
t["summary"] = ("Storm teal rain: Thủy Tinh (teal-black, right) sweeps a coiled water ribbon up "
                "and charges across the flooded causeway at Sơn Tinh (ochre, left, braced with his staff); "
                "they lock in a close grapple, Sơn Tinh plants his feet and heaves Thủy Tinh off his feet, "
                "flips him over and slams him onto his back in the flood; Thủy Tinh surfaces half-sunk as "
                "the splash spreads. Retake t02b replaces the old ribbon-spear take.")
t["verdict"] = ("Kept retake t02b (takes/t02b.mp4). Windows src 16-40 (0.67-1.67 s) and src 50-136 "
                "(2.08-5.67 s); skip src 41-49 (1.71-2.04 s) white radial spray burst. "
                "Background dais drifts to huts after ~2 s (accepted; no retake).")

t = T["t03"]
t["status"] = "camtest_passed_kept"
t["usable_windows_frames"] = [[0, 106], [138, 180]]
t["usable_range_frames"] = [0, 180]
t["planned_usable_seconds"] = 6.167
t["summary"] = ("Camera-test take promoted to cut: low behind Sơn Tinh's heels on the flooded terraces, "
                "chasing him up rising karst cubes while Thủy Tinh small and deep rides the barrel wave on "
                "the right; they clash mid-air inside the curl; a white spray burst hides the impact, then "
                "the camera settles high over Thủy Tinh's shoulder in the near-right foreground with Sơn Tinh "
                "small and deep on the rock terraces at left.")
t["verdict"] = ("PASSED as camera test, kept in the cut (no retake). Real 3D camera move and >90 degree turn "
                "confirmed on camtest.jpg and 6 fps strips. Clean windows: src 0-106 (0-4.417 s: low behind "
                "Sơn Tinh's heels, chase over rising rock cubes, mid-air clash in the barrel crest) and "
                "src 138-180 (5.75-7.50 s: high over Thủy Tinh's shoulder, TT large right foreground, ST small "
                "left on rock). Defect: src 106-138 (4.42-5.75 s) white radial spray blob merges both bodies; "
                "cut around it. The brief's 0-4.6 s runs into the burst start at 4.5 s, so window 1 ends 4.417 s; "
                "window 2 starts 5.75 s where both bodies separate cleanly (5.4-5.67 s still spray-clouded).")

t = T["t04"]
t["status"] = "paid_pilot_kept"
t["usable_windows_frames"] = [[5, 146]]
t["usable_range_frames"] = [5, 146]
t["planned_usable_seconds"] = 5.875
t["verdict"] = ("Paid pilot kept. Usable src 5-146 (0.21-6.08 s), 3 fps + 6 fps strips rechecked: "
                "0.21-6.0 s clean inside the barrel (Sơn Tinh bounds ochre rocks left, Thủy Tinh skates the "
                "inner water wall right, staff swing/water rope burst ~3.7-4.2 s, TT spins in inner curl, "
                "both face off again 5.5-6.0 s). White star flashes start ~6.17 s and ~6.5 s; background "
                "flattens to yellow-green delta after ~7.3 s. Cut c12 ends at src 146 (6.083 s) before the "
                "first white star flash; planned 158 (6.58 s) was too late.")

for tid in ("t05", "t06", "t07", "t08", "t09"):
    t = T[tid]
    t["usable_range_frames"] = [3, 187]
    t["planned_usable_seconds"] = 7.667
    t["end_frame"] = None
    t["end_frame_prompt_file"] = f"prompts/frame-{tid}-end.txt"

T["t05"]["summary"] = ("Storm teal rain: the water-serpent lunges from the right while Thủy Tinh leaps down its "
                       "neck toward Sơn Tinh, who springs off a rising karst slab to meet him; Sơn Tinh hooks "
                       "Thủy Tinh's arm with his free left hand and hurls him down into the flood, lands on the "
                       "new ridge as hills thrust up tier on tier and tiny villagers beat bronze drums on the "
                       "crest; the camera spirals up the mountain as it rises.")
T["t06"]["summary"] = ("Storm teal rain: Thủy Tinh springs from the right toward Sơn Tinh, who bursts out of the "
                       "split ochre cliff on the left; Sơn Tinh traps Thủy Tinh's right wrist with his left hand, "
                       "twists his hip and flips him onto his back in the flooded causeway; Thủy Tinh rolls up "
                       "onto one knee while Sơn Tinh stands over him; the camera falls beside Thủy Tinh to end "
                       "low at water level.")
T["t07"]["summary"] = ("Close over the staff in the rain: Thủy Tinh wrenches the shaft toward himself; Sơn Tinh "
                       "releases his lower hand and drives his open right palm into Thủy Tinh's chest; Thủy Tinh "
                       "is thrown backward and skids far across the flood in two furrows of spray while Sơn Tinh "
                       "holds his open palm extended in the near-left foreground; the camera whips with the strike "
                       "and back to the palm.")
T["t08"]["summary"] = ("Storm teal white-out: Thủy Tinh sprints up the colossal thuồng luồng wave on the right "
                       "and leaps off its lip toward the summit on the left, while Sơn Tinh springs from the "
                       "summit ledge to meet him; staff and crossed forearms collide mid-air; the summit lifts "
                       "Sơn Tinh one more tier toward the falling crest, and he rams his staff into the crest in "
                       "a blinding white flash that splits the wave in two glassy curtains.")
T["t09"]["summary"] = ("Closing after the flood: Thủy Tinh sinks chest-deep in the right foreground with one arm "
                       "raised toward the mountain on the left as the flood drains down the terraces; rain thins, "
                       "storm cloud peels back to the upper right and amber dusk opens from the left; the rebuilt "
                       "ridge village glows warm with tiny villagers beating a bronze drum while a lone tiny "
                       "silhouette walks toward the mountain on the far teal swell; the camera cranes high and "
                       "wide over the amber delta.")

(FILM / "takes.json").write_text(json.dumps(takes, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")

# ---------------- edl.json
em = edl["meta"]
em["planned_duration_frames"] = 1445
em["planned_duration_s"] = round(1445 / 24, 3)
em["spatial_map"] = ("One map across all cuts: mountain / Tản Viên / ochre Sơn Tinh on the LEFT, storm sea, "
                     "barrel wave and teal-black Thủy Tinh on the RIGHT; water waves surge RIGHT-TO-LEFT; "
                     "foreground/staging alternates by cut (t05 ST near-left, t06 TT near-right, t07 ST near-left, "
                     "t08 spray/fence near + ST deep-left / TT lower-right, t09 TT near-right).")
em["notes"] = ("27 cuts on a 24 fps frame grid; real usable windows logged from strips for t01, t02b, t03, t04 "
               "(defect gaps skipped between usable_windows_frames); t05-t09 windows are planned placeholders "
               "until those takes are generated. Captions set in code (3 approved Vietnamese lines). Spatial map: "
               "mountain/Sơn Tinh ochre LEFT, storm wave/Thủy Tinh teal-black RIGHT, waves surge right-to-left. "
               "Depth-staged framing text for every cut (R2/R9).")

C = {c["id"]: c for c in edl["cuts"]}

def setcut(cid, *, framing=None, src=None, content=None, punch=None, focus=None):
    c = C[cid]
    if framing is not None:
        c["framing"] = framing
    if src is not None:
        si, so = src
        c["src_in_frame"], c["src_out_frame"] = si, so
        c["duration_frames"] = so - si
        c["duration_s"] = round((so - si) / 24, 3)
    if content is not None:
        c["content"] = content
    if punch is not None:
        c["punch_in"] = punch
    if focus is not None:
        c["crop_focus"] = focus

setcut("c01", framing="eye-level wide establishing three-quarter along causeway, depth staged: Sơn Tinh ochre near-left, Mỵ Nương's palanquin centre, Thủy Tinh teal-black deep right",
       src=(2, 26), content="Amber dusk wide: the wedding procession crosses the flooded causeway; the amber-curtained palanquin with Mỵ Nương sits centre, Sơn Tinh strides ahead in ochre on the left with his staff, Thủy Tinh wades in teal-black on the right trailing a water ribbon; bearers mid-step, drum dais ahead. Map: amber dusk and Sơn Tinh left, storm teal and Thủy Tinh right. Caption 1 fades in.")
setcut("c02", framing="punch-in on the palanquin and Mỵ Nương, Sơn Tinh ochre left edge, Thủy Tinh teal-black deep right",
       src=(26, 50), content="Punch-in toward the palanquin: Mỵ Nương in amber silk leans past the curtain and turns to look back over her shoulder toward the river, hair and sleeve streaming; the palanquin sways and the bearers keep walking; Sơn Tinh ochre on the left, Thủy Tinh crouched low in the water at right. Caption 1.")
setcut("c03", framing="medium wide, depth staged: Thủy Tinh teal-black large right foreground rising inside the curling swell, Sơn Tinh ochre smaller left walking to the dais, palanquin centre-left",
       src=(112, 190), content="Thủy Tinh rises out of the flood on the right inside a tall curling swirl of water, leaning and splashing; Sơn Tinh in ochre walks ahead on the left toward the drum dais, staff on his shoulder; the palanquin with billowing amber silk stays centre-left, Mỵ Nương no longer visible; storm bank right, amber dusk left.")

setcut("c04", framing="low three-quarter angle across the flood, depth staged: coiled water ribbon near right foreground, Sơn Tinh ochre midground left, Thủy Tinh teal-black midground right",
       src=(16, 40), punch=1.0, focus=[0.5, 0.5],
       content="Storm teal rain: Thủy Tinh (teal-black, right) sweeps a coiled ribbon of water up around his arms and charges across the flooded causeway; Sơn Tinh (ochre, left) braces with his staff and swings it low to meet him; they crash into a close grapple, arms locked. Map: Sơn Tinh ochre left, Thủy Tinh teal-black right, storm wave behind right. Cut skips the 1.71-2.04 s white spray burst.")
setcut("c05", framing="punch-in on the grapple, depth staged: Sơn Tinh ochre left driving from below, Thủy Tinh teal-black right lifted off his feet",
       src=(50, 95), punch=1.22, focus=[0.41, 0.55],
       content="Close grapple in the flood: Thủy Tinh's arm clamped around Sơn Tinh's shoulders; Sơn Tinh plants his bare feet, twists his hips and heaves Thủy Tinh off his feet, lifting and turning him upside down in the rain, water splashing around their legs; drum dais and stilt huts small in the distance.")
setcut("c06", framing="wide two-shot, depth staged: Sơn Tinh ochre left on the flood, Thủy Tinh teal-black hurled overhead and slammed deep right",
       src=(95, 136), punch=1.05, focus=[0.5, 0.52],
       content="Sơn Tinh hurls Thủy Tinh up and over; Thủy Tinh flips head-down through the air on the right and slams onto his back in the flooded causeway in a tall white splash; Sơn Tinh stands on the left while Thủy Tinh surfaces half-sunk at right as the foam spreads.")

setcut("c07", framing="low chase angle behind Sơn Tinh's heels, depth staged: Sơn Tinh ochre large near-left foreground, Thủy Tinh teal-black small deep right riding the rearing barrel wave",
       src=(0, 50), punch=1.0, focus=[0.5, 0.5],
       content="Storm teal sky with a thin amber dusk line at left: low terraces, stilt house and a foreground rock cube; Sơn Tinh (ochre, large near-left foreground) sprints across the flooded terraces as karst cubes kick up ahead of him, while Thủy Tinh (teal-black, small and deep on the right) rides a rising wave face with both arms sweeping up to rear a towering barrel wave; the chase camera lifts behind Sơn Tinh's heels. Map: terraces/mountain left, storm wave right.")
setcut("c08", framing="punch-in on Sơn Tinh ochre racing up the karst cube staircase, barrel wave wall and Thủy Tinh teal deep right",
       src=(50, 106), punch=1.25, focus=[0.4, 0.58],
       content="Sơn Tinh leaps from cube to cube up the rising rock staircase toward the barrel curl, staff back, ochre tunic and feathers streaming; Thủy Tinh waits small on the inner water wall at right, then they clash mid-air in the crest of the barrel, spray bursting, lightning behind; the camera spins up with them.")
setcut("c09", framing="high over Thủy Tinh's shoulder, depth staged: Thủy Tinh teal-black large near-right foreground back to camera, Sơn Tinh ochre small deep left on the rock terraces",
       src=(138, 180), punch=1.08, focus=[0.5, 0.5],
       content="After the white foam burst clears: Thủy Tinh (large near-right foreground, seen from behind) crouches low on the water inside the curling wave, head turning toward Sơn Tinh, who recovers small and deep on the left rock terraces with his staff; lightning forks across the storm sky, the barrel roof curls overhead. Map: Sơn Tinh ochre left, Thủy Tinh teal-black right.")

setcut("c10", framing="pilot extreme wide inside the curling barrel, tilted low angle, depth staged: ochre rocks and Sơn Tinh upper-left, teal water wall and Thủy Tinh right foreground",
       src=(5, 53), content="Pilot take: inside the barrel wave, Sơn Tinh (ochre, upper-left) bounds across tumbling karst rocks, staff swinging, while Thủy Tinh (teal-black, right) skates along the inner water wall; spray and rock cubes fill the foreground, the wave curls over them.")
setcut("c11", framing="pilot punch-in on the mid-barrel clash, Sơn Tinh ochre left with staff, Thủy Tinh teal-black right in water swirl",
       src=(53, 101), content="They meet in the curl: Sơn Tinh swings his staff down from the left; Thủy Tinh spins up a ring of water at right that catches the staff and bursts into spray between them; the vortex coils behind.")
setcut("c12", framing="pilot wider two-shot, depth staged: teal water curl and Thủy Tinh right, ochre rock and Sơn Tinh left",
       src=(101, 146), content="Thủy Tinh drops into the inner curl of the wave on the right while Sơn Tinh lands low on a rock at left; they come back together, staff against water whip, a spray burst between them, Thủy Tinh staggering back right and Sơn Tinh braced left; ends before the white star flashes.")

for cid, src in (("c13", (3, 51)), ("c14", (51, 107)), ("c15", (107, 187)),
                 ("c16", (3, 51)), ("c17", (51, 107)), ("c18", (107, 187)),
                 ("c19", (3, 51)), ("c20", (51, 107)), ("c21", (107, 187)),
                 ("c22", (3, 51)), ("c23", (51, 107)), ("c24", (107, 187)),
                 ("c25", (3, 51)), ("c26", (51, 107)), ("c27", (107, 187))):
    setcut(cid, src=src)

setcut("c13", framing="over-the-shoulder from behind Sơn Tinh, depth staged: Sơn Tinh ochre large near-left foreground, Thủy Tinh teal-black small deep right on the serpent's foaming brow, rising karst ridge left",
       content="Storm teal rain: Sơn Tinh (ochre, large near-left foreground, staff planted, free hand raised) faces the colossal water-serpent head rearing on the right; Thủy Tinh (teal-black, small and deep on the serpent's brow) claps and the serpent lunges toward the left; Thủy Tinh runs down its neck and leaps; Sơn Tinh springs onto the rising karst slab toward him. Map: ridge left, serpent and storm sea right.")
setcut("c14", framing="punch-in on the mid-air clash, Sơn Tinh ochre left, Thủy Tinh teal-black right, rising karst tiers and ridge left",
       content="Punch-in: Sơn Tinh meets Thủy Tinh's water-wrapped forearm on his staff mid-air, hooks Thủy Tinh's arm with his free left hand, plants his hip and hurls Thủy Tinh down toward the flooded causeway; spray bursts at the contact. Map: Sơn Tinh ochre left, Thủy Tinh teal-black right.")
setcut("c15", framing="wider high over the new ridge, depth staged: fresh ridge crest and drum dais near left foreground, flooded causeway and Thủy Tinh small deep right",
       content="Sơn Tinh lands on the new karst ridge on the left as hills thrust up tier on tier beneath him; tiny villagers on the crest beat bronze drums; Thủy Tinh drops into the flood on the right in a tall white splash; storm rain lashes and Sơn Tinh raises his staff toward the sea; the camera spirals high above the ridge looking down.")
setcut("c16", framing="low over-the-shoulder from behind Thủy Tinh, depth staged: Thủy Tinh teal-black large near-right foreground, Sơn Tinh ochre smaller midground left leaping out of the split cliff, drum dais centre deep",
       content="Storm rain: Thủy Tinh (teal-black, large near-right foreground, back to camera, water-coiled forearms raised) twists toward the split karst cliff with its glowing ochre seam on the left; Sơn Tinh (ochre, midground left) bursts out of the cliff in a leap, staff swinging overhead toward Thủy Tinh; the bronze drum dais sits small in the centre distance. Map: cliff and Sơn Tinh left, storm wave and Thủy Tinh right.")
setcut("c17", framing="punch-in toward the split cliff, Sơn Tinh ochre midground left, Thủy Tinh teal-black near-right foreground",
       content="Sơn Tinh leaps from the split cliff at left, plants his bare feet and swings his staff up; Thủy Tinh's water-wrapped forearm slams into the shaft in a burst of spray; Sơn Tinh rolls the staff, traps Thủy Tinh's right wrist with his left hand, twists his hip and flips Thủy Tinh over his shoulder.")
setcut("c18", framing="low near water level beside Thủy Tinh, depth staged: Thủy Tinh teal-black large near-right foreground on his back in the flood, Sơn Tinh ochre midground left standing tall above",
       content="Thủy Tinh flips over and slams onto his back in the flooded causeway with a white sheet of spray; the low camera drops beside his head and shoulder in the right foreground as he rolls up onto one knee, soaked teal-black tunic and wet hair, while Sơn Tinh stands tall above him on the left with his staff planted; the drum dais, split cliff and storm wave hold the same place in heavy rain.")
setcut("c19", framing="tight over-the-shoulder from behind Sơn Tinh, depth staged: Sơn Tinh ochre large near-left foreground driving the staff, Thủy Tinh teal-black smaller midground right gripping the shaft",
       content="Close over Sơn Tinh's shoulder on the left: Thủy Tinh (teal-black, midground right) clamps both hands on the dark staff shaft, pale water spiralling up the wood like a live serpent; Sơn Tinh (ochre, large near-left foreground) plants his feet, releases his lower left hand and draws his open right palm back to his hip. Map: Sơn Tinh ochre left, Thủy Tinh teal-black right, storm wave behind right.")
setcut("c20", framing="close on the open-palm chest strike, depth staged: Sơn Tinh ochre left driving, Thủy Tinh teal-black right folding around the hand",
       content="Sơn Tinh's open right palm drives into Thủy Tinh's chest with a hard smack; Thủy Tinh folds around the hand, his grip tears off the staff and his eyes go wide; pale water bursts off the wood and spray flies between them as the shockwave collapses.")
setcut("c21", framing="wide two-shot, depth staged: Sơn Tinh ochre large near-left foreground with open palm extended, Thủy Tinh teal-black thrown and skidding small and deep far right across the flood",
       content="Thủy Tinh is thrown backward and lands on his heels on the right, skidding far across the flood in two long furrows of white spray, hair and sash streaming; Sơn Tinh stays braced in the left foreground with his open right palm extended; rain and spray streak across the gap.")
setcut("c22", framing="extreme wide worm's-eye from the flooded valley floor, depth staged: spray and leaning bamboo fence large near foreground, Thủy Tinh teal-black at lower-right wave spur, Sơn Tinh ochre tiny and deep on the left summit",
       content="Extreme wide low from the flooded valley: past close foreground spray and a leaning bamboo fence, Thủy Tinh (teal-black, lower-right) throws his arms up on a wave spur; the sea rears behind him on the right into a colossal thuồng luồng wave curling left toward Tản Viên, fish shoals up its glassy face and lightning in its hollow; on the far-left summit ledge Sơn Tinh (ochre, tiny and deep) stands with his staff. Map: summit left, wave and Thủy Tinh right, wave curls right-to-left.")
setcut("c23", framing="punch-in on the mid-air leap, Sơn Tinh ochre midground left, Thủy Tinh teal-black deep right off the wave lip",
       content="Sơn Tinh springs off the summit ledge at left with his staff raised as Thủy Tinh leaps off the wave lip from the right, forearms crossed; they collide mid-air, staff against water-wrapped forearms, and are thrown apart in a spin; Thủy Tinh plunges back toward the wave face on the right while Sơn Tinh drops onto a rising slab on the left.")
setcut("c24", framing="high beneath the splitting wave crest, depth staged: two glassy water curtains large near left and right, lifted summit with Sơn Tinh ochre midground centre-left, Thủy Tinh teal-black small deep lower right on the receding wave face",
       content="The summit thrusts up one more tier under Sơn Tinh toward the falling crest; Thủy Tinh rides the whole wave down at him; Sơn Tinh runs up the last slab, leaps and rams his staff into the falling crest in a blinding white flash; the colossal wave splits around the lifted peak in two glassy curtains peeling apart, sheets of water pouring down.")
setcut("c25", framing="high crane behind Thủy Tinh, depth staged: Thủy Tinh teal-black large near-right foreground from behind in ebbing water, mountain and terraced village small and deep left",
       content="High behind Thủy Tinh: the flood collapses down the stepped terraces in white sheets while Thủy Tinh (teal-black, large near-right foreground, seen from behind) sinks chest-deep into the teal swirl, left arm still raised toward the mountain on the left; the storm cloud tears apart above; village and drum dais small on the left ridge. Map: mountain/village left, terraces right.")
setcut("c26", framing="crane drift, sky clearing from the left, terraces and pools below, Thủy Tinh teal-black sinking near-right foreground",
       content="Rain thins to silver streaks, the storm cloud peels back to the upper right and amber dusk opens from the left; wet green-brown terraces, ochre-grey rock and calm pools reappear as the flood drains; far out a narrow strip of teal swell gathers on the horizon; Thủy Tinh's raised arm sinks lower in the right foreground. Caption 2.")
setcut("c27", framing="high wide over the calm amber delta, rebuilt ridge village left, still pools and terraces foreground, far teal swell with lone tiny walker on the horizon right",
       content="The rebuilt ridge village on the left ridge with fresh thatch and bamboo stakes glows in warm amber light, a few tiny villagers beating a round bronze drum; stilt houses reflected in calm pools; far out on the lone teal swell a tiny silhouette of Thủy Tinh walks toward the mountain again with a thin water ribbon trailing. Caption 3.")

em["captions"][0]["start_frame"] = 8
em["captions"][0]["end_frame"] = 44
em["captions"][1]["start_frame"] = 1320
em["captions"][1]["end_frame"] = 1388
em["captions"][2]["start_frame"] = 1396
em["captions"][2]["end_frame"] = 1436

(FILM / "edl.json").write_text(json.dumps(edl, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
print("updated takes.json, edl.json")
