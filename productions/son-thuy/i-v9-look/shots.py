"""Writes the picture and motion prompts of the 30 s film in the Tuong Gioi v9 look.

Each shot has a hero picture (its last frame), painted first, and a first frame painted from that hero.
  python -X utf8 productions/son-thuy/i-v9-look/shots.py   -> prompts/<shot>-end.txt, <shot>-start.txt, <shot>-motion.txt
"""
from pathlib import Path

H = Path(__file__).resolve().parent
STYLE = ("Image 1 is the STYLE reference only: match its painterly semi-realistic digital matte painting, visible brush texture, dark stormy chiaroscuro, deep blacks, one strong light source, "
         "real three-dimensional volume in smoke, spray and fire, wet reflections, drifting mist and many layers of depth. Do not copy its people, ships, turtle, girl or composition.")
CAST = ("Image 2 shows the two men for faces, hair, build and costume only. Do NOT copy its flat cartoon drawing style, its water, its sky or its rock: repaint the man semi-realistic, with the same brushwork and light as image 1.")
CAST_SON = ("Image 2 is another frame of this same film: take SON TINH from it, exactly the same face, hair, feathers, chest plate and costume, in the same brushwork. Do not copy its pose, its place or its eruption.")
CAST_BOTH = ("Images 2 and 3 are other frames of this same film: take SON TINH from image 2 and THUY TINH from image 3, exactly the same hair and costumes, and the look of the magma and of the wave. Do not copy their poses or framing.")
SON = ("SON TINH, the mountain god: sturdy Vietnamese man, black topknot with two feathers, brown cape, square bronze chest plate, bronze bands on arms and ankles, red sash, brick-red patterned front cloth over ochre shorts, bare feet, no weapon")
THUY = ("THUY TINH, the water god: lean Vietnamese man, long wet black hair, cloth headband, bare chest, patterned tattoo bands on shoulders, upper arms and forearms, dark teal loincloth, no weapon")
WATER = ("The water is dark storm teal and almost black in the troughs, heavy and choppy, with torn white foam, fine spray blown off the crests, streaks of reflected light and mist hiding where it ends. Never flat shapes, never outlines, never bright turquoise.")
MAGMA = ("The magma is painted like the fire in image 1: a white-hot core, thick rolling orange and red billows with real volume, black smoke lit from below, showers of sparks, glowing splinters of rock in the air, and an orange glow reflected on wet black rock and water. "
         "The earth is black wet cracked limestone with sharp broken edges, dust and falling rubble. Never flat, never smooth brown.")
END = "Widescreen 16:9 film frame, full bleed, no border, no text, no letters, no signature."

