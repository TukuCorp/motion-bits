#!/usr/bin/env python3
"""Build film/frames.jpg: a labelled 1600 px wide contact sheet of the 9 takes' start frames
and, where an end frame exists (t03, t05-t09), the start/end pair side by side."""
from __future__ import annotations

import json
from pathlib import Path

from PIL import Image, ImageDraw, ImageFont

FILM = Path(__file__).resolve().parent
W = 1600
MARGIN = 24
GAP = 16
COLS = 3
COLS_W = (W - 2 * MARGIN - (COLS - 1) * GAP) // COLS  # 506
PAIR_GAP = 8
HALF_W = (COLS_W - PAIR_GAP) // 2
IMG_H = round(COLS_W * 9 / 16)          # single frame 285
HALF_H = round(HALF_W * 9 / 16)         # paired frame 140
LABEL_H = 96

BG = (16, 20, 25)
CELL = (26, 32, 39)
AMBER = (240, 161, 60)
TEAL = (120, 190, 196)
CREAM = (240, 234, 220)
MUTED = (164, 176, 180)
RED = (214, 96, 72)


def font(name: str, size: int):
    for cand in (Path("C:/Windows/Fonts") / name, Path("C:/Windows/Fonts/segoeui.ttf")):
        if cand.is_file():
            try:
                return ImageFont.truetype(str(cand), size)
            except Exception:
                pass
    return ImageFont.load_default()


def wrap(draw, text, fnt, max_w):
    words, lines, line = text.split(), [], ""
    for w in words:
        trial = (line + " " + w).strip()
        if draw.textlength(trial, font=fnt) <= max_w:
            line = trial
        else:
            if line:
                lines.append(line)
            line = w
    if line:
        lines.append(line)
    return lines


def fit_cover(im: Image.Image, w: int, h: int) -> Image.Image:
    im = im.convert("RGB")
    sw, sh = im.size
    scale = max(w / sw, h / sh)
    nw, nh = round(sw * scale), round(sh * scale)
    im = im.resize((nw, nh), Image.LANCZOS)
    left, top = (nw - w) // 2, (nh - h) // 2
    return im.crop((left, top, left + w, top + h))


