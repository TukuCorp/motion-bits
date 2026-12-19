"""Build shots.json for the c-manhua lane (Sơn Tinh – Thủy Tinh, 86 s, 32 shots)."""
import json
from pathlib import Path

EXCHANGES = [
    {"id": "setup", "title": "Mở màn — lễ cầu hôn", "direction": "L→R", "swap": False, "seconds": 10.5},
    {"id": "x1", "title": "Hiệp 1 — Nước tràn, núi chặn (Thủy Tinh đánh)", "direction": "R→L", "swap": False, "seconds": 11.0},
    {"id": "x2", "title": "Hiệp 2 — Sơn Tinh giật núi phản công", "direction": "L→R", "swap": False, "seconds": 11.0},
    {"id": "x3", "title": "Hiệp 3 — Sóng thần dâng, vách núi lên (Thủy Tinh đánh)", "direction": "R→L", "swap": False, "seconds": 13.0},
    {"id": "x4", "title": "Hiệp 4 — Giao đấu giữa không trung", "direction": "L→R", "swap": False, "seconds": 12.0},
    {"id": "x5", "title": "Hiệp 5 — Mỵ Nương gõ trống, mũi giáo nước (Thủy Tinh đánh)", "direction": "R→L", "swap": False, "seconds": 9.0},
    {"id": "x6", "title": "Hiệp 6 — Núi dâng như nắm đấm, nước thoái", "direction": "L→R", "swap": False, "seconds": 10.5},
    {"id": "close", "title": "Kết — Mùa nước lại dâng", "direction": "R→L", "swap": False, "seconds": 9.0},
]

CAPTIONS = [
    {"shot": "s01", "vi": "Đất Văn Lang, dưới triều Hùng Vương."},
    {"shot": "s17", "vi": "Nước dâng bao nhiêu, núi lên bấy nhiêu."},
    {"shot": "s32", "vi": "Hằng năm, nước lại dâng, núi Tản Viên lại cao hơn."},
]

