"""Build film/edl.json for lane stfb from a compact, frame-exact spec.

Run:  python -X utf8 film/make_edl.py          (from productions/son-thuy/b-elemental)
All durations are in frames at 24 fps, so the edit is frame-exact.
Seconds are derived; src_in is seconds inside the Veo take, src_out = src_in + dur.

v3 (brief3-camera): pilot take limited to its best 2.0 s (0.0-2.0 s, two cuts); the freed
time is spread over the eight new takes. Staging is in depth (no left/right axis rule).
"""
import json
from pathlib import Path

HERE = Path(__file__).resolve().parent
FPS = 24
W, H = 1920, 1080

# ---------------------------------------------------------------------------
# Spec. Each cut: id, take (None = painted still), exchange, beat, size,
# frames, src_in, crop, crop_to, focus, text.
# beats: action | reaction (fight), setup (open), resolution (close), title | end (stills)
# ---------------------------------------------------------------------------
CUTS = [
    # --- title card (painted still, under title + caption 1) -----------------
    dict(id="S1", still="look/location.png", exchange="card-open", beat="title",
         size="painted card (slow push)", frames=60, crop=1.00, crop_to=1.06,
         focus=[0.50, 0.45],
         text="Title card: 'SƠN TINH × THỦY TINH' and caption 1 'Vua Hùng kén rể.' over a slow "
              "push across the approved Phong Châu valley painting (no people)."),

    # --- T01 OPEN: The late suitor (glide + rising crane) --------------------
    dict(id="O1", take="t01-open", exchange="setup", beat="setup", size="glide (from beside the barge bow)",
         frames=93, src_in=0.05, crop=1.00, crop_to=1.00, focus=[0.50, 0.50],
         text="Camera glides low past the rocking barge prow (pearls, coral, spray at the lens) and cranes "
              "up-left toward the porch: Mỵ Nương takes two quick steps and lays her hand on Sơn Tinh's "
              "offered tray while he bows low with it."),
    dict(id="O2", take="t01-open", exchange="setup", beat="setup", size="glide + crane (medium)",
         frames=84, src_in=3.95, crop=1.22, crop_to=1.22, focus=[0.62, 0.50],
         text="Passing the barge, Thủy Tinh turns from the accepted tray, flings an arm and sweeps both "
              "arms up; the barge rocks, pearls and coral slide, and the river climbs into a standing "
              "wall behind him as the camera rises over the crest."),

    # --- P1 PILOT: The whip and the root (best 2 s only) ---------------------
    dict(id="F1", take="p1-pilot", exchange="ex1-whip", beat="action", size="wide (pilot 0.0-0.96 s)",
         frames=23, src_in=0.00, crop=1.00, crop_to=1.00, focus=[0.50, 0.50],
         text="Thủy Tinh's river whip curls across the shore; Sơn Tinh takes the coil in both hands and "
              "drops his hips."),
    dict(id="F2", take="p1-pilot", exchange="ex1-whip", beat="reaction", size="medium-wide (punch-in 1.18x, pilot 1.0-1.96 s)",
         frames=23, src_in=1.00, crop=1.18, crop_to=1.18, focus=[0.45, 0.45],
         text="Reaction: Sơn Tinh hauls the coil across his body; Thủy Tinh is yanked off his feet by "
              "his own water."),

    # --- T02 ICE MAT (camera rides the water rope to its target) --------------
    dict(id="F3", take="t02-ice-mat", exchange="ex2-ice", beat="reaction", size="ride (plunge onto the water rope)",
         frames=57, src_in=0.05, crop=1.00, crop_to=1.00, focus=[0.50, 0.50],
         text="Camera plunges from above the frozen shallows onto the whipping water rope: Thủy Tinh, large "
              "near right with his back to the lens, sweeps both arms wide; frost races across the shallows; "
              "Sơn Tinh drops to one elbow, stamps his heel and a flat ice slab cracks free."),
    dict(id="F4", take="t02-ice-mat", exchange="ex2-ice", beat="action", size="ride + bank behind Thủy Tinh (punch-in 1.20x)",
         frames=53, src_in=2.50, crop=1.20, crop_to=1.20, focus=[0.55, 0.50],
         text="Camera rides the rope past Sơn Tinh's heel and banks round behind Thủy Tinh's shoulder: Sơn "
              "Tinh grips the slab's edge and skims toward the lens across his own reflection, rises inside "
              "the guard and clamps Thủy Tinh's sleeve and belt cloth."),
    dict(id="F5", take="t02-ice-mat", exchange="ex2-ice", beat="reaction", size="behind Thủy Tinh, floes into the lens (punch-in 1.05x)",
         frames=62, src_in=4.75, crop=1.05, crop_to=1.05, focus=[0.45, 0.46],
         text="Reaction: Sơn Tinh pivots into a vật hip throw; Thủy Tinh turns over his hip and slams flat "
              "onto the ice close to the lens, which splits apart into broken floes and flying chips "
              "tumbling past the camera."),

    # --- T03 FUNNEL AND FALLING FIST (under-the-leap worm's-eye pass) ---------
    dict(id="F6", take="t03-funnel-fist", exchange="ex3-funnel", beat="action", size="worm's-eye at river level",
         frames=55, src_in=0.05, crop=1.00, crop_to=1.00, focus=[0.50, 0.50],
         text="Camera at river level beside Thủy Tinh's braced bare feet looks steeply up past the funnel: "
              "Thủy Tinh sweeps both arms outward drawing the spiral; high above, Sơn Tinh springs from the "
              "stepped terrace with a foreshortened double hammer-fist plunging toward the lens."),
    dict(id="F7", take="t03-funnel-fist", exchange="ex3-funnel", beat="reaction", size="spiralling rise through the funnel coils (punch-in 1.15x)",
         frames=53, src_in=2.40, crop=1.15, crop_to=1.15, focus=[0.52, 0.45],
         text="Reaction: the camera sweeps upward through the funnel's coils past the falling man; the "
              "funnel catches Sơn Tinh in mid-air, spins him inside its coils and whips down, driving him "
              "deep into the river with white water flying up past the lens."),
    dict(id="F8", take="t03-funnel-fist", exchange="ex3-funnel", beat="action", size="high overhead looking down (punch-in 1.10x)",
         frames=65, src_in=4.65, crop=1.10, crop_to=1.10, focus=[0.50, 0.56],
         text="High above the river looking down: Sơn Tinh surges back up out of the water, but Thủy Tinh's "
              "palm drives straight down; a column of river water leaps up and freezes solid around Sơn "
              "Tinh's right forearm and shoulder, clamping his fist in jagged ice."),

    # --- T04 FIST CAUGHT IN ICE (half orbit around the clash) -----------------
    dict(id="F9", take="t04-fist-in-ice", exchange="ex4-cuff", beat="reaction", size="over the shoulder from behind Sơn Tinh",
         frames=56, src_in=0.05, crop=1.00, crop_to=1.00, focus=[0.50, 0.50],
         text="Close behind Sơn Tinh's left shoulder in the rain: he strains against the jagged ice gauntlet "
              "while Thủy Tinh, beyond the cuff, rests two fingers on it and the ice creaks and frosts thicker."),
    dict(id="F10", take="t04-fist-in-ice", exchange="ex4-cuff", beat="action", size="half orbit past Sơn Tinh's jaw and back (punch-in 1.25x)",
         frames=44, src_in=2.45, crop=1.25, crop_to=1.25, focus=[0.50, 0.42],
         text="The camera sweeps past Sơn Tinh's jaw and around his back as he snaps a short headbutt into "
              "the ice cuff; the gauntlet splits apart into tumbling shards that spin past the lens and he "
              "tears his right arm free."),
    dict(id="F11", take="t04-fist-in-ice", exchange="ex4-cuff", beat="reaction", size="orbit lands behind Thủy Tinh's shoulder (punch-in 1.05x)",
         frames=68, src_in=4.35, crop=1.05, crop_to=1.05, focus=[0.48, 0.46],
         text="Reaction: behind Thủy Tinh's shoulder, he steps back quickly across the wet rock and sweeps "
              "an arm forward toward the river; Sơn Tinh rolls his freed shoulder, shards falling, and turns "
              "toward the bank."),

    # --- T05 LEVEE AND CHANNEL (crane dive from the sky to ground level) ------
    dict(id="F12", take="t05-levee-channel", exchange="ex5-channel", beat="action", size="crane dive from the clouds to the bank",
         frames=57, src_in=0.05, crop=1.00, crop_to=1.00, focus=[0.50, 0.50],
         text="The camera dives from the storm clouds toward the bank: Thủy Tinh sweeps a towering flood wave "
              "forward; Sơn Tinh, near left, slams both open palms into the mud; a curved stone levee with a "
              "diagonal channel heaves up, mud and stones spraying outward."),
    dict(id="F13", take="t05-levee-channel", exchange="ex5-channel", beat="reaction", size="low behind Sơn Tinh skimming the channel (punch-in 1.15x)",
         frames=52, src_in=2.50, crop=1.15, crop_to=1.15, focus=[0.50, 0.50],
         text="Reaction: levelled out low behind Sơn Tinh's shoulder, the camera skims along the channel as the "
              "flood strikes the new levee, folds over its rim and pours along the diagonal stone channel "
              "behind Thủy Tinh, who turns as the current races under the barge."),
    dict(id="F14", take="t05-levee-channel", exchange="ex5-channel", beat="reaction", size="low along the channel to the barge (punch-in 1.08x)",
         frames=63, src_in=4.70, crop=1.08, crop_to=1.08, focus=[0.58, 0.50],
         text="Consequence: water surges up under the barge, lifts the bow and tips the deck; coral and pearls "
              "slide; Thủy Tinh's bare feet fly out and he topples backward into the rushing current, arms "
              "flailing, as the barge swings round."),

    # --- T06 MOUNTAIN CLIMBS (spiral up the mountain as it rises) ------------
    dict(id="F15", take="t06-mountain-climb", exchange="ex6-climb", beat="action", size="drop to the valley floor, helix begins",
         frames=54, src_in=0.05, crop=1.00, crop_to=1.00, focus=[0.50, 0.50],
         text="The camera drops from the wide valley panorama to the valley floor and begins to spiral up: "
              "Thủy Tinh rises on the spiralling rain column and sends three ice whips arcing across; Sơn "
              "Tinh stamps and a higher rock terrace thrusts up beneath him, pebbles falling."),
    dict(id="F16", take="t06-mountain-climb", exchange="ex6-climb", beat="reaction", size="helix past the rising terraces (punch-in 1.20x)",
         frames=52, src_in=2.35, crop=1.20, crop_to=1.20, focus=[0.50, 0.50],
         text="Reaction: the camera sweeps up past the terraces: Sơn Tinh leaps and stamps again and again, "
              "each stamp lifting a higher terrace, stone sheathing his forearm as he knocks an ice whip aside "
              "into white fragments."),
    dict(id="F17", take="t06-mountain-climb", exchange="ex6-climb", beat="reaction", size="helix through the cloud line (punch-in 1.30x)",
         frames=64, src_in=4.55, crop=1.30, crop_to=1.30, focus=[0.50, 0.45],
         text="Consequence: climbing through cloud wisps to the cloud line, rain column and stepped pillar rise "
              "together, ice whips crumble and water pours down the stone steps as the two men narrow to arm's "
              "length and a flat summit ledge thrusts into place between them."),

    # --- T07 SUMMIT THROW (fall beside the falling man) -----------------------
    dict(id="F18", take="t07-summit-throw", exchange="ex7-summit", beat="action", size="low behind Sơn Tinh's shoulder (punch-in 1.10x)",
         frames=51, src_in=0.05, crop=1.10, crop_to=1.10, focus=[0.48, 0.42],
         text="Low behind Sơn Tinh's left shoulder on the wet summit ledge, the camera circles half around "
              "the clash as he snaps a short headbutt forward; the ice shell around his shoulders and arms "
              "splits into spinning shards that fly outward past the lens."),
    dict(id="F19", take="t07-summit-throw", exchange="ex7-summit", beat="reaction", size="half circle into the grip and stamp (punch-in 1.25x)",
         frames=44, src_in=2.25, crop=1.25, crop_to=1.25, focus=[0.50, 0.55],
         text="Reaction: Sơn Tinh drops his hips, turns in close, clamps Thủy Tinh's sleeve and belt cloth and "
              "stamps; a stone spur thrusts up out of the ledge under Thủy Tinh's back foot and tips him off "
              "balance."),
    dict(id="F20", take="t07-summit-throw", exchange="ex7-summit", beat="reaction", size="dive off the ledge, fall beside Thủy Tinh (punch-in 1.04x)",
         frames=70, src_in=4.20, crop=1.04, crop_to=1.04, focus=[0.50, 0.48],
         text="Biggest hit: Sơn Tinh pivots into a vật over-shoulder throw and Thủy Tinh is hurled off the "
              "peak; the camera dives off the ledge and falls beside him through rain and ice shards, ending "
              "high in the storm air looking steeply down past his back at the flood far below, Sơn Tinh tiny "
              "on the ledge far above."),

    # --- T08 WATERS RETURN (closing: sideways glide and arc across the valley) --
    dict(id="C1", take="t08-waters-return", exchange="close", beat="resolution", size="high glide out over the river bend",
         frames=78, src_in=0.05, crop=1.00, crop_to=1.00, focus=[0.50, 0.50],
         text="High above the valley the camera glides out over the river bend past Thủy Tinh, waist-deep and "
              "turning toward the open water with one hand lifted; flood water streams off the banks, foam "
              "slides past him, and the barge swings round and drifts away downstream."),
    dict(id="C2", take="t08-waters-return", exchange="close", beat="resolution", size="arc back toward the levee and the peak (punch-in 1.15x)",
         frames=81, src_in=3.40, crop=1.15, crop_to=1.15, focus=[0.38, 0.50],
         text="The camera arcs back toward the levee and the taller peak: Mỵ Nương steps up beside the bronze "
              "drum and rests a hand on its face, Sơn Tinh shifts his stance on the peak and watches, the "
              "river settles into smooth reflected sky and slow clouds gather at the top right."),

    # --- END CARD (painted still, under caption 3) ------------------------------------
    dict(id="S2", still="look/style.png", exchange="card-close", beat="end",
         size="painted card (slow push)", frames=60, crop=1.00, crop_to=1.06,
         focus=[0.50, 0.48],
         text="End card: caption 3 'Hằng năm, Thủy Tinh lại dâng nước.' over a slow push across "
              "the approved style painting (river rising behind Thủy Tinh, the mountain lord rooted opposite)."),
]