def main():
    takes = json.loads((FILM / "takes.json").read_text(encoding="utf-8"))
    edl = json.loads((FILM / "edl.json").read_text(encoding="utf-8"))
    cut_by_id = {c["id"]: c for c in edl["cuts"]}
    items = takes["takes"]
    rows = (len(items) + COLS - 1) // COLS
    header_h = 104
    H = header_h + rows * (IMG_H + LABEL_H + 18) + 40

    sheet = Image.new("RGB", (W, H), BG)
    d = ImageDraw.Draw(sheet)
    f_head = font("segoeuib.ttf", 30)
    f_sub = font("segoeui.ttf", 15)
    f_badge = font("segoeuib.ttf", 16)
    f_title = font("segoeuib.ttf", 19)
    f_line = font("segoeui.ttf", 14)
    f_meta = font("segoeui.ttf", 13)
    f_tag = font("segoeuib.ttf", 11)

    d.rectangle((0, 0, W, 6), fill=AMBER)
    d.text((MARGIN, 20), "NƯỚC DÂNG, NÚI CAO — stfa start + end frames", font=f_head, fill=CREAM)
    d.text((MARGIN, 60),
           "9 takes: 8 new + paid pilot  ·  1920x1080  ·  depth staging: ochre Sơn Tinh left / teal-black Thủy Tinh right  ·  "
           f"plan {edl['meta']['planned_duration_s']:.2f} s, {len(edl['cuts'])} cuts  ·  sheet 1600 px",
           font=f_sub, fill=MUTED)
    d.line((MARGIN, 88, W - MARGIN, 88), fill=(70, 84, 92), width=1)

    for i, t in enumerate(items):
        col, row = i % COLS, i // COLS
        x = MARGIN + col * (COLS_W + GAP)
        y = header_h + row * (IMG_H + LABEL_H + 18)
        d.rectangle((x, y, x + COLS_W - 1, y + IMG_H + LABEL_H + 12), fill=CELL)
        sp = FILM / t["start_frame"]
        if sp.is_file():
            if t.get("end_frame"):
                thumb = fit_cover(Image.open(sp), HALF_W, HALF_H)
                sheet.paste(thumb, (x, y))
                d.rectangle((x + 4, y + 4, x + 52, y + 20), fill=(0, 0, 0))
                d.text((x + 8, y + 6), "START", font=f_tag, fill=AMBER)
                ep = FILM / t["end_frame"]
                if ep.is_file():
                    thumb2 = fit_cover(Image.open(ep), HALF_W, HALF_H)
                    sheet.paste(thumb2, (x + HALF_W + PAIR_GAP, y))
                    d.rectangle((x + HALF_W + PAIR_GAP + 4, y + 4, x + HALF_W + PAIR_GAP + 40, y + 20), fill=(0, 0, 0))
                    d.text((x + HALF_W + PAIR_GAP + 8, y + 6), "END", font=f_tag, fill=TEAL)
                else:
                    d.rectangle((x + HALF_W + PAIR_GAP, y, x + COLS_W - 1, y + HALF_H - 1), fill=(40, 18, 18))
                    d.text((x + HALF_W + 20, y + 50), "MISSING END", font=f_title, fill=RED)
                # strip below the pair keeps the cell height readable
                d.rectangle((x, y + HALF_H + 2, x + COLS_W - 1, y + IMG_H - 1), fill=(20, 25, 31))
                d.text((x + 12, y + HALF_H + 14), "camera start → end:", font=f_line, fill=MUTED)
                cam_end = t.get("camera", "")
                for j, ln in enumerate(wrap(d, cam_end, f_line, COLS_W - 24)[:4]):
                    d.text((x + 12, y + HALF_H + 32 + j * 17), ln, font=f_line, fill=TEAL)
            else:
                thumb = fit_cover(Image.open(sp), COLS_W, IMG_H)
                sheet.paste(thumb, (x, y))
        else:
            d.rectangle((x, y, x + COLS_W - 1, y + IMG_H - 1), fill=(40, 18, 18))
            d.text((x + 16, y + 120), "MISSING FRAME", font=f_title, fill=RED)

        badge = f"{t['id'].upper()} · {t['exchange'].upper()} · ENERGY {t['energy']}"
        if t.get("pilot"):
            badge += " · PAID PILOT"
        bw = int(d.textlength(badge, font=f_badge)) + 20
        d.rectangle((x + 8, y + IMG_H + 14, x + 8 + bw, y + IMG_H + 40), fill=(12, 16, 20))
        d.rectangle((x + 8, y + IMG_H + 40, x + 8 + bw, y + IMG_H + 43), fill=AMBER if not t.get("pilot") else TEAL)
        d.text((x + 18, y + IMG_H + 18), badge, font=f_badge, fill=AMBER if not t.get("pilot") else TEAL)

        ty = y + IMG_H + 50
        d.text((x + 12, ty), f"{t['title']} — {t.get('status', 'planned')}", font=f_title, fill=CREAM)
        ty += 26
        pins = [cut_by_id[cid]["punch_in"] for cid in t["cuts"]]
        pin_txt = "/".join(f"{p:.2f}" for p in pins)
        meta_txt = (f"usable {t['planned_usable_seconds']:.2f} s · {len(t['cuts'])} cuts · punch-in {pin_txt}x · "
                    f"end frame: {'yes' if t.get('end_frame') else 'none'}")
        d.text((x + 12, y + IMG_H + LABEL_H + 2 - 20), meta_txt, font=f_meta, fill=MUTED)

    out = FILM / "frames.jpg"
    sheet.save(out, quality=92, optimize=True)
    print(f"Wrote {out} ({sheet.size[0]}x{sheet.size[1]}, {out.stat().st_size} bytes)")


if __name__ == "__main__":
    main()
