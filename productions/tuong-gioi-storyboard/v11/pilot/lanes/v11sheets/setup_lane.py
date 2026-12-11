import pathlib, shutil
root = pathlib.Path("C:/Users/tukum/Downloads/motion-bits")
base = root / "productions/tuong-gioi-storyboard"
lane = base / "v11/pilot/lanes/v11sheets"
frames = base / "v11/pilot/frames"
src_lane = base / "v11/pilot/lanes/v11pnb3"
temp = pathlib.Path("C:/Users/tukum/AppData/Local/Temp")
lane.mkdir(parents=True, exist_ok=True)

# preserve old golem pair before superseding frames/
for nm in ("b11_start", "b11_end"):
    shutil.copy2(frames / f"{nm}.png", lane / f"{nm}_golem.png")
    print("kept", lane / f"{nm}_golem.png")

# copy proven driver (nb3_drive.js, run_nb3.py) unedited first; we extend below
for nm in ("nb3_drive.js", "run_nb3.py"):
    shutil.copy2(src_lane / nm, lane / nm)
    print("copied driver", nm)

# Temp anchors with exact basenames used in prompts
shutil.copy2(base / "v9/pilot/frames/b10_end.png", temp / "b10_end.png")
shutil.copy2(base / "v9/pilot/frames/b05_start.png", temp / "b05_start.png")
shutil.copy2(base / "v7/lanes/v7bible/linh_sheet.png", temp / "linh_sheet.png")
print("temp anchors:", [str(temp / n) for n in ("b10_end.png", "b05_start.png", "linh_sheet.png")])

# probe images: 12 distinct downscaled copies with unique names (no generation)
import cv2, numpy as np
probe_dir = temp / "v11sheets_probe"
probe_dir.mkdir(exist_ok=True)
sources = [
    base / "v9/pilot/frames/b10_end.png",
    base / "v9/pilot/frames/b05_start.png",
    base / "v7/lanes/v7bible/linh_sheet.png",
    frames / "b11_start.png",
    frames / "b11_end.png",
    frames / "b07_start.png",
    frames / "b07_end.png",
]
made = []
for i in range(12):
    p = probe_dir / f"probe{i+1:02d}.png"
    src = sources[i % len(sources)]
    img = cv2.imdecode(np.fromfile(str(src), dtype=np.uint8), cv2.IMREAD_COLOR)
    small = cv2.resize(img, (640, 360), interpolation=cv2.INTER_AREA)
    cv2.imwrite(str(p), small)
    made.append(str(p))
print("probe files:", made)
