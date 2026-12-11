import pathlib, json
root = pathlib.Path("C:/Users/tukum/Downloads/motion-bits")
lane = root / "productions/tuong-gioi-storyboard/v11/pilot/lanes/v11pnb3"
data = json.loads((root / "productions/tuong-gioi-storyboard/v11/beats-v11.json").read_text(encoding="utf-8"))
beats = {b["id"]: b for b in data["beats"]}
STYLE_LOCK = "Painterly semi-realistic matte painting, visible oil brush texture, near-black shadows with one warm or cold light source, cold teal fog, big simple readable shapes, no text, no letters, no watermark."
END_HDR = STYLE_LOCK + " Use Nano Banana 3 to EDIT the first attached image (the approved start frame) and create ONE edited image only, native 2K, 16:9, same framing and size. Tell me the credit cost before generating. Edit this exact image."
SIMPLE = " Keep every shape big, simple and readable for animation, no fine noise, no grain detail, no busy texture."
text = (
    END_HDR + " Change only this delta: " + beats["b11"]["end_frame_delta_en"] +
    " Keep the camera, the valley layout, the palette and Linh's identity unchanged." +
    " This is a LARGE aftermath transformation filling the whole centre and lower centre of the frame, much bigger than a small edit: 1) TOP CENTRE SKY: the boulder is completely gone from Sơn Tinh's raised hands, his arms now thrown down and wide in recoil, and huge rock fragments arc and fall across the entire top-centre sky in a wide fan of debris; 2) CENTRE: a tall jagged NEW ROCK WALL rises in the exact centre of the valley, taller than Linh, splitting the dragon wave in two with a wall of white crashing foam on both sides and the lower valley water turned white with broken spray; 3) SCREEN-RIGHT: Thủy Tinh recoils leaning back on the broken wave, and SCREEN-LEFT Sơn Tinh recoils leaning back with empty hands; 4) LINH HAS CLEARLY MOVED: she now stands noticeably further screen-right along the rock spine, about a tenth of the frame width to the right of her start position, on a rock ledge closer to the new rock wall, still 3/4 right in profile with face readable and shell raised overhead streaming a strong jade trail into the spray; 5) rain streaks and falling broken rock fill the gap around her. Keep the same camera angle, valley layout, palette and Linh identity, but the centre debris fan, new rock wall, white split wave and Linh's moved position must all be large and unmistakable." + SIMPLE
)
(lane / "prompt_b11_end_retry.txt").write_text(text, encoding="utf-8")
print(len(text))