# (id, dur, method, take, framing, camera, phase, action, chars, start_frame, end_frame, sfx, music, transition, extra)
S = [
    # ---------------- SETUP (0.0 - 10.5) ----------------
    ("s01", 2.5, "still", None, "extreme wide establishing", "high crane down, slow push right",
     "wind-up",
     "Dawn over Văn Lang delta: karst peaks screen-left, river and stilt houses screen-right, Đông Sơn drum rim in foreground; mist and smoke rise; no fighters yet.",
     ["none"], "look/location.png", "frames/s01_end.png",
     "wind, distant bronze drum, far rooster", "low bronze-drum pulse, đàn bầu harmonic", "slow dissolve in", {"caption": "Đất Văn Lang, dưới triều Hùng Vương."}),
    ("s02", 3.5, "veo", "T1", "wide two-shot, low angle", "slow push-in from left",
     "wind-up",
     "Sơn Tinh (screen-left) kneels before King Hùng's stilt palace and sets mountain gifts down; Mỵ Nương (centre-right) holds the betrothal sash; attendants raise bronze cups; warm hearth light.",
     ["son_tinh", "my_nuong", "king_hung", "attendants"], "frames/s02_start.png", "frames/s02_end.png",
     "gong, cloth rustle, hearth crackle", "warm đàn tranh phrase enters", "hard cut",
     {"start_frame": "frames/s02_start.png"}),
    ("s03", 3.0, "veo", "T1", "medium, low angle from river", "whip pan right then tilt up to sky",
     "hit",
     "Thủy Tinh rises out of the river at screen-right, soaked hair hanging, sees the betrothal sash around Sơn Tinh's shoulder; his face hardens and storm clouds coil behind him; Mỵ Nương turns toward him from the terrace.",
     ["thuy_tinh", "my_nuong", "son_tinh"], "frames/s03_start.png", "frames/s03_end.png",
     "water surge, low thunder roll", "warm phrase cuts to low string drone", "hard cut", {}),
    ("s04", 1.5, "sakuga", None, "insert, low angle", "snap zoom, frame shake",
     "hit",
     "Thủy Tinh's open palm slams flat on the river; a circular shock ring and ink splash fly out; behind him a wave rears. Drawn impact shapes, no letters, red flash on frame one.",
     ["thuy_tinh"], "frames/s04_a.png", "frames/s04_b.png",
     "palm slap on water, deep boom", "boom on downbeat; strings drop out", "slam cut",
     {"fx": "code-drawn red impact frame, ink splash, circular speed ring"}),

    # ---------------- EXCHANGE 1 (10.5 - 21.5) ----------------
    ("s05", 2.5, "veo", "T2", "wide, low angle from water level", "fast push right toward Thủy Tinh",
     "wind-up",
     "Thủy Tinh (screen-right) sweeps both arms; the river peels upward into a giant serpent-headed water whip that coils over his head toward screen-left; flooded stilt houses tilt below.",
     ["thuy_tinh"], "frames/s05_start.png", "frames/s05_end.png",
     "rising water roar, whip crack", "driving drum pattern, low brass", "hard cut", {}),
    ("s06", 2.5, "veo", "T2", "wide two-shot, low tilted angle", "locked camera with impact shake",
     "hit",
     "The water whip slams screen-right to screen-left; Sơn Tinh (screen-left) drives his staff down and a diagonal row of karst slabs erupts from the ridge to meet the wave; spray and stone shards explode at the contact point.",
     ["thuy_tinh", "son_tinh"], "look/hero-1.png", "frames/s06_end.png",
     "stone eruption, enormous water smash", "brass hit on impact, drum roll", "smash cut to impact",
     {"hero": "hero-1 — opening clash", "fx": "code-drawn white slash border, radial speed lines"}),
    ("s07", 3.0, "veo", "T2", "wide, slightly high angle", "pan left to right with receding water",
     "aftermath",
     "Water bursts into white spray along the stone wall; Sơn Tinh skids back one step, heels ploughing two ink-black grooves in wet rock; below, stilt houses flood to their thresholds and villagers run up the dike.",
     ["son_tinh"], "frames/s07_start.png", "frames/s07_end.png",
     "spray downpour, sliding stone grit", "drums continue, low drone swells", "hard cut", {}),
    ("s08", 3.0, "sakuga", None, "extreme close insert, foreshortened", "slow push-in, held on twos then freeze",
     "hit",
     "The wave shapes itself into a colossal open water palm that claps down on a stilt house (screen-right toward left); ink-dripping fingers, splintering poles, a jagged drawn impact burst with no letters; freeze on contact in red and black.",
     ["none"], "frames/s08_a.png", "frames/s08_b.png",
     "house timber crack, water clap", "music drops to a single low hit; hold", "freeze cut",
     {"fx": "code-drawn foreshortened palm speed lines, red/black freeze frame, no-letter impact burst"}),

    # ---------------- EXCHANGE 2 (21.5 - 32.5) ----------------
    ("s09", 2.5, "veo", "T3", "medium wide, low angle", "tilt up with rising arm",
     "wind-up",
     "Sơn Tinh (screen-left) plants both feet, digs his toes into stone, grips a karst pinnacle and tears it whole from the ridge; dust and roots burst along the seam.",
     ["son_tinh"], "frames/s09_start.png", "frames/s09_end.png",
     "stone tearing, deep rumble", "rising strings, bronze bell", "hard cut", {}),
    ("s10", 3.0, "veo", "T3", "wide, extreme low angle from behind Sơn Tinh", "whip pan left to right with the throw",
     "hit",
     "Sơn Tinh hurls the karst pinnacle like a spear from screen-left toward screen-right; his foreshortened fist fills the left foreground; the rock tears a white speed-line gash across the storm sky.",
     ["son_tinh"], "frames/s10_start.png", "frames/s10_end.png",
     "huge whoosh, rock roar", "brass rise into hit", "whip cut", {}),
    ("s11", 2.5, "veo", "T3", "wide two-shot from behind the wave", "snap pan right to Thủy Tinh",
     "aftermath",
     "Thủy Tinh (screen-right) spins on the river and raises a spiralling water spout that splits the incoming rock in mid-air; shards spin outward; he grins through wet hair.",
     ["thuy_tinh"], "frames/s11_start.png", "frames/s11_end.png",
     "water cyclone, rock crack", "drums answer, cymbal crash", "hard cut", {}),
    ("s12", 3.0, "sakuga", None, "insert, upward angle", "rapid zoom out then hold",
     "hit",
     "The pinning moment of the split: the karst pinnacle cracks open and a flock of bronze-cut Lạc birds pours from the broken stone, wings splayed across white speed lines; drawn shard shapes and ink flecks; no letters.",
     ["none"], "frames/s12_a.png", "frames/s12_b.png",
     "stone crack, hundreds of wingbeats", "bright idiophone flutter over drums", "match cut on wingbeat",
     {"fx": "code-drawn Lạc birds as moving sprites, jagged split border, ink flecks"}),

    # ---------------- EXCHANGE 3 (32.5 - 45.5) ----------------
    ("s13", 2.5, "veo", "T4", "extreme wide, low angle", "slow crane up with the wave",
     "wind-up",
     "Thủy Tinh (screen-right) stands on the river surface with both arms raised; the whole flood draws back, then rears into a cliff-high wave whose crest curls into a water-only thuồng luồng serpent head; turtles and fish churn in the foam.",
     ["thuy_tinh"], "frames/s13_start.png", "frames/s13_end.png",
     "ocean suckback, thunder, creature hiss", "low strings swell, huge riser", "hard cut", {}),
    ("s14", 2.5, "veo", "T4", "wide two-shot, low angle", "push left toward Sơn Tinh with shake",
     "hit",
     "The wave drives screen-right to screen-left; Sơn Tinh (screen-left) slams his staff across his body and drops to one knee; the mountain ridge thrusts upward in echelon shelves; tiny villagers on a ledge hammer bamboo stakes into new rock.",
     ["thuy_tinh", "son_tinh", "villagers"], "frames/s14_start.png", "frames/s14_end.png",
     "wave roar, bamboo stakes hammered, drum", "brass and drums hit on the shelf rise", "hard cut", {}),
    ("s15", 3.0, "veo", "T4", "wide, high angle over the wall", "crane down into spray",
     "aftermath",
     "The wave slams into the rising rock wall and explodes upward in white spray, fish tails and turtle shells; water climbs both flanks; Sơn Tinh's shoulders sink under the crest, his grip reddening on the staff.",
     ["thuy_tinh", "son_tinh"], "frames/s15_start.png", "frames/s15_end.png",
     "monumental water crash, falling debris", "drums at full weight, low horn", "hard cut", {}),
    ("s16", 2.5, "sakuga", None, "insert, extreme foreshortened", "lock-off then 2-frame jitter",
     "hit",
     "The wave's crest curls over the peak into a giant foreshortened water fist/claw about to smash down on Sơn Tinh; white water fingers, radiating speed lines, red flash frames; drawn claw-shape without letters.",
     ["none"], "frames/s16_a.png", "frames/s16_b.png",
     "water claw creak, thunder crack", "hit on the curl; brief silence after", "slam cut",
     {"fx": "code-drawn water claw burst, red/black flash, radiating lines"}),
    ("s17", 2.5, "still", None, "detail insert, low angle", "slow push-in on the grip",
     "aftermath",
     "Close on Sơn Tinh's bleeding hand wrapped around the plain dark-wood staff, bare feet rooted in cracked stone, tiny villagers on the ledge at his shoulder height beating a bronze drum and hauling bamboo stakes against the spray.",
     ["son_tinh", "villagers"], "frames/s17.png", "frames/s17.png",
     "rain on stone, tiny drum, rope strain", "drone and one clear bronze drum beat", "cut on drum beat",
     {"caption": "Nước dâng bao nhiêu, núi lên bấy nhiêu."}),

    # ---------------- EXCHANGE 4 (45.5 - 57.5) ----------------
    ("s18", 2.0, "sakuga", None, "medium wide, worm's-eye from below", "fast tilt up with the jump",
     "wind-up",
     "Sơn Tinh coils and launches off the summit from screen-left toward screen-right, body bent like a bow, huge stone-wrapped foreshortened fist filling the upper corner; drawn speed lines and ink flecks.",
     ["son_tinh"], "frames/s18_a.png", "frames/s18_b.png",
     "foot push-off, air rip", "drum roll accelerates", "hard cut",
     {"fx": "code-drawn speed lines, dust burst, 2-frame smear"}),
    ("s19", 2.0, "veo", "T5", "wide, mid-air, Dutch tilt", "snap zoom to contact then shake",
     "hit",
     "Sơn Tinh's fist meets Thủy Tinh's descending water-cloaked heel-kick in mid-air at centre frame; both bodies fully visible and in contact; white shock ring explodes outward and the panel border shatters into ink shards.",
     ["son_tinh", "thuy_tinh"], "frames/s19_start.png", "frames/s19_end.png",
     "bone-deep impact crack, thunder", "biggest brass hit begins", "smash cut",
     {"fx": "code-drawn shattered panel border"}),
    ("s20", 2.0, "sakuga", None, "double-page spread freeze, low angle", "dead-still freeze, slight breathing zoom",
     "hit",
     "Freeze on the hit: two ink-black-and-ochre silhouettes locked at the fist and heel, jagged red, black and white no-letter impact shapes radiating outward, the forest ring below bent flat, clouds split apart; the whole page holds still for one breath.",
     ["son_tinh", "thuy_tinh"], "look/hero-2.png", "look/hero-2.png",
     "impact tail, ringing silence", "music cuts to ringing held chord", "freeze frame",
     {"hero": "hero-2 — biggest moment / both fighters in contact", "fx": "code-drawn red/black freeze, burst shape, held 12 frames"}),
    ("s21", 2.5, "veo", "T5", "wide, mid-air", "whip pan apart left/right",
     "hit",
     "The freeze breaks: Sơn Tinh is blown back toward screen-left and Thủy Tinh spins down toward screen-right; a ring shockwave flattens trees and throws up a circle of river spray below.",
     ["son_tinh", "thuy_tinh"], "frames/s21_start.png", "frames/s21_end.png",
     "blast wave, trees snapping", "drums resume, full brass", "hard cut", {}),
    ("s22", 3.5, "veo", "T5", "wide two-shot, low", "pan left to right settling on foam",
     "aftermath",
     "Sơn Tinh catches himself on a cliff edge at screen-left, one hand skidding in gravel; Thủy Tinh disappears under the flood at screen-right leaving a spinning foam whirlpool; rain thins over the flooded valley.",
     ["son_tinh", "thuy_tinh"], "frames/s22_start.png", "frames/s22_end.png",
     "hand skid on rock, deep water gulp", "strings pull back, drone", "hard cut", {}),

    # ---------------- EXCHANGE 5 (57.5 - 66.5) ----------------
    ("s23", 2.5, "veo", "T6", "medium, low angle on the terrace", "push in on Mỵ Nương then tilt down to the water",
     "wind-up",
     "Mỵ Nương stands on the palace terrace above the flood, betrothal sash raised in one hand, beating the bronze Đông Sơn drum with the other; drum ripples cross the water; below at screen-right Thủy Tinh roars and the flood coils into a single long water spear.",
     ["my_nuong", "thuy_tinh"], "frames/s23_start.png", "frames/s23_end.png",
     "three bronze drum beats, rising water whine", "solo bronze drum answers rising strings", "hard cut", {}),
    ("s24", 2.0, "sakuga", None, "wide insert, low angle", "fast whip pan right to left",
     "hit",
     "Thủy Tinh hurls the water spear screen-right to screen-left at the terrace; Sơn Tinh leaps across in front of Mỵ Nương and takes the spear through his left shoulder; white flash, red ink burst, jagged no-letter impact shape.",
     ["thuy_tinh", "son_tinh", "my_nuong"], "frames/s24_a.png", "frames/s24_b.png",
     "spear hiss, wet impact thud", "brass stab cuts to lone drum", "slam cut",
     {"fx": "code-drawn spear streak, red impact frame, splash"}),
    ("s25", 2.0, "veo", "T6", "medium close-up, low angle", "slow push-in, slight handheld shake",
     "aftermath",
     "Sơn Tinh stands with the water spear still in his left shoulder; he wraps his right hand around the water shaft and crushes it in his fist, spray bursting between his fingers; blood threads into the rain on his ochre tunic; behind him Mỵ Nương stands steady, drum mallet raised.",
     ["son_tinh", "my_nuong"], "look/hero-3.png", "frames/s25_end.png",
     "water crushing in fist, rain, breath", "lone drum heartbeat under low strings", "hard cut",
     {"hero": "hero-3 — close, violent and emotional detail"}),
    ("s26", 2.5, "veo", "T6", "wide low angle behind Sơn Tinh", "tilt up with lightning reveal",
     "hit",
     "Sơn Tinh straightens, dissolves the broken water spear in his fist; lightning opens the clouds and reveals the whole Tản Viên ridge rising in tiers behind him; Mỵ Nương lifts the sash; at right the flood gathers again.",
     ["son_tinh", "my_nuong", "thuy_tinh"], "frames/s26_start.png", "frames/s26_end.png",
     "thunder crack, rock grinding upward", "full brass and drum theme surges", "hard cut", {}),

    # ---------------- EXCHANGE 6 (66.5 - 77.0) ----------------
    ("s27", 2.5, "veo", "T7", "extreme wide, low angle across the valley", "push left to right along the rising peaks",
     "wind-up",
     "Sơn Tinh (screen-left) plants both palms on the summit; peak after karst peak thrusts upward from left to right in echelon, dust and birds bursting from the slopes; at far right Thủy Tinh gathers one last sky-high wall of water with a water-dragon head.",
     ["son_tinh", "thuy_tinh"], "frames/s27_start.png", "frames/s27_end.png",
     "mountain range rising, ocean roar", "massive riser into final brass", "hard cut", {}),
    ("s28", 2.5, "veo", "T7", "wide two-shot, extreme low angle", "push-in toward the clash, impact shake",
     "hit",
     "Sơn Tinh pushes both palms forward; tiered karst peaks surge screen-left to screen-right like a fist of mountains into the wave; the water-dragon head shatters into foam against the cliffs; white spray and rock dust fill the frame.",
     ["son_tinh", "thuy_tinh"], "frames/s28_start.png", "frames/s28_end.png",
     "colossal rock-on-water smash", "final brass hit sustained", "smash cut", {}),
    ("s29", 2.5, "veo", "T7", "extreme wide, high angle", "crane back and down",
     "aftermath",
     "The flood is driven back down the slope toward screen-right; Thủy Tinh is swept away backward, arms flung, dissolving into foam; the mountain range stands huge with tiny Sơn Tinh on the summit; drowned stilt rooftops emerge with foam beards.",
     ["son_tinh", "thuy_tinh"], "frames/s29_start.png", "frames/s29_end.png",
     "flood receding, foam hiss, timber creak", "brass decays into drone", "hard cut", {}),
    ("s30", 3.0, "sakuga", None, "double-page spread, low angle", "hold then slow pull-back",
     "hit",
     "Climactic double-spread freeze: the water-dragon head breaking apart on a karst peak, drawn jagged white, red and black no-letter impact shapes filling the sky, spray frozen mid-air; then the white settles into falling fish.",
     ["none"], "frames/s30_a.png", "frames/s30_b.png",
     "final shatter, cascade falling", "last chord, then silence", "ink-wipe cut",
     {"fx": "code-drawn double-spread burst, red/black flash, settling fish sprites"}),

    # ---------------- CLOSING (77.0 - 86.0) ----------------
    ("s31", 5.5, "still", None, "extreme wide, symmetrical hold", "very slow pull-back",
     "aftermath",
     "Yearly return: autumn dusk, the river rises once more from screen-right toward Tản Viên; a far wave crest breaks on the same cliffs; on screen-left Sơn Tinh stands tiny and unmoved on the peak, staff planted, one rock shelf higher; rain, reeds and red sunset clouds move.",
     ["son_tinh", "thuy_tinh"], "frames/s31.png", "frames/s31.png",
     "rain, distant surf, one far drum", "quiet đàn bầu and low drum pulse", "fade from ink",
     {"hold": True, "fx": "code-drawn rain, reeds, water-level shimmer, ink-border vignette"}),
    ("s32", 3.5, "card", None, "caption card over ink field", "static with breathing ink-splash drift",
     "aftermath",
     "Closing caption card over a dense black-ink splash and a single bronze Lạc-bird silhouette on warm parchment; code-set Vietnamese caption fades in; slow fade to black.",
     ["none"], "cards/card_close.png", "cards/card_close.png",
     "wind down, single drum tail", "đàn bầu resolves alone", "fade to black",
     {"caption": "Hằng năm, nước lại dâng, núi Tản Viên lại cao hơn."}),
]

