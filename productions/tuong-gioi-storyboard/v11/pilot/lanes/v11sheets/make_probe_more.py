import pathlib, cv2, numpy as np
root = pathlib.Path("C:/Users/tukum/Downloads/motion-bits")
base = root / "productions/tuong-gioi-storyboard"
temp = pathlib.Path("C:/Users/tukum/AppData/Local/Temp/v11sheets_probe")
sources = [
    base / "v9/pilot/frames/b10_end.png",
    base / "v9/pilot/frames/b05_start.png",
    base / "v7/lanes/v7bible/linh_sheet.png",
    base / "v11/pilot/frames/b11_start.png",
]
for i, src in enumerate(sources, start=13):
    p = temp / f"probe{i:02d}.png"
    img = cv2.imdecode(np.fromfile(str(src), dtype=np.uint8), cv2.IMREAD_COLOR)
    small = cv2.resize(img, (640, 360), interpolation=cv2.INTER_AREA)
    cv2.imwrite(str(p), small)
    print(p)
