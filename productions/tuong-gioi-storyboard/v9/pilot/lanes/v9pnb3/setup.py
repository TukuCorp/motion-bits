import pathlib, shutil, json
root = pathlib.Path("C:/Users/tukum/Downloads/motion-bits")
lane = root / "productions/tuong-gioi-storyboard/v9/pilot/lanes/v9pnb3"
frames = root / "productions/tuong-gioi-storyboard/v9/pilot/frames"
temp = pathlib.Path("C:/Users/tukum/AppData/Local/Temp")
lane.mkdir(parents=True, exist_ok=True); frames.mkdir(parents=True, exist_ok=True)
# copy proven v8nb3 driver verbatim (read-only refs; v8 untouched)
src_dir = root / "productions/tuong-gioi-storyboard/v8/prod/lanes/v8nb3"
for name in ("nb3_drive.js", "run_nb3.py", "balance.py"):
    src = src_dir / name
    if src.exists():
        shutil.copy2(src, lane / name)
        print("copied", name)
js = (lane / "nb3_drive.js").read_text(encoding="utf-8")
assert "Open image in editor" in js and "Reject" in js and "creditCost" in js, "driver guards missing"
print("driver guards found")
# identity ref to Temp (ASCII path for setInputFiles)
linh = root / "productions/tuong-gioi-storyboard/v7/lanes/v7bible/linh_sheet.png"
shutil.copy2(linh, temp / "linh_sheet.png")
print("temp linh_sheet:", (temp / "linh_sheet.png").stat().st_size)
# prompts from beats-v9.json (authoritative image_prompt_en)
data = json.loads((root / "productions/tuong-gioi-storyboard/v9/beats-v9.json").read_text(encoding="utf-8"))
beats = {b["id"]: b for b in data["beats"]}
START_HDR = ("Use Nano Banana 3 to create ONE single image only, native 2K, 16:9. "
             "Tell me the credit cost before generating. "
             "Use the attached character sheet (linh_sheet.png) for Linh's face, hair and clothes only; "
             "the picture STYLE comes from this prompt: painterly semi-realistic matte painting, NOT ink-wash. ")
BG_HDR = ("Use Nano Banana 3 to create ONE single image only, native 2K, 16:9. "
          "Tell me the credit cost before generating. ")
END_HDR = ("Use Nano Banana 3 to EDIT the first attached image (the approved start frame) and create ONE edited image only, "
           "native 2K, 16:9, same framing and size. Tell me the credit cost before generating. Edit this exact image. ")
prompts = {}
prompts["b05_start"] = START_HDR + beats["b05"]["image_prompt_en"]
prompts["b10_start"] = START_HDR + beats["b10"]["image_prompt_en"]
prompts["b05_end"] = (END_HDR + "Keep Linh, the shore rocks, the palette, the painterly semi-realistic matte painting style, "
                     "framing and all other elements identical. Change only this delta: "
                     "Same scene a few seconds later: the tide-host has advanced closer, the lead boat larger in the middle of the frame, "
                     "banners blown further right, the near fog bank shifted right, the shore torch leaning; Linh, the shore rocks and the palette unchanged.")
prompts["b10_end"] = (END_HDR + "Keep Linh, her boat, her raised jade shell, the palette, the painterly semi-realistic matte painting style, "
                     "framing and all other elements identical. Change only this delta: "
                     "Same scene a beat later: the fireball has expanded to fill the center-right, the two thrown figures are higher and further right mid-arc, "
                     "burning arrows are now landing on the lead boat's deck, more smoke columns; Linh, her boat and her raised jade shell unchanged.")
# b01_bg: b01 prompt WITHOUT Linh (empty spot foreground right), elder silhouettes stay
b01p = beats["b01"]["image_prompt_en"]
old = ("foreground right, 15-year-old girl Linh (black chin-length bob, white t-shirt, dark rolled jeans, canvas crossbody bag) "
       "leaning still over the shell, its jade-green glow #2fbfa5 lighting her hands and chin;")
new = ("foreground right is a completely empty spot (no person, no figure, no silhouette in the foreground at all) "
       "where a girl will be composited later in post, the floor in front of that empty spot kept clear and unobstructed, "
       "the shell's jade-green glow #2fbfa5 pooling faintly on the table edge;")
assert old in b01p, "b01 Linh clause not found verbatim"
prompts["b01_bg"] = BG_HDR + b01p.replace(old, new) + " Absolutely no people in the foreground; only distant blurred elder silhouettes in the dark background."
# b01_linh draft (used ONLY if the editor offers a native transparent/layer path; see NOTES)
prompts["b01_linh"] = ("Use Nano Banana 3 to create ONE single image only, native 2K, 16:9, Linh alone and nothing else in the frame, "
                       "on a fully transparent background (RGBA alpha). Tell me the credit cost before generating. "
                       "Use the attached character sheet (linh_sheet.png) for her face, hair and clothes only; "
                       "the picture STYLE is painterly semi-realistic matte painting, NOT ink-wash. "
                       "A 15-year-old girl Linh (black chin-length bob, white short-sleeve t-shirt, dark rolled jeans, canvas crossbody bag) "
                       "at foreground right in a three-quarter leaning pose, leaning still forward as if over a low table, head bowed looking down "
                       "at her open hands held low in front of her, the jade-green glow #2fbfa5 from below lighting her hands and chin. "
                       "Her whole figure fully visible with clean edges over the transparent background; no table, no scenery, no ground shadow, "
                       "no background elements of any kind, transparent alpha only, no text, no letters, no watermark.")
for name, text in prompts.items():
    (lane / f"prompt_{name}.txt").write_text(text, encoding="utf-8")
    print("prompt", name, len(text))
print("OK")