def build():
    shots = []
    t = 0.0
    for row in S:
        (sid, dur, method, take, framing, camera, phase, action, chars, sf, ef, sfx, music, trans, extra) = row
        shot = {
            "id": sid,
            "start": round(t, 3),
            "dur": round(dur, 3),
            "exchange": None,
            "framing": framing,
            "camera": camera,
            "action": f"{phase} — {action}",
            "phase": phase,
            "screen_direction": None,
            "characters": chars,
            "start_frame": extra.get("start_frame", sf),
            "end_frame": ef,
            "method": method,
            "sfx": sfx,
            "music": music,
            "transition": trans,
        }
        if take:
            shot["take"] = take
        for k in ("fx", "hero", "caption", "hold"):
            if k in extra:
                shot[k] = extra[k]
        shots.append(shot)
        t += dur
    # assign exchange + screen direction
    cur = 0
    acc = 0.0
    for ex in EXCHANGES:
        end = round(acc + ex["seconds"], 3)
        while cur < len(shots) and shots[cur]["start"] < end - 1e-6:
            shots[cur]["exchange"] = ex["id"]
            shots[cur]["screen_direction"] = ex["direction"]
            cur += 1
        acc = end
    assert cur == len(shots), (cur, len(shots))
    data = {
        "title": "Sơn Tinh – Thủy Tinh: Nước Dâng, Núi Lên",
        "lane": "c-manhua",
        "style": "1990s Hong Kong martial-arts manhua",
        "fps": 24,
        "resolution": [1920, 1080],
        "total_s": round(t, 3),
        "captions": CAPTIONS,
        "exchanges": EXCHANGES,
        "takes": {
            "T1": {"shots": ["s02", "s03"], "footage_s": 6.5, "note": "setup: gifts first, late arrival"},
            "T2": {"shots": ["s05", "s06", "s07"], "footage_s": 8.0, "note": "exchange 1: water whip vs karst slabs"},
            "T3": {"shots": ["s09", "s10", "s11"], "footage_s": 8.0, "note": "exchange 2: hurled pinnacle split by spout"},
            "T4": {"shots": ["s13", "s14", "s15"], "footage_s": 8.0, "note": "exchange 3: great wave vs rising wall"},
            "T5": {"shots": ["s19", "s21", "s22"], "footage_s": 8.0, "note": "exchange 4: mid-air hit, blow-apart, fall"},
            "T6": {"shots": ["s23", "s25", "s26"], "footage_s": 7.0, "note": "exchange 5: drum, water spear, crush"},
            "T7": {"shots": ["s27", "s28", "s29"], "footage_s": 7.5, "note": "exchange 6: peaks surge, wave breaks"},
        },
        "shots": shots,
    }
    return data

if __name__ == "__main__":
    here = Path(__file__).resolve().parent
    data = build()
    (here / "shots.json").write_text(json.dumps(data, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    print(f"wrote shots.json: {len(data['shots'])} shots, {data['total_s']} s")
