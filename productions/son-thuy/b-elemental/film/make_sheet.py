"""Compose film/frames.jpg: labelled contact sheet of the 9 take start frames, 1600 px wide.

Run:  python -X utf8 film/make_sheet.py      (from productions/son-thuy/b-elemental)
"""
import json
from pathlib import Path

from PIL import Image, ImageDraw, ImageFont

HERE = Path(__file__).resolve().parent
BASE = HERE.parent
OUT = HERE / "frames.jpg"
W = 1600
PAD = 22
GAP = 14
COLS = 3
BG = (24, 28, 30)
INK = (238, 228, 208)
SUB = (176, 186, 178)
ACCENT = (201, 143, 74)
ICE = (150, 205, 222)


def font(size, bold=False):
    for name in (("segoeuib.ttf" if bold else "segoeui.ttf"),
                 ("arialbd.ttf" if bold else "arial.ttf"),
                 ("tahomabd.ttf" if bold else "tahoma.ttf")):
        try:
            return ImageFont.truetype(name, size)
        except OSError:
            continue
    return ImageFont.load_default()


def fit(d, text, fnt, max_w):
    if d.textlength(text, font=fnt) <= max_w:
        return text
    while text and d.textlength(text + "…", font=fnt) > max_w:
        text = text[:-1]
    return text.rstrip() + "…"


def main():
    takes = json.loads((HERE / "takes.json").read_text(encoding="utf-8"))["takes"]
    edl = json.loads((HERE / "edl.json").read_text(encoding="utf-8"))
    cuts_by_id = {c["id"]: c for c in edl["cuts"]}

    tile_w = (W - 2 * PAD - (COLS - 1) * GAP) // COLS
    tile_h = round(tile_w * 9 / 16)
    cap_h = 92
    header_h = 112
    footer_h = 52
    rows = (len(takes) + COLS - 1) // COLS
    H = header_h + rows * (tile_h + cap_h + GAP) + footer_h + PAD
    img = Image.new("RGB", (W, H), BG)
    d = ImageDraw.Draw(img)

    d.rectangle([0, 0, W, 7], fill=ACCENT)
    d.text((PAD, 22), "SƠN TINH × THỦY TINH — lane stfb (film B: choreography and wit) · stage 1 start frames",
           font=font(31, True), fill=INK)
    d.text((PAD, 68), f"9 takes = 8 new + pilot B · EDL {edl['duration']:.2f} s, {len(edl['cuts'])} cuts, 1920×1080 @ 24 fps · v2 depth staging, travelling camera (brief3) · "
                      "stills S1/S2 are painted cards",
           font=font(17), fill=SUB)

    for i, t in enumerate(takes):
        r, c = divmod(i, COLS)
        x = PAD + c * (tile_w + GAP)
        y = header_h + r * (tile_h + cap_h + GAP)
        p = BASE / t["start_frame"]
        d.rounded_rectangle([x - 3, y - 3, x + tile_w + 3, y + tile_h + 3], radius=8, fill=(58, 64, 64))
        if p.exists():
            im = Image.open(p).convert("RGB").resize((tile_w, tile_h), Image.LANCZOS)
            img.paste(im, (x, y))
        else:
            d.rectangle([x, y, x + tile_w, y + tile_h], fill=(46, 50, 52))
            d.text((x + 16, y + tile_h // 2 - 10), "missing: " + p.name, font=font(20), fill=SUB)
        # order badge
        badge = f"{t['order']:02d}"
        d.rectangle([x, y, x + 42, y + 30], fill=(20, 24, 26))
        d.text((x + 8, y + 4), badge, font=font(19, True), fill=ACCENT)

        # caption block
        cy = y + tile_h + 8
        endtag = "  ·  + end frame" if t.get("end_frame") else ""
        tag = f"{t['id']}  ·  {t['exchange']}  ·  energy {t['energy']}/5  ·  cuts {'+'.join(t['cuts'])}{endtag}"
        d.text((x + 2, cy), fit(d, tag, font(15, True), tile_w - 4), font=font(15, True), fill=ACCENT)
        d.text((x + 2, cy + 21), fit(d, t["title"], font(17, True), tile_w - 4), font=font(17, True), fill=INK)
        d.text((x + 2, cy + 43), fit(d, "cam: " + t["camera"], font(13), tile_w - 4), font=font(13), fill=SUB)
        who = " + ".join(t["characters"])
        dur = sum(cuts_by_id[cid]["dur"] for cid in t["cuts"])
        d.text((x + 2, cy + 61), fit(d, f"{who} · usable {t['planned_usable_s']}s → {dur:.2f}s used", font(13), tile_w - 4),
               font=font(13), fill=SUB)
        if t["role"] == "pilot":
            d.text((x + 2, cy + 77), "paid pilot take B — start frame = B.mp4 frame 0 (upscaled)", font=font(12), fill=ICE)
        if t.get("end_frame"):
            d.text((x + 2, cy + 77), "start + end frame pair → end: " + Path(t["end_frame"]).name, font=font(12), fill=ICE)

    y = H - footer_h - PAD + 14
    d.line([PAD, y - 14, W - PAD, y - 14], fill=(70, 76, 76), width=1)
    d.text((PAD, y), "Each frame was generated fresh from approved refs: Image 1 style.png · sheets of who is in frame · location.png (roles named in film/frames/prompts/).",
           font=font(14), fill=SUB)
    img.save(OUT, quality=90, optimize=True)
    print(f"wrote {OUT} {img.width}x{img.height}")


if __name__ == "__main__":
    main()
