import pathlib, json
root = pathlib.Path("C:/Users/tukum/Downloads/motion-bits")
lane = root / "productions/tuong-gioi-storyboard/v11/pilot/lanes/v11pnb3"
data = json.loads((root / "productions/tuong-gioi-storyboard/v11/beats-v11.json").read_text(encoding="utf-8"))
beats = {b["id"]: b for b in data["beats"]}
SIMPLE = " Keep every shape big, simple and readable for animation, no fine noise, no grain detail, no busy texture."
START_TAIL = " Use Nano Banana 3 to create ONE single image only, native 2K, 16:9. Tell me the credit cost before generating. Use the attached character sheet (linh_sheet.png) for Linh's face, hair and clothes only; the picture STYLE comes from this prompt."
text = (
    beats["b11"]["start_frame_prompt_en"] + START_TAIL +
    " CRITICAL SCALE CORRECTION: the two gods fill most of the frame height and tower over Linh. Linh is a SMALL mid-ground figure in the distance on the cracked rock spine at the left third, her WHOLE body only about 18 percent of the frame height, roughly one quarter the height of either god: her feet stand at about 78 percent down the frame and the top of her head reaches only to about 60 percent down, with most of the frame above and around her filled by the gods, wave and sky. She is still in 3/4 right view with her face turned readable toward the clash and the jade shell glowing overhead in both hands, but she must NOT be a large foreground figure, NOT close to camera, and NOT cropped large at the bottom of the frame. Both gods are caught MID-WIND-UP: screen-left Sơn Tinh leans back with his throwing arm drawn back hoisting the whole boulder overhead, screen-right Thủy Tinh leans back with one arm drawn back coiling the wave; boulder whole, wave coiled and unbroken, one cold storm light." + SIMPLE
)
(lane / "prompt_b11_start_retry.txt").write_text(text, encoding="utf-8")
print(len(text))
