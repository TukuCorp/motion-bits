"""Assemble identity_sheet.png: linh_sheet + 6 keyframes + 2x face crops, 4x4 grid of 480x270 tiles (1920x1080)."""
import cv2
import numpy as np
from pathlib import Path

LANE = Path(__file__).resolve().parent
TW, TH = 480, 270

FACES = {
    "v7_03_start": (500, 200, 1000, 650),
    "v7_03_end": (480, 180, 980, 620),
    "v7_05_start": (180, 280, 580, 680),
    "v7_05_end": (210, 310, 610, 710),
    "v7_06_start": (460, 220, 820, 600),
    "v7_06_end": (380, 360, 780, 760),
}


def tile(path):
    im = cv2.imread(str(path))
    return cv2.resize(im, (TW, TH), interpolation=cv2.INTER_LANCZOS4)


def face_tile(path, box):
    im = cv2.imread(str(path))
    x0, y0, x1, y1 = box
    crop = im[y0:y1, x0:x1]
    h, w = crop.shape[:2]
    target = TW / TH
    if w / h < target:
        nh = int(w / target)
        y = (h - nh) // 2
        crop = crop[y:y + nh, :]
    else:
        nw = int(h * target)
        x = (w - nw) // 2
        crop = crop[:, x:x + nw]
    return cv2.resize(crop, (TW, TH), interpolation=cv2.INTER_LANCZOS4)


def label(img, text):
    cv2.rectangle(img, (0, TH - 26), (TW, TH), (20, 20, 20), -1)
    cv2.putText(img, text, (8, TH - 8), cv2.FONT_HERSHEY_SIMPLEX, 0.55, (255, 255, 255), 1, cv2.LINE_AA)
    return img


tiles = []
tiles.append(label(tile(LANE / "linh_sheet.png"), "linh_sheet"))
for beat in ("v7_03", "v7_05", "v7_06"):
    for kind in ("start", "end"):
        name = f"{beat}_{kind}"
        tiles.append(label(tile(LANE / f"{name}.png"), name))
        tiles.append(label(face_tile(LANE / f"{name}.png", FACES[name]), f"face2x {name}"))
# order: sheet, 03s,03s_face,03e,03e_face, 05s,... -> rearranged below into beat rows
by_name = {}
labels = ["linh_sheet"]
for beat in ("v7_03", "v7_05", "v7_06"):
    for kind in ("start", "end"):
        labels.append(f"{beat}_{kind}")
        labels.append(f"face2x {beat}_{kind}")
# tiles were built in label order? rebuild explicitly:
order = [
    "linh_sheet",
    "v7_03_start", "v7_03_end", "face2x v7_03_start",
    "face2x v7_03_end", "v7_05_start", "v7_05_end", "face2x v7_05_start",
    "face2x v7_05_end", "v7_06_start", "v7_06_end", "face2x v7_06_start",
    "face2x v7_06_end",
]
built = {}
built["linh_sheet"] = label(tile(LANE / "linh_sheet.png"), "linh_sheet")
for beat in ("v7_03", "v7_05", "v7_06"):
    for kind in ("start", "end"):
        n = f"{beat}_{kind}"
        built[n] = label(tile(LANE / f"{n}.png"), n)
        built[f"face2x {n}"] = label(face_tile(LANE / f"{n}.png", FACES[n]), f"face2x {n}")

canvas = np.full((TH * 4, TW * 4, 3), 30, dtype=np.uint8)
for i, name in enumerate(order):
    r, c = divmod(i, 4)
    canvas[r * TH:(r + 1) * TH, c * TW:(c + 1) * TW] = built[name]
out = LANE / "identity_sheet.png"
cv2.imwrite(str(out), canvas)
print(out, canvas.shape)