# Title sits inside the first 2.5 s card (frames 6-57 = 0.25-2.375 s).
TITLE = {"text": "SƠN TINH × THỦY TINH", "start_f": 6, "end_f": 57}

# Captions (at most 3): (anchor cut id, offset frames from the anchor start, length frames, text)
CAPTIONS_SPEC = [
    ("S1", 9, 48, "Vua Hùng kén rể."),
    ("F17", 13, 90, "Nước dâng bao nhiêu, núi cao bấy nhiêu."),
    ("S2", 6, 48, "Hằng năm, Thủy Tinh lại dâng nước."),
]

EXCHANGES = [
    {"id": "card-open", "title": "Title card", "kind": "still", "direction": "neutral"},
    {"id": "setup", "title": "The late suitor", "kind": "setup", "direction": "glide from the barge bow up-left to the porch; wave climbs behind Thủy Tinh"},
    {"id": "ex1-whip", "title": "The whip and the root (pilot B, 2 s)", "kind": "fight", "direction": "pilot clip only: whip and haul travel right-to-left"},
    {"id": "ex2-ice", "title": "The ice mat", "kind": "fight", "direction": "camera rides the water rope to Sơn Tinh's heel, banks behind Thủy Tinh; slab ride and throw land toward the lens"},
    {"id": "ex3-funnel", "title": "The falling fist and the rising funnel", "kind": "fight", "direction": "hammer-fist plunges down toward the lens; funnel whips down; camera rises from river level to overhead"},
    {"id": "ex4-cuff", "title": "The fist caught in ice", "kind": "fight", "direction": "half orbit from behind Sơn Tinh round the ice cuff to behind Thủy Tinh"},
    {"id": "ex5-channel", "title": "The levee and the channel", "kind": "fight", "direction": "crane dive from the sky to the bank, then low along the channel; flood bends off the levee back under the barge"},
    {"id": "ex6-climb", "title": "The mountain climbs", "kind": "fight", "direction": "spiral up the rising mountain from the valley floor to the cloud line"},
    {"id": "ex7-summit", "title": "The summit throw", "kind": "fight", "direction": "clash at the ledge, then dive off the ledge falling beside Thủy Tinh toward the flood far below"},
    {"id": "close", "title": "The yearly return", "kind": "close", "direction": "sideways glide out over the river bend and arc back toward the levee and the peak"},
    {"id": "card-close", "title": "End card", "kind": "still", "direction": "neutral"},
]


