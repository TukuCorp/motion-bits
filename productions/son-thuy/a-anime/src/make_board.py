"""Build look/board.jpg: one 1920 px wide contact sheet of the a-anime look package.

All labels, colour swatches and captions are drawn in code (Pillow), never inside
generated images. Deterministic layout.
"""
from pathlib import Path

from PIL import Image, ImageDraw, ImageFont

ROOT = Path(__file__).resolve().parent.parent
LOOK = ROOT / "look"
OUT = LOOK / "board.jpg"
W = 1920
M = 28
G = 18
BG = (18, 22, 30)
PANEL = (26, 32, 42)
INK = (236, 228, 212)
SUB = (170, 178, 184)
AMBER = (240, 161, 60)
FONT_DIR = "C:/Windows/Fonts"


def font(name, size):
    for cand in (f"{FONT_DIR}/{name}", f"{FONT_DIR}/segoeui.ttf"):
        try:
            return ImageFont.truetype(cand, size)
        except OSError:
            continue
    return ImageFont.load_default()


def fit(path, w, h):
    return Image.open(path).convert("RGB").resize((w, h), Image.Resampling.LANCZOS)


def wrap(draw, text, fnt, max_w, max_lines=2):
    words, lines, cur = text.split(), [], ""
    for w in words:
        test = (cur + " " + w).strip()
        if draw.textlength(test, font=fnt) > max_w and cur:
            lines.append(cur)
            cur = w
        else:
            cur = test
    if cur:
        lines.append(cur)
    if len(lines) > max_lines:
        lines = lines[:max_lines - 1] + [" ".join(lines[max_lines - 1:])]
    return lines


