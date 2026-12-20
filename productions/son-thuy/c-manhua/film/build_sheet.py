#!/usr/bin/env python3
"""Build film/frames.jpg: labelled contact sheet of the new takes' start + end frames, 1600 px wide (brief3-camera)."""
from __future__ import annotations

import json
import sys
from pathlib import Path

from PIL import Image, ImageDraw, ImageFont

FILM = Path(__file__).resolve().parent
LANE = FILM.parent
W, M, G = 1600, 14, 14
COLS = 2
TW, TH = 377, 212
LABEL_H = 86
HEADER_H = 88
ROW_H = TH + LABEL_H + G
BG, INK, OCHRE, TEAL, RED = (244, 238, 226), (24, 20, 18), (176, 98, 36), (22, 82, 92), (170, 40, 30)


def font(size: int, bold: bool = False):
    for name in (("segoeuib.ttf", "arialbd.ttf") if bold else ("segoeui.ttf", "arial.ttf")):
        p = Path("C:/Windows/Fonts") / name
        if p.is_file():
            return ImageFont.truetype(str(p), size)
    return ImageFont.load_default()


def fit(d, text, max_w, start, bold=False, min_size=10):
    size = start
    while size > min_size and d.textlength(text, font=font(size, bold)) > max_w:
        size -= 1
    return font(size, bold)


def main():
    takes_doc = json.loads((FILM / "takes.json").read_text(encoding="utf-8"))
    takes = [t for t in takes_doc["takes"] if not t.get("pilot")]
    rows = (len(takes) + COLS - 1) // COLS
    H = HEADER_H + rows * ROW_H + M
    sheet = Image.new("RGB", (W, H), BG)
    d = ImageDraw.Draw(sheet)
    d.text((M, 12), "SƠN TINH – THỦY TINH · lane C c-manhua (stfc) · brief3-camera: START → END frames (every take moves)", font=font(22, True), fill=INK)
    d.text((M, 46), "1920x1080 PNGs in film/frames/ · generated fresh with banana.py image from look/style.png + sheets of those in the shot + look/location.png · end frames by --continue edit",
           font=font(13), fill=TEAL)
    d.line([(M, HEADER_H - 8), (W - M, HEADER_H - 8)], fill=(196, 184, 164), width=2)
    for i, t in enumerate(takes):
        col, row = i % COLS, i // COLS
        x = M + col * (2 * TW + 6 + G + M)
        y = HEADER_H + row * ROW_H
        for k, fp in enumerate((t.get("start_frame"), t.get("end_frame"))):
            tx = x + k * (TW + 6)
            p = LANE / str(fp or "")
            if fp and p.is_file():
                im = Image.open(p).convert("RGB").resize((TW, TH), Image.LANCZOS)
                sheet.paste(im, (tx, y))
                d.rectangle([tx, y, tx + TW - 1, y + TH - 1], outline=INK, width=2)
                tag = "START" if k == 0 else "END"
                d.rectangle([tx + 4, y + 4, tx + 62, y + 22], fill=(12, 9, 8))
                d.text((tx + 8, y + 5), tag, font=font(13, True), fill=(246, 238, 222))
            else:
                d.rectangle([tx, y, tx + TW - 1, y + TH - 1], outline=RED, width=3)
                d.text((tx + 12, y + TH // 2 - 16), f"MISSING {Path(str(fp)).name if fp else ''}", font=font(20, True), fill=RED)
                d.text((tx + 12, y + TH // 2 + 12), "Nano Banana 3 quota gone (resets ~20 h)", font=font(13), fill=RED)
        ly = y + TH + 5
        head = f"{t['id']} · {t['role']} · {t['exchange']} · move: {t['move']} · {t['screen_direction']} · energy {t['energy']}" + (" · CAMTEST" if t.get("camtest") else "")
        d.text((x + 2, ly), head, font=fit(d, head, 2 * TW + 6, 16, True), fill=OCHRE)
        d.text((x + 2, ly + 21), t["title"], font=fit(d, t["title"], 2 * TW + 6, 13), fill=INK)
        mv = t["move_text"]
        d.text((x + 2, ly + 40), mv, font=fit(d, mv, 2 * TW + 6, 12), fill=TEAL)
        meta = "refs: " + " · ".join(Path(r["file"]).stem for r in t["refs"]) + f" | cuts {', '.join(t['cuts'])} | usable {t['planned_usable_seconds']:.2f} s | credits {t['credits']}" + (f" | {t['status']}" if t.get("status") else "")
        d.text((x + 2, ly + 60), meta, font=fit(d, meta, 2 * TW + 6, 11), fill=(90, 80, 70))
    out = FILM / "frames.jpg"
    sheet.save(out, "JPEG", quality=92, optimize=True)
    have = sum(1 for t in takes for fp in (t.get("start_frame"), t.get("end_frame")) if fp and (LANE / fp).is_file())
    need = sum(1 for t in takes for fp in (t.get("start_frame"), t.get("end_frame")) if fp)
    print(f"wrote {out.relative_to(LANE)} {sheet.size[0]}x{sheet.size[1]} tiles_present={have}/{need}")


if __name__ == "__main__":
    sys.exit(main())
