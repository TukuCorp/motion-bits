"""Build look/board.jpg: one 1920 px wide contact sheet of the c-manhua look assets, labelled in code."""
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont

ROOT = Path(__file__).resolve().parent
OUT = ROOT / "look" / "board.jpg"
W = 1920
M, G = 44, 22
CELL_W = (W - 2 * M - 2 * G) // 3
CELL_H = int(round(CELL_W * 9 / 16))
LABEL_H = 54
HEAD_H = 116

INK = (18, 14, 12)
PAPER = (239, 230, 211)
OCHRE = (201, 138, 60)
TEAL = (36, 110, 124)
CRIMSON = (160, 40, 32)
MUTED = (196, 186, 168)

FONT_DIR = Path("C:/Windows/Fonts")


def font(name, size):
    for cand in (FONT_DIR / name, FONT_DIR / "segoeuib.ttf", FONT_DIR / "arialbd.ttf"):
        if cand.exists():
            return ImageFont.truetype(str(cand), size)
    return ImageFont.load_default()


def fit(im, w, h):
    im = im.convert("RGB")
    k = max(w / im.width, h / im.height)
    nw, nh = int(round(im.width * k)), int(round(im.height * k))
    im = im.resize((nw, nh), Image.Resampling.LANCZOS)
    x0, y0 = (nw - w) // 2, (nh - h) // 2
    return im.crop((x0, y0, x0 + w, y0 + h))


def main():
    rows = [
        ("HERO FRAMES — 1920×1080", [
            ("look/hero-1.png", "HERO 1 · opening clash", "s06 — water whip vs erupting karst slabs", OCHRE),
            ("look/hero-2.png", "HERO 2 · biggest moment", "s20 — mid-air contact, both fighters in contact", CRIMSON),
            ("look/hero-3.png", "HERO 3 · close detail", "s25 — Sơn Tinh crushes the water spear", TEAL),
        ]),
        ("STYLE + LOCATION + SHEET", [
            ("look/style.png", "STYLE — look/style.png", "1990s Hong Kong martial-arts manhua, painted ink", OCHRE),
            ("look/location.png", "BATTLEFIELD MASTER — look/location.png", "Văn Lang delta below Tản Viên, no people", TEAL),
            ("look/son-tinh.png", "SƠN TINH — look/son-tinh.png", "mountain lord · ochre, earth, stone, staff", OCHRE),
        ]),
        ("CHARACTER SHEETS + FILM FACTS", [
            ("look/thuy-tinh.png", "THỦY TINH — look/thuy-tinh.png", "water lord · teal, storm, empty hands", TEAL),
            ("look/my-nuong.png", "MỸ NƯƠNG — look/my-nuong.png", "princess · crimson gold, bronze drum", CRIMSON),
            ("FACTS", "FILM FACTS — c-manhua", "86.0 s · 32 shots · 7 Veo takes · 8 sakuga drawings", INK),
        ]),
    ]
    row_h = CELL_H + LABEL_H
    H = HEAD_H + len(rows) * (row_h + G) + M
    board = Image.new("RGB", (W, H), PAPER)
    d = ImageDraw.Draw(board)

    # header
    d.rectangle((0, 0, W, HEAD_H), fill=INK)
    d.rectangle((M, HEAD_H - 6, M + 520, HEAD_H - 2), fill=OCHRE)
    d.text((M, 20), "SƠN TINH – THỦY TINH  ·  NƯỚC DÂNG, NÚI LÊN", font=font("segoeuib.ttf", 42), fill=PAPER)
    d.text((M, 72), "c-manhua look board — 1990s Hong Kong martial-arts manhua in motion · 86.0 s · 1920×1080 · 24 fps · 32 shots · 7 Veo takes · 8 sakuga · 1 hold",
           font=font("segoeui.ttf", 21), fill=MUTED)

    y = HEAD_H + 14
    for row_title, cells in rows:
        for i, (path, title, sub, accent) in enumerate(cells):
            x = M + i * (CELL_W + G)
            if path == "FACTS":
                d.rectangle((x, y, x + CELL_W, y + CELL_H), fill=INK)
                d.rectangle((x, y, x + 10, y + CELL_H), fill=OCHRE)
                ty = y + 20
                d.text((x + 32, ty), "THE FILM — SƠN TINH vs THỦY TINH", font=font("segoeuib.ttf", 21), fill=OCHRE)
                ty += 38
                facts = [
                    ("LENGTH", "86.0 s — setup 10.5 · fight 66.5 · close 9.0"),
                    ("SHOTS", "32 — veo 20 · sakuga 8 · still 3 · card 1"),
                    ("VEO TAKES", "7 takes T1–T7, each ≤ 8 s, 2–3 cuts per take"),
                    ("EXCHANGES", "6 — water whip · peak · great wave · freeze · spear · mountain fist"),
                    ("CAPTIONS", "3 code-set Vietnamese lines, never inside images"),
                    ("MOTION TEST", "test/sakuga.mp4 · 8-drawing NB3 edit chain · 5.0 s"),
                ]
                for k, v in facts:
                    d.text((x + 32, ty), k, font=font("segoeuib.ttf", 13), fill=MUTED)
                    ty += 16
                    d.text((x + 32, ty), v, font=font("segoeui.ttf", 17), fill=PAPER)
                    ty += 28
                d.text((x + 32, ty + 2), "PALETTE  #c98a3c · #12414a · #a02820 · #e8d9c3", font=font("consola.ttf", 16), fill=OCHRE)
            else:
                p = ROOT / path
                if p.exists():
                    board.paste(fit(Image.open(p), CELL_W, CELL_H), (x, y))
                else:
                    d.rectangle((x, y, x + CELL_W, y + CELL_H), fill=(210, 200, 182))
                    d.text((x + 20, y + 20), "MISSING: " + path, font=font("segoeuib.ttf", 22), fill=CRIMSON)
                d.rectangle((x, y + CELL_H - 6, x + 130, y + CELL_H), fill=accent)
            # label
            d.text((x, y + CELL_H + 8), title, font=font("segoeuib.ttf", 22), fill=INK)
            d.text((x, y + CELL_H + 36), sub, font=font("segoeui.ttf", 17), fill=(84, 74, 64))
        # row caption at right of first cell top handled via labels; add small row heading above row
        y += row_h + G

    OUT.parent.mkdir(parents=True, exist_ok=True)
    board.save(OUT, quality=90, subsampling=1)
    print(f"wrote {OUT} {board.size} {OUT.stat().st_size} bytes")


if __name__ == "__main__":
    main()
