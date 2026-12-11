import pathlib, json
root = pathlib.Path("C:/Users/tukum/Downloads/motion-bits")
lane = root / "productions/tuong-gioi-storyboard/v11/pilot/lanes/v11pnb3"
data = json.loads((root / "productions/tuong-gioi-storyboard/v11/beats-v11.json").read_text(encoding="utf-8"))
beats = {b["id"]: b for b in data["beats"]}
SIMPLE = " Keep every shape big, simple and readable for animation, no fine noise, no grain detail, no busy texture."
START_TAIL = " Use Nano Banana 3 to create ONE single image only, native 2K, 16:9. Tell me the credit cost before generating. Use the attached character sheet (linh_sheet.png) for Linh's face, hair and clothes only; the picture STYLE comes from this prompt."
text = (
    beats["b11"]["start_frame_prompt_en"] + START_TAIL +
    " CRITICAL SCALE AND FACING: the two gods fill most of the frame height and tower over Linh. Linh is a SMALL mid-ground figure on the cracked rock spine at the left third, her WHOLE body about 22 percent of the frame height, roughly one quarter the height of either god: feet at about 82 percent down the frame, top of head at about 60 percent down. She stands SIDE-ON to camera facing screen-right toward the clash, in clear 3/4 right view, so camera sees her face in 3/4 profile looking up and right, face readable, front of her white t-shirt partly visible, shell glowing overhead in both raised hands; absolutely NOT her back, NOT back of head to camera, NOT a back view. She is not a large foreground figure and not close to camera. Both gods MID-WIND-UP, fully inside frame: screen-left Sơn Tinh leans back hoisting the WHOLE boulder overhead fully visible inside the top edge, screen-right Thủy Tinh leans back with one arm drawn back coiling the dragon wave; wave coiled unbroken, one cold storm light." + SIMPLE
)
(lane / "prompt_b11_start_retry2.txt").write_text(text, encoding="utf-8")
print(len(text))