# shot: (style reference, who is in it, hero picture = last frame, what is different in the first frame, motion)
SHOTS = {
    "1-flood": ("water", "",
        f"PICTURE: a very wide view of a narrow river valley at night in a storm, towering black limestone cliffs left and right. A crowded village of thatched stilt houses with warm torch and window light stands along the foot of the left cliff. The river has burst over its banks: huge dark waves crash between the posts of the houses, foam explodes against the ladders, broken fences and baskets float past, spray fills the air. Far behind in the mist, rows of dark war boats under torn teal banners ride the flood towards the village. Cold moonlight breaks through the storm clouds above. {WATER}",
        "The river is still inside its banks: dark, choppy and restless, a strip of wet shore and dry ground under the posts of the houses. The war boats are only faint shapes far away in the mist.",
        "the river swells and bursts over its banks, dark waves roll in from the right and crash between the posts of the stilt houses, foam and spray explode against the ladders, torches flicker in the wind, war boats under teal banners glide closer through the mist. The houses stand still and keep their shape. Slow push-in."),
    "2-thuy-calls": ("water", CAST,
        f"PICTURE: a wide low view over a storm sea at night. {THUY}. He stands on the crest of a dark wave, whole body, about one third of the frame height, a little right of the middle, turned three-quarters to the left, both arms thrown high above his head, hands open. Behind him a mountain of water towers from the left edge to the right edge, three times his height, its crest tearing into white spray against the storm clouds, cold light shining through its upper edge, the masts and torn teal banners of his war boats riding on its shoulder. Exactly one large figure, two arms, two legs. {WATER}",
        "His arms hang low and a little away from his body, palms open. The mountain of water has not risen: behind him there is only choppy dark sea, mist and the far war boats under a storm sky.",
        "the man slowly raises both arms from his sides to high above his head, and as his hands rise, the dark sea behind him swells and climbs into one towering wall of water, foam streaming off its crest, spray blowing across the frame, war boats lifted on its shoulder, lightning glowing inside the clouds. He stays standing on the wave. Slow push-in."),
    "3-torrent": ("splash", CAST_SON,
        f"PICTURE: a dramatic wide shot on a black wet limestone ledge above a storm sea at night. {SON}. He is in the left half, whole body, about half the frame height, facing right, wide low braced stance, forearms crossed in front of his chin, cape whipped back. A gigantic torrent of dark water, thicker than he is tall, slams into his forearms from the right and bursts into a huge explosion of white spray and torn sheets of water around him. His feet have ploughed two broken furrows in the rock, chips of stone fly. Exactly one man, two arms, two legs. {WATER} The rock is black wet cracked limestone.",
        "He stands at the middle of the frame, braced, forearms crossed, his cape hanging. The torrent has not reached him yet: it is a huge curling mass of dark water rushing in from the right edge, one body length away from him. No furrows in the rock yet, no spray on him.",
        "the giant curling wave rushes in from the right and slams into the man's crossed forearms with full weight, bursting into a huge explosion of white spray that swallows half the frame. The blow rocks him back, his knees bend, his bare feet grind into the rock and stone chips fly, cape whipping behind him, but he holds his ground and never lowers his arms. Then spray rains down around him. Fast, heavy impact. Locked camera."),
    "4-stamp": ("fire", CAST,
        f"PICTURE: a dramatic wide low-angle shot on a black limestone mountainside at night in heavy storm. {SON}. He stands in the middle, whole body, about half the frame height, facing right, turned a little to us, one foot just slammed down on the rock, knees bent, both fists clenched low at his sides, face lit from below. From under his foot the ground has split open: jagged cracks full of blinding magma race across the rock in all directions, and behind him a huge fountain of magma erupts between breaking slabs of black stone, boulders and burning splinters flying through the air. The orange light is the only warm light in a cold dark storm. Exactly one man, two arms, two legs. {MAGMA}",
        "Before the stamp: he stands braced, both feet on the rock, fists clenched. The ground is whole, dark and wet with rain, only a few hair-thin cracks under him glow faint orange. No eruption, no fire, no flying rock; behind him only black mountain, rain and storm clouds.",
        "the man lifts his front foot to knee height and slams it down on the rock once, and in the same instant the foot lands the ground splits: cracks of blinding magma race outwards from his foot, slabs of black rock break and tilt, then a huge fountain of magma erupts from the rock on the right of the frame, billowing fire, black smoke, boulders and sparks flying. He stays standing, cape whipping in the hot wind. Low angle, slight push-in."),
    "5-clash": ("fire", CAST_BOTH,
        f"PICTURE: an epic extreme wide shot of a storm sea at night. On the left a gigantic jagged ridge of black rock with blazing seams of magma has burst up out of the sea, magma pouring down its face; on its top stands SON TINH, tiny, brown cape and two feathers, seen from the side, one arm thrust forward to the right, a dark figure against the glow. On the right a wave as tall as the ridge crashes into it, THUY TINH tiny on its crest, long black hair, arms forward. Where magma and water meet in the middle there is one colossal explosion of white steam, spray, fire and black smoke that lights the whole sky, burning rocks and sheets of water thrown outwards, war boats tossed at the foot of the wave. {MAGMA} {WATER}",
        "Just before the clash: the ridge of black rock with glowing seams stands on the left with the tiny man on top, the giant wave with the other tiny man rears up on the right, and between them is a dark gap of churning sea lit orange from the left and cold blue from the right. No explosion, no steam yet.",
        "magma pours down the black ridge on the left into the sea while the giant wave on the right surges towards it. They collide in the middle, and one colossal explosion of steam, spray, fire and black smoke bursts upwards and rolls outwards, burning rocks and sheets of water thrown across the sky, the war boats tossed below. The two tiny men stay standing, one on the ridge and one on the crest of the wave, arms stretched towards each other. Slow push-in."),
    "6-house": ("water", CAST_SON,
        f"PICTURE: an epic wide shot at the end of the storm, before dawn. A steep mountain of black, newly cooled rock stands high out of the dark flood in the middle of the frame, only faint orange seams still glowing deep in its cracks, wisps of steam rising where it meets the water, thin waterfalls streaming off its ledges. On its broad top the crowded village of thatched stilt houses stands safe and whole, warm torch and window light. On a crag beside the village stands SON TINH, small, whole body, brown cape blowing, two feathers, looking out over the water to the right. Far below on the right the war boats with torn teal banners turn away into the mist. One shaft of pale gold light breaks through the clouds onto the village. Other limestone peaks fade into the mist. {WATER}",
        "Earlier: the mountain has only begun to rise. The same village stands on a low broad shelf of black rock just above the raging flood, waves breaking against its edge, seams of bright magma glowing in the rock under it, thick steam. The same man stands on the crag beside it. The sky is still black storm without the shaft of light.",
        "the black rock under the village rises slowly and steadily out of the flood, lifting all the houses together, water pouring off its ledges in long waterfalls, magma seams cooling from bright orange to dark, steam drifting away, until the village stands high and safe above the sea and a shaft of pale light breaks through the clouds. The houses keep their shape. The man on the crag stands still, cape blowing. Slow pull-back."),
}

if __name__ == "__main__":
    out = H / "prompts"
    out.mkdir(exist_ok=True)
    for name, (_, cast, end, start, motion) in SHOTS.items():
        texts = {
            "end": "\n".join([STYLE, *([cast] if cast else []), end, END]),
            "start": ("Image 1 is the LAST frame of a film shot. Paint the FIRST frame of the same shot, a few seconds earlier: same camera, same place, same painting style and brushwork, same light direction, "
                      f"same people with exactly the same faces and costumes. What is different:\n{start}\nEverything else stays as in image 1. {END}"),
            "motion": f"In a single 8-second take, {motion} Painterly film, natural weight and speed, no cuts, no new people, no text.",
        }
        for kind, text in texts.items():
            (out / f"{name}-{kind}.txt").write_text(text + "\n", encoding="utf-8", newline="\n")
    print(len(SHOTS), "shots")
