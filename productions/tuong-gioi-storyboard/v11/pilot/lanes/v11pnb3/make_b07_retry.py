import pathlib, json
root = pathlib.Path("C:/Users/tukum/Downloads/motion-bits")
lane = root / "productions/tuong-gioi-storyboard/v11/pilot/lanes/v11pnb3"
data = json.loads((root / "productions/tuong-gioi-storyboard/v11/beats-v11.json").read_text(encoding="utf-8"))
beats = {b["id"]: b for b in data["beats"]}
SIMPLE = " Keep every shape big, simple and readable for animation, no fine noise, no grain detail, no busy texture."
START_TAIL = " Use Nano Banana 3 to create ONE single image only, native 2K, 16:9. Tell me the credit cost before generating. Use the attached character sheet (linh_sheet.png) for Linh's face, hair and clothes only; the picture STYLE comes from this prompt."
text = (
    beats["b07"]["start_frame_prompt_en"] + START_TAIL +
    " CRITICAL SCALE CORRECTION: Linh is a distant FULL-BODY figure, not a foreground close-up. Her whole body from head to feet is only about 32 percent of the frame height, fully visible head to shoes with nothing cropped at the bottom edge, feet at about 85 percent down the frame and top of head at about 53 percent down, standing at the left-center in the mid-ground braced low behind Thạch Sanh; she is much smaller than the serpent and clearly behind Thạch Sanh, with cave floor visible below her feet. Her face is still in 3/4 right view readable looking up toward Chằn Tinh, both hands clutching the canvas bag with glowing shell at her chest. Thạch Sanh upper centre MID-WIND-UP with axe drawn back over his shoulder leaning back, Chằn Tinh screen-right REARING with fire-wreathed coils lunging, Lý Thông silhouette behind pillar lower screen-right; no stray sword, no extra props, every body mid-action." + SIMPLE
)
(lane / "prompt_b07_start_retry.txt").write_text(text, encoding="utf-8")
print(len(text))
