"""Compose look/board.jpg: one labelled contact sheet, 1920 px wide."""
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont

HERE = Path(__file__).resolve().parent
LOOK = HERE / "look"
OUT = LOOK / "board.jpg"
W = 1920
PAD = 24
BG = (24, 28, 30)
INK = (238, 228, 208)
SUB = (178, 186, 178)
ACCENT = (201, 143, 74)

ITEMS = [
    ("STYLE  look/style.png", "style.png", "clean line, painted valley, warm light"),
    ("SỌN TINH  look/son-tinh.png", "son-tinh.png", "mountain lord, earth and ochre"),
    ("THỦY TINH  look/thuy-tinh.png", "thuy-tinh.png", "water lord, teal and storm"),
    ("MỴ NƯƠNG  look/my-nuong.png", "my-nuong.png", "the king's daughter"),
    ("LOCATION  look/location.png", "location.png", "Phong Châu valley master, no people"),
    ("HERO 1  look/hero-1.png", "hero-1.png", "opening clash: whip, stamp, rock lip"),
    ("HERO 2  look/hero-2.png", "hero-2.png", "summit throw: biggest moment"),
    ("HERO 3  look/hero-3.png", "hero-3.png", "ice-caged fist: close detail"),
]


def font(size, bold=False):
    # Segoe UI / Arial carry the full Vietnamese diacritic set (Georgia drops Ơ, Ư, Ị).
    for name in (("segoeuib.ttf" if bold else "segoeui.ttf"),
                 ("arialbd.ttf" if bold else "arial.ttf"),
                 ("tahomabd.ttf" if bold else "tahoma.ttf")):
        try:
            return ImageFont.truetype(name, size)
        except OSError:
            continue
    return ImageFont.load_default()


def main():
    # 2 columns x 4 rows of 16:9 tiles, plus a header and a footer still.
    cols = 2
    gap = 20
    tile_w = (W - 2 * PAD - gap) // cols
    tile_h = int(tile_w * 9 / 16)
    cap_h = 70
    header_h = 170
    rows = (len(ITEMS) + cols - 1) // cols
    footer_h = 110
    H = header_h + rows * (tile_h + cap_h + gap) + footer_h + PAD
    img = Image.new("RGB", (W, H), BG)
    d = ImageDraw.Draw(img)

    # header
    d.rectangle([0, 0, W, 8], fill=ACCENT)
    d.text((PAD, 34), "SƠN TINH × THỦY TINH  —  lane stb: elemental martial-arts adventure", font=font(44, True), fill=INK)
    d.text((PAD, 96), "Phase 1 look board  ·  Bronze Age Văn Lang  ·  16:9 1080p24  ·  whole-body choreography, each counter reuses the other's element",
           font=font(23), fill=SUB)

    for i, (title, fn, sub) in enumerate(ITEMS):
        r, c = divmod(i, cols)
        x = PAD + c * (tile_w + gap)
        y = header_h + r * (tile_h + cap_h + gap)
        p = LOOK / fn
        d.rounded_rectangle([x - 3, y - 3, x + tile_w + 3, y + tile_h + 3], radius=10, fill=(60, 66, 66))
        if p.exists():
            im = Image.open(p).convert("RGB")
            im.thumbnail((tile_w, tile_h), Image.LANCZOS)
            ox = x + (tile_w - im.width) // 2
            oy = y + (tile_h - im.height) // 2
            img.paste(im, (ox, oy))
        else:
            d.rectangle([x, y, x + tile_w, y + tile_h], fill=(48, 52, 54))
            d.text((x + 20, y + tile_h // 2), "missing: " + fn, font=font(24), fill=SUB)
        d.text((x + 2, y + tile_h + 12), title, font=font(24, True), fill=ACCENT)
        d.text((x + 2, y + tile_h + 42), sub, font=font(20), fill=SUB)

    y = H - footer_h - PAD + 10
    d.line([PAD, y - 16, W - PAD, y - 16], fill=(70, 76, 76), width=1)
    d.text((PAD, y), "Order: style → character sheets → location master → three hero frames.  Symbols: none borrowed from existing shows.",
           font=font(21), fill=SUB)

    img.save(OUT, quality=90, optimize=True)
    print(f"wrote {OUT} {img.width}x{img.height}")


if __name__ == "__main__":
    main()
