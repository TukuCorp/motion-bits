import pathlib, shutil
root = pathlib.Path("C:/Users/tukum/Downloads/motion-bits")
lane = root / "productions/tuong-gioi-storyboard/v10/pilot/lanes/v10pnb3"
frames = root / "productions/tuong-gioi-storyboard/v10/pilot/frames"
for name in ("b04_linh", "b06_end", "b11_end"):
    shutil.copy2(frames / f"{name}.png", lane / f"{name}_v1.png")
    print("kept", name + "_v1.png")

STYLE_LOCK = "Painterly semi-realistic matte painting, visible oil brush texture, near-black shadows with one warm or cold light source, cold teal fog, big simple readable shapes, no text, no letters, no watermark."
SIMPLE = " Keep every shape big, simple and readable for animation, no fine noise, no grain detail, no busy texture."

linh = (STYLE_LOCK + " Use Nano Banana 3 to create ONE single image only, native 2K, 16:9, on a fully transparent background (RGBA alpha, true transparency). Tell me the credit cost before generating. "
    "Use the attached character sheet (linh_sheet.png) for her face, hair and clothes only; the picture STYLE comes from this prompt. "
    "ONLY Linh alone and nothing else in the frame, on a fully transparent background with transparent alpha only: "
    "a TINY small 15-year-old girl Linh (black chin-length bob, white short-sleeve t-shirt, dark rolled jeans, black flats, canvas crossbody bag) "
    "in the bottom-left of the frame, her whole body from tiptoed feet to raised fingertips occupying only about 35 to 40 percent of the frame HEIGHT, "
    "her head only about 60 percent down from the top of the frame, with more than half of the frame above her completely empty transparent background; "
    "she stands clearly on tiptoe (heels raised) reaching up with both hands and looking up toward frame-right; "
    "the engraved turtle shell in her crossbody bag glows jade-green #2fbfa5 at the bag mouth and faintly lights her hands; "
    "cold moonlight from above-right rims her hair and shoulders, desaturated teal and grey with deep blue-teal shadow; "
    "clean edges over the transparent background, no scenery, no ground shadow, no turtles, no background elements of any kind, no text, no letters, no watermark." + SIMPLE)
(lane / "prompt_b04_linh_retry.txt").write_text(linh, encoding="utf-8")
print("b04_linh_retry", len(linh))

END_HDR = STYLE_LOCK + " Use Nano Banana 3 to EDIT the first attached image (the approved start frame) and create ONE edited image only, native 2K, 16:9, same framing and size. Tell me the credit cost before generating. Edit this exact image. "

b06 = (END_HDR + "Keep Linh crouched by the huge wooden wheel, the wheel, the torches and oil drum, the mine road, money mountains, watchtower, palette, framing and every other element identical. Change only this delta, rendered LARGE and unmistakable: "
    "Same scene about six seconds later: the heavy iron chain is now AIRBORNE in a wide whipping arc stretching from the cage cart across the centre of the frame toward the two masked robbers (the chain must be clearly off the ground, arcing through the air), the coin sacks have burst into a big ball of orange fire with gold coins flying outward, a thick smoke column rising, sparks arcing from the chain; Linh, the wooden wheel and the palette unchanged." + SIMPLE)
(lane / "prompt_b06_end_retry.txt").write_text(b06, encoding="utf-8")
print("b06_end_retry", len(b06))

b11 = (END_HDR + "Keep the two gods in their exact positions, tiny Linh on the rock spine with her jade glow, the sky and valley layout, palette, framing and every other element identical; do not change the sky or valley layout. Change only this delta, rendered LARGE and unmistakable at the centre where the boulder meets the wave: "
    "Same scene about seven seconds later: the boulder has SHATTERED right against the dragon wave's crest in a white-orange burst of spray and rock fragments at the wave itself (the explosion point is on the wave, centre-right, in front of the dragon head), the wave crest is breaking and collapsing into spray against the risen rock wall, a forked lightning bolt lighting the whole valley; the two gods, Linh, the jade glow and the palette unchanged." + SIMPLE)
(lane / "prompt_b11_end_retry.txt").write_text(b11, encoding="utf-8")
print("b11_end_retry", len(b11))
for p in ("prompt_b04_linh_retry.txt", "prompt_b06_end_retry.txt", "prompt_b11_end_retry.txt"):
    assert (lane / p).read_text(encoding="utf-8").startswith(STYLE_LOCK), p
print("OK")
