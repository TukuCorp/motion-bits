import pathlib, json, shutil
root = pathlib.Path("C:/Users/tukum/Downloads/motion-bits")
lane = root / "productions/tuong-gioi-storyboard/v11/pilot/lanes/v11pnb3"
data = json.loads((root / "productions/tuong-gioi-storyboard/v11/beats-v11.json").read_text(encoding="utf-8"))
beats = {b["id"]: b for b in data["beats"]}
STYLE_LOCK = "Painterly semi-realistic matte painting, visible oil brush texture, near-black shadows with one warm or cold light source, cold teal fog, big simple readable shapes, no text, no letters, no watermark."
assert beats["b11"]["start_frame_prompt_en"].startswith(STYLE_LOCK)
assert beats["b07"]["start_frame_prompt_en"].startswith(STYLE_LOCK)

SIMPLE = " Keep every shape big, simple and readable for animation, no fine noise, no grain detail, no busy texture."
START_TAIL = " Use Nano Banana 3 to create ONE single image only, native 2K, 16:9. Tell me the credit cost before generating. Use the attached character sheet (linh_sheet.png) for Linh's face, hair and clothes only; the picture STYLE comes from this prompt."
END_HDR = STYLE_LOCK + " Use Nano Banana 3 to EDIT the first attached image (the approved start frame) and create ONE edited image only, native 2K, 16:9, same framing and size. Tell me the credit cost before generating. Edit this exact image."

prompts = {}

# b11 start: verbatim start_frame_prompt_en + scale/mid-action reinforcement (R2/R3/R6)
prompts["b11_start"] = (
    beats["b11"]["start_frame_prompt_en"] + START_TAIL +
    " IMPORTANT SCALE AND POSES: Linh is LARGE and clearly readable, about 18 to 22 percent of the frame height, standing on the cracked rock spine at the LEFT THIRD in the foreground, full body in 3/4 right view with her face clearly readable looking toward the clash, shell raised overhead in both hands; she is NOT tiny, NOT a back view and NOT a small dot in the centre. Both gods are caught MID-WIND-UP: screen-left Sơn Tinh leans back with his throwing arm drawn back hoisting the whole boulder overhead, and screen-right Thủy Tinh leans back with one arm drawn back coiling the wave; the boulder is whole in his hands, the wave is coiled and unbroken, and one cold storm light lights the sky." + SIMPLE
)

# b11 end: delta verbatim + keep sentence verbatim + large-aftermath amplification for R4 changed>=0.15
prompts["b11_end"] = (
    END_HDR + " Change only this delta: " + beats["b11"]["end_frame_delta_en"] +
    " Keep the camera, the valley layout, the palette and Linh's identity unchanged." +
    " Make the aftermath LARGE and unmistakable across the centre of the frame, not a minimal edit: the whole boulder is gone from Sơn Tinh's hands and shattered into big falling debris arcs filling the centre sky, a newly risen jagged rock wall now stands tall at mid-valley splitting the dragon wave white in two, Thủy Tinh recoils back on the broken wave screen-right with spray bursting white, Sơn Tinh recoils from his throw screen-left, and Linh has clearly moved screen-right along the rock spine still facing 3/4 right with the shell raised overhead streaming jade light; rain, spray and broken rock fall all around the gap." + SIMPLE
)

# b07 start: verbatim + reinforcement
prompts["b07_start"] = (
    beats["b07"]["start_frame_prompt_en"] + START_TAIL +
    " IMPORTANT SCALE AND POSES: Linh is LARGE and clearly readable, about 32 to 35 percent of the frame height, at the LEFT-CENTER foreground braced low behind Thạch Sanh in 3/4 right view with her face clearly readable looking up toward Chằn Tinh, both hands clutching the glowing shell bag at her chest; she is NOT tiny and NOT a back view. Thạch Sanh upper centre is MID-WIND-UP leaning back with his axe drawn back over his shoulder ready to strike, and Chằn Tinh screen-right is REARING UP mid-action with fire-wreathed coils lunging toward him; every body is mid-action, nobody stands still." + SIMPLE
)

prompts["b07_end"] = (
    END_HDR + " Change only this delta: " + beats["b07"]["end_frame_delta_en"] +
    " Keep the camera, the valley layout, the palette and Linh's identity unchanged." +
    " Make the aftermath LARGE and unmistakable, not a minimal edit: the serpent's big fire-wreathed coils are thrown back smoking across the whole right half with sparks raining down through thick smoke, Thạch Sanh has clearly moved and landed crouched at centre-frame with axe lowered shielding the gap, Linh has clearly pushed up and moved screen-right toward the cave-mouth light with her face still 3/4 right and readable and the shell gripped at her chest, and Lý Thông presses flat behind the pillar lower screen-right as embers and smoke fill the cave mouth." + SIMPLE
)

for name, text in prompts.items():
    assert text.startswith(STYLE_LOCK), name
    (lane / f"prompt_{name}.txt").write_text(text, encoding="utf-8")
    print("prompt", name, len(text))

balance_py = '''import sys, json
sys.path.insert(0, r"C:/Users/tukum/Downloads/motion-bits/productions/tuong-gioi-storyboard/v11/pilot/lanes/v11pnb3")
import run_nb3
tab = sys.argv[1]
label = sys.argv[2] if len(sys.argv)>2 else "balance"
res = run_nb3.step(tab, "balance", 120000)
print("BALANCE_RESULT", json.dumps(res)[:3000])
print("BALANCE_VALUE", run_nb3.dig(res,"balance"))
with open(r"C:/Users/tukum/Downloads/motion-bits/productions/tuong-gioi-storyboard/v11/pilot/lanes/v11pnb3/balance_log.jsonl","a",encoding="utf-8") as f:
    f.write(json.dumps({"label":label,"balance":run_nb3.dig(res,"balance"),"snippet":run_nb3.dig(res,"snippet"),"url":run_nb3.dig(res,"url")})+"\\n")
'''
(lane / "balance.py").write_text(balance_py, encoding="utf-8")
print("balance.py written")

ac = root / "activeContext.md"
if ac.exists():
    txt = ac.read_text(encoding="utf-8")
    marker = "## 2026-12-11 — v11pnb3 pilot keyframes (NB3, 0 cr)"
    if marker not in txt:
        section = "\n\n" + marker + """
- [x] Read brief v11pnb3, beats b07+b11, workflow sections 0/1/3, v10pnb3 driver+NOTES, pose_check.py
- [x] Setup lane v11/pilot/lanes/v11pnb3 (copied v10 driver), prompts, linh_sheet copied to Temp
- [ ] Open ONE Helium tab (/u/1), balance before
- [ ] b11_start (FIRST), b11_end edit; pose_check OK changed 0.15-0.35
- [ ] b07_start, b07_end edit; pose_check OK changed 0.15-0.35
- [ ] sheet.png inspection (Linh height/position/face measured), NOTES.md, balance after = before
- [ ] Close tab in finally; hc send t1m0 report-back as last action

### Results (v11pnb3)
- pending
"""
        ac.write_text(txt.rstrip() + section + "\n", encoding="utf-8")
        print("activeContext updated")
print("OK")
