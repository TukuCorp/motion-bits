import pathlib, shutil, json

root = pathlib.Path("C:/Users/tukum/Downloads/motion-bits")
lane = root / "productions/tuong-gioi-storyboard/v10/pilot/lanes/v10pnb3"
frames = root / "productions/tuong-gioi-storyboard/v10/pilot/frames"
temp = pathlib.Path("C:/Users/tukum/AppData/Local/Temp")
lane.mkdir(parents=True, exist_ok=True)
frames.mkdir(parents=True, exist_ok=True)

src_dir = root / "productions/tuong-gioi-storyboard/v9/pilot/lanes/v9pnb3"
for name in ("nb3_drive.js", "run_nb3.py"):
    shutil.copy2(src_dir / name, lane / name)
    print("copied", name)
js = (lane / "nb3_drive.js").read_text(encoding="utf-8")
assert "Open image in editor" in js and "Reject" in js and "creditCost" in js, "driver guards missing"
print("driver guards found")

balance_py = '''import sys, json
sys.path.insert(0, r"C:/Users/tukum/Downloads/motion-bits/productions/tuong-gioi-storyboard/v10/pilot/lanes/v10pnb3")
import run_nb3
tab = sys.argv[1]
label = sys.argv[2] if len(sys.argv)>2 else "balance"
res = run_nb3.step(tab, "balance", 120000)
print("BALANCE_RESULT", json.dumps(res)[:3000])
print("BALANCE_VALUE", run_nb3.dig(res,"balance"))
with open(r"C:/Users/tukum/Downloads/motion-bits/productions/tuong-gioi-storyboard/v10/pilot/lanes/v10pnb3/balance_log.jsonl","a",encoding="utf-8") as f:
    f.write(json.dumps({"label":label,"balance":run_nb3.dig(res,"balance"),"snippet":run_nb3.dig(res,"snippet"),"url":run_nb3.dig(res,"url")})+"\\n")
'''
(lane / "balance.py").write_text(balance_py, encoding="utf-8")

linh = root / "productions/tuong-gioi-storyboard/v7/lanes/v7bible/linh_sheet.png"
shutil.copy2(linh, temp / "linh_sheet.png")
print("temp linh_sheet:", (temp / "linh_sheet.png").stat().st_size)

data = json.loads((root / "productions/tuong-gioi-storyboard/v10/beats-v10.json").read_text(encoding="utf-8"))
beats = {b["id"]: b for b in data["beats"]}

STYLE_LOCK = "Painterly semi-realistic matte painting, visible oil brush texture, near-black shadows with one warm or cold light source, cold teal fog, big simple readable shapes, no text, no letters, no watermark."

START_HDR = STYLE_LOCK + " Use Nano Banana 3 to create ONE single image only, native 2K, 16:9. Tell me the credit cost before generating. Use the attached character sheet (linh_sheet.png) for Linh's face, hair and clothes only; the picture STYLE comes from this prompt. "
BG_HDR = STYLE_LOCK + " Use Nano Banana 3 to create ONE single image only, native 2K, 16:9. Tell me the credit cost before generating. "
RGBA_HDR = STYLE_LOCK + " Use Nano Banana 3 to create ONE single image only, native 2K, 16:9, on a fully transparent background (RGBA alpha, true transparency). Tell me the credit cost before generating. "
END_HDR = STYLE_LOCK + " Use Nano Banana 3 to EDIT the first attached image (the approved start frame) and create ONE edited image only, native 2K, 16:9, same framing and size. Tell me the credit cost before generating. Edit this exact image. "

SIMPLE = " Keep every shape big, simple and readable for animation, no fine noise, no grain detail, no busy texture."

prompts = {}

# b04_bg: b04 plate WITHOUT Linh, turtles, fog banks
prompts["b04_bg"] = (BG_HDR +
    "Painterly semi-realistic digital matte painting, an EMPTY misty lakeshore plate with absolutely no people, no girl, no turtles, no animals and no fog banks anywhere in the frame; "
    "cold fog exterior in desaturated teal and grey with deep blue-teal shadow; cold diffuse moonlight from above-right silver-lining wet mossy rocks along the shore and still black water; "
    "foreground left is a clear empty wet mossy shore spot with open space where a small girl will be composited later; center and right, calm still lake water; "
    "background, far fogbound hills and ridges in grey teal under a large pale moon; visible brush texture" + SIMPLE + ", no text, no letters, no signage, no watermark.")

# b04_turtles: RGBA three huge elder turtles only
prompts["b04_turtles"] = (RGBA_HDR +
    "ONLY three colossal ancient tortoise elders and nothing else, on a fully transparent background with transparent alpha only and no scenery, no water, no rocks and no ground: "
    "center-right, one huge elder turtle like a mossy hill rising from the water, bowed low with its great head lowered and front flippers at the bottom edge cut off at the waterline; "
    "behind it to the left and right, two more giant tortoise silhouettes looming, smaller with distance, their domed mossy shells and heads rising like hills; "
    "cold diffuse moonlight from above-right silver-lining their mossy shells, desaturated teal and grey with deep blue-teal shadow, painted in the same light as a misty lakeshore at night; "
    "no people, no girl, no shell prop between hands, no background elements of any kind, no text, no letters, no watermark." + SIMPLE)

