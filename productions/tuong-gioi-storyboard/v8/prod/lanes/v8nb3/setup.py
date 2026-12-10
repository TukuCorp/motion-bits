import pathlib, shutil, json
root = pathlib.Path("C:/Users/tukum/Downloads/motion-bits")
lane = root / "productions/tuong-gioi-storyboard/v8/prod/lanes/v8nb3"
frames = root / "productions/tuong-gioi-storyboard/v8/prod/frames"
temp = pathlib.Path("C:/Users/tukum/AppData/Local/Temp")
lane.mkdir(parents=True, exist_ok=True); frames.mkdir(parents=True, exist_ok=True)
# copy driver + runner (read-only refs)
src_js = root / "productions/tuong-gioi-storyboard/v7/lanes/v7bible/nb3_drive.js"
src_py = root / "productions/tuong-gioi-storyboard/v7/lanes/v7bible/run_nb3.py"
shutil.copy2(src_js, lane / "nb3_drive.js")
txt = src_py.read_text(encoding="utf-8")
txt = txt.replace("v7bible lane driver", "v8nb3 lane driver (adapted from v7bible)")
(lane / "run_nb3.py").write_text(txt, encoding="utf-8")
# verify ready-fix + cost guard present
js = (lane/"nb3_drive.js").read_text(encoding="utf-8")
assert 'Open image in editor' in js and 'isVisible' in js, "visible check missing"
assert 'Reject' in js and 'creditCost' in js, "cost guard missing"
print("driver copied, visible-ready + Reject guard found")
# refs to Temp
b12 = root / "productions/tuong-gioi-storyboard/panels/ink/b12.png"
linh = root / "productions/tuong-gioi-storyboard/v7/lanes/v7bible/linh_sheet.png"
shutil.copy2(b12, temp / "b12.png")
shutil.copy2(linh, temp / "linh_sheet.png")
print("temp refs:", (temp/"b12.png").exists(), (temp/"linh_sheet.png").exists())
# extract prompts
data = json.loads((root/"productions/tuong-gioi-storyboard/v8/prod/shots-v8.json").read_text(encoding="utf-8"))
shots = {s["id"]: s for s in data["shots"]}
scope_start = ["s01","s04","s06","s07","s08","s09a","s09b","s10"]
scope_end = ["s01","s04","s06","s07","s08","s09a","s09b"]
for sid in scope_start:
    p = shots[sid].get("nb3_start_prompt")
    assert p, sid
    (lane / f"prompt_{sid}_start.txt").write_text(p, encoding="utf-8")
    print(sid+"_start", len(p))
for sid in scope_end:
    p = shots[sid].get("nb3_end_prompt")
    assert p, sid
    (lane / f"prompt_{sid}_end.txt").write_text(p, encoding="utf-8")
    print(sid+"_end", len(p))
print("OK")