def main():
    inner = W - 2 * M
    title_f = font("segoeuib.ttf", 44)
    sub_f = font("segoeui.ttf", 21)
    lab_f = font("segoeuib.ttf", 23)
    cap_f = font("segoeui.ttf", 17)
    small_f = font("segoeui.ttf", 16)
    tiny_f = font("segoeui.ttf", 14.5)
    LAB_H = 76

    # ---- rectangles
    style_w = 1244
    side_w = inner - style_w - G
    style_h = round(style_w * 9 / 16)
    loc_h = round(side_w * 9 / 16)
    sheet_w = (inner - G) // 2
    sheet_h = round(sheet_w * 9 / 16)
    hero_w = (inner - 2 * G) // 3
    hero_h = round(hero_w * 9 / 16)

    y_head = M
    y1 = y_head + 108
    y1_lab = y1 + style_h + 10
    y2 = y1_lab + LAB_H
    y2_lab = y2 + sheet_h + 10
    y3 = y2_lab + LAB_H
    y3_lab = y3 + hero_h + 10
    y_foot = y3_lab + LAB_H + 8
    H = y_foot + 46

    board = Image.new("RGB", (W, H), BG)
    d = ImageDraw.Draw(board)

    # ---- header
    d.rectangle([M, y_head + 6, M + 10, y_head + 68], fill=AMBER)
    d.text((M + 26, y_head), "SƠN TINH vs THỦY TINH — lane a-anime", font=title_f, fill=INK)
    d.text((M + 28, y_head + 58),
           "Phase 1 look board · theatrical cel-paint action anime · Bronze-Age Văn Lang · 16:9 1080p24 · 77.5 s · style, character sheets, battlefield master, three hero frames",
           font=sub_f, fill=SUB)

    # ---- row 1: style + location + sidebar
    x_side = M + style_w + G
    board.paste(fit(LOOK / "style.png", style_w, style_h), (M, y1))
    board.paste(fit(LOOK / "location.png", side_w, loc_h), (x_side, y1))
    d.text((M, y1_lab), "STYLE — look/style.png", font=lab_f, fill=AMBER)
    d.text((M + 310, y1_lab + 3), "winner of two candidates (A beat B on storm-teal + amber colour script, curl wave, lightning and action energy)",
           font=cap_f, fill=SUB)
    d.text((x_side, y1_lab + 4), "BATTLEFIELD MASTER — look/location.png", font=lab_f, fill=AMBER)
    d.text((x_side, y1_lab + 32), "Phong Châu delta: karst tiers left, flood river right, bronze drum dais, no people", font=cap_f, fill=SUB)

    # sidebar notes panel from under location down to the style image bottom
    sy = y1 + loc_h + G
    ph = y1 + style_h - sy
    d.rounded_rectangle([x_side, sy, x_side + side_w, sy + ph], radius=10, fill=PANEL)
    tx, ty = x_side + 18, sy + 10
    d.text((tx, ty), "LOOK NOTES", font=lab_f, fill=AMBER)
    ty += 30
    notes = [
        "Craft: crisp variable-weight ink line; flat two-tone cel",
        "shadows with hard edges; bright rim light; gouache skies.",
        "Colour script per exchange:",
        "  prologue / E1  amber dusk  #f0a13c #e07a45",
        "  E2             amber bleeding into storm teal",
        "  E3 / E4        storm teal  #12262e #1d3a42 #5f7471",
        "  E5             white-out   #ffffff + #b03a2e",
        "  closing        amber dusk with a strip of teal",
        "Grammar: smears between held keys, two-colour impact",
        "frames, debris cubes, water ribbons with volume, speed",
        "ramps threes → ones. No heat-haze or displacement warps.",
    ]
    for line in notes:
        d.text((tx, ty), line, font=small_f, fill=INK if not line.startswith("  ") else SUB)
        ty += 19
    ty += 4
    sw = ["#f0a13c", "#e07a45", "#12262e", "#1d3a42", "#5f7471", "#b8c4c2", "#ffffff", "#b03a2e"]
    for i, hx in enumerate(sw):
        col = tuple(int(hx[j:j + 2], 16) for j in (1, 3, 5))
        d.rounded_rectangle([tx + i * 56, ty, tx + i * 56 + 46, ty + 21], radius=4, fill=col, outline=SUB)
    ty += 29
    d.text((tx, ty), "captions (code, ≤3): Phong Châu — đời Hùng Vương thứ mười tám ·", font=tiny_f, fill=SUB)
    d.text((tx, ty + 18), "Nước dâng bao nhiêu, · …núi cao bấy nhiêu.", font=tiny_f, fill=SUB)

    # ---- row 2: character sheets
    xs = [M, M + sheet_w + G]
    for x, path, name, info in [
        (xs[0], LOOK / "son-tinh.png", "SƠN TINH — look/son-tinh.png",
         "Mountain lord · earth, ochre, stone, trees · plain dark-wood staff · front, 3/4, profile, fighting pose, face close-up"),
        (xs[1], LOOK / "thuy-tinh.png", "THỦY TINH — look/thuy-tinh.png",
         "Water lord · teal, storm, foam · no armour, no weapon, empty hands · front, 3/4, profile, fighting pose, face close-up"),
    ]:
        board.paste(fit(path, sheet_w, sheet_h), (x, y2))
        d.text((x, y2_lab), name, font=lab_f, fill=AMBER)
        d.text((x, y2_lab + 31), info, font=cap_f, fill=SUB)

    # ---- row 3: hero frames
    heroes = [
        ("HERO 1 — look/hero-1.png", "The opening clash (E1, amber dusk): staff and karst shield vs the thrown river — both fighters in contact"),
        ("HERO 2 — look/hero-2.png", "The biggest moment (E2, delta crossing): inside the barrel wave — Son Tinh up falling rock cubes, Thuy Tinh on the water wall"),
        ("HERO 3 — look/hero-3.png", "The close detail (E5, white-out): Son Tinh’s eyes hold the reflected wave before the summit finisher"),
    ]
    for i, (title, info) in enumerate(heroes):
        x = M + i * (hero_w + G)
        board.paste(fit(LOOK / f"hero-{i + 1}.png", hero_w, hero_h), (x, y3))
        d.text((x, y3_lab), title, font=lab_f, fill=AMBER)
        for k, ln in enumerate(wrap(d, info, cap_f, hero_w, 2)):
            d.text((x, y3_lab + 31 + k * 21), ln, font=cap_f, fill=SUB)

    # ---- footer
    d.line([M, y_foot - 10, W - M, y_foot - 10], fill=(60, 70, 82), width=2)
    d.text((M, y_foot),
           "a-anime · phase 1 look package · every image opened and judged · generated with Nano Banana 3 (free), no credits spent · no text inside generated images · 2026-12-19",
           font=small_f, fill=SUB)

    board.save(OUT, quality=92)
    print(OUT, board.size)


if __name__ == "__main__":
    main()