def sec(frames):
    return round(frames / FPS, 4)


def main():
    takes = json.loads((HERE / "takes.json").read_text(encoding="utf-8"))
    take_by_id = {t["id"]: t for t in takes["takes"]}

    cuts = []
    f = 0
    span = {}
    for c in CUTS:
        dur_f = c["frames"]
        end_f = f + dur_f
        entry = {
            "id": c["id"],
            "kind": "still" if c.get("still") else "take",
            "take": c.get("take"),
            "exchange": c["exchange"],
            "beat": c["beat"],
            "size": c["size"],
            "start_f": f, "dur_f": dur_f, "end_f": end_f,
            "start": sec(f), "dur": sec(dur_f), "end": sec(end_f),
            "crop": c["crop"], "crop_to": c["crop_to"],
            "focus": c["focus"],
            "speed": 1.0,
            "text": c["text"],
        }
        if c.get("still"):
            entry["still"] = c["still"]
        else:
            tk = take_by_id.get(c["take"])
            if tk is None:
                raise SystemExit(f"cut {c['id']}: unknown take {c['take']}")
            entry["src_in"] = round(c["src_in"], 3)
            entry["src_out"] = round(c["src_in"] + dur_f / FPS, 3)
            entry["staging"] = tk["staging"]
        span[c["id"]] = (f, end_f)
        cuts.append(entry)
        f = end_f
    total_f = f

    captions = []
    for i, (anchor, off, dur, text) in enumerate(CAPTIONS_SPEC, 1):
        if anchor not in span:
            raise SystemExit(f"caption anchor {anchor} missing")
        sf = span[anchor][0] + off
        ef = sf + dur
        captions.append({"id": f"c{i}", "text": text, "start_f": sf, "end_f": ef,
                         "start": sec(sf), "end": sec(ef), "on_cut": anchor})

    title = {"text": TITLE["text"], "start_f": TITLE["start_f"], "end_f": TITLE["end_f"],
             "start": sec(TITLE["start_f"]), "end": sec(TITLE["end_f"])}

    edl = {
        "lane": "stfb",
        "film": takes["film"],
        "fps": FPS, "width": W, "height": H,
        "total_frames": total_f, "duration": sec(total_f),
        "speed_policy": "all cuts 1.00x (nothing below 0.85x, no slow motion)",
        "still_policy": "at most 2 painted stills, each 2.5 s, only under a title or caption",
        "camera_policy": "brief3-camera: travelling camera in every new take, depth staging, no left/right axis rule; pilot clip limited to its best 2.0 s",
        "title": title,
        "captions": captions,
        "exchanges": EXCHANGES,
        "cuts": cuts,
    }
    out = HERE / "edl.json"
    out.write_text(json.dumps(edl, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")

    print(f"wrote {out}  total {total_f} frames = {sec(total_f):.3f} s, {len(cuts)} cuts")
    for c in cuts:
        src = f"src {c['src_in']:.2f}-{c['src_out']:.2f}" if c["kind"] == "take" else "still"
        print(f"  {c['id']:<4} {c['start']:>7.3f}-{c['end']:>7.3f} ({c['dur']:.3f}s)  "
              f"{(c['take'] or c['still']):<24} {src:<18} crop {c['crop']:.2f}  {c['beat']}")
    for c in captions:
        print(f"  caption {c['id']} {c['start']:.3f}-{c['end']:.3f} on {c['on_cut']}: {c['text']}")


if __name__ == "__main__":
    main()