# b04_fog: RGBA one wide soft fog bank, alpha 0 at all edges
prompts["b04_fog"] = (RGBA_HDR +
    "ONLY one single wide soft fog bank and nothing else, on a fully transparent background: one elongated horizontal cloud of pale cold teal-grey fog, "
    "soft and diffuse, denser in the middle band and fading smoothly to alpha zero at all four edges of the frame, top, bottom, left and right; "
    "no ground, no sky, no objects, no shapes with hard edges, only gentle fog vapour with transparent alpha only, no text, no letters, no watermark." + SIMPLE)

# b04_linh: RGBA Linh alone small tiptoe looking up, jade glow on bag
prompts["b04_linh"] = (RGBA_HDR +
    "Use the attached character sheet (linh_sheet.png) for her face, hair and clothes only; the picture STYLE comes from this prompt. "
    "ONLY Linh alone and nothing else in the frame, on a fully transparent background with transparent alpha only: "
    "a small 15-year-old girl Linh (black chin-length bob, white short-sleeve t-shirt, dark rolled jeans, black flats, canvas crossbody bag) "
    "standing in the LEFT third of the frame, occupying only about 40 to 50 percent of the frame height so there is lots of transparent space above and around her, "
    "full body fully visible, on tiptoe at the shore reaching up with both hands and looking up toward frame-right; "
    "the engraved turtle shell in her crossbody bag glows jade-green #2fbfa5 at the bag mouth and faintly lights her hands; "
    "cold moonlight from above-right rims her hair and shoulders, desaturated teal and grey with deep blue-teal shadow; "
    "clean edges over the transparent background, no scenery, no ground shadow, no turtles, no background elements of any kind, no text, no letters, no watermark." + SIMPLE)

# b06_start from b06 image_prompt_en, timed pre-strike for the frames-to-video pair
b06p = beats["b06"]["image_prompt_en"]
old6 = "center, a heavy iron chain whips out of the cage cart in a wide arc recoiling two masked robbers as coin sacks burst and spill gold coins across the road;"
new6 = "center, at this exact start moment before the strike, a heavy iron chain still coiled at the mouth of the cage cart about to whip out, coin sacks tied intact on the cart, two masked robbers advancing unhurt toward the cart;"
assert old6 in b06p, "b06 chain clause not found"
prompts["b06_start"] = START_HDR + b06p.replace(old6, new6) + SIMPLE

# b06_end edit with brief delta verbatim
prompts["b06_end"] = (END_HDR +
    "Keep Linh crouched by the huge wooden wheel, the wheel, the torches and oil drum, the mine road, money mountains, watchtower, palette, framing and every other element identical. Change only this delta: "
    "Same scene about six seconds later: the iron chain has whipped across, the coin sacks have burst into a ball of orange fire with gold coins flying outward, a thick smoke column rising, sparks arcing; Linh, the wooden wheel and the palette unchanged." + SIMPLE)

# b11_start from b11 image_prompt_en at build-up moment per brief
b11p = beats["b11"]["image_prompt_en"]
old11a = "stands on a rising cliff, hurling a boulder and lifting a wall of rock;"
new11a = "stands on a rising cliff who has just hurled a whole boulder now mid-air between the gods, lifting a wall of rock;"
assert old11a in b11p, "b11 boulder clause not found"
old11b = "stands on a dragon-headed wave that arches over the valley; forked lightning cracks between them lighting the spray;"
new11b = "stands on a dragon-headed wave arched high over the valley but not yet broken; a small thin fork of lightning is just starting between them;"
assert old11b in b11p, "b11 wave clause not found"
prompts["b11_start"] = START_HDR + b11p.replace(old11a, new11a).replace(old11b, new11b) + " At this exact start moment the boulder is still whole and mid-air, the wave is still arched and unbroken, and the lightning has only just begun." + SIMPLE

prompts["b11_end"] = (END_HDR +
    "Keep the two gods in their exact positions, tiny Linh on the rock spine with her jade glow, the sky and valley layout, palette, framing and every other element identical; do not change the sky or valley layout. Change only this delta: "
    "Same scene about seven seconds later: the boulder has shattered against the wave in a white-orange burst of spray and rock fragments, the wave breaking against a risen rock wall, a forked lightning bolt lighting the whole valley; the two gods, Linh, the jade glow and the palette unchanged." + SIMPLE)

for name, text in prompts.items():
    assert text.startswith(STYLE_LOCK), name
    (lane / f"prompt_{name}.txt").write_text(text, encoding="utf-8")
    print("prompt", name, len(text))

ac = root / "activeContext.md"
if ac.exists():
    txt = ac.read_text(encoding="utf-8")
    marker = "## 2026-12-11 — v10pnb3 pilot keyframes (NB3, 0 cr)"
    if marker not in txt:
        section = "\n\n" + marker + """
- [x] Read brief v10/briefs/v10pnb3.md, beats b04/b06/b11, v9pnb3 driver+NOTES, pose_check.py
- [x] Setup lane v10/pilot/lanes/v10pnb3 (v9 driver copy), prompts with STYLE_LOCK verbatim, linh_sheet copied to Temp
- [ ] Open ONE Helium tab (/u/1), balance before
- [ ] b04_bg, b04_turtles (RGBA), b04_fog (RGBA), b04_linh (RGBA) + edge200 crop
- [ ] b06_start, b06_end (edit); pose_check OK
- [ ] b11_start, b11_end (edit); pose_check OK
- [ ] Contact sheet inspection, final_check 1920x1080, NOTES.md, balance after = before
- [ ] Close tab in finally; hc send t1m0 report-back as last action

### Results (v10pnb3)
- pending
"""
        ac.write_text(txt.rstrip() + section + "\n", encoding="utf-8")
        print("activeContext updated")
print("OK")
