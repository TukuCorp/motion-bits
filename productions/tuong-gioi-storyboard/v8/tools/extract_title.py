"""Download OFL brush font (Ma Shan Zheng) and extract 想界 to compact SVG paths."""
import re
import urllib.request
from pathlib import Path
from fontTools.ttLib import TTFont
from fontTools.pens.svgPathPen import SVGPathPen
from fontTools.pens.boundsPen import BoundsPen

ROOT = Path("C:/Users/tukum/Downloads/motion-bits")
FONTS_DIR = ROOT / "_mb" / "fonts"
OUT_SVG = ROOT / "productions/tuong-gioi-storyboard/v8/sketches/_title_paths.svg"

CANDIDATES = [
    (
        "MaShanZheng-Regular.ttf",
        "https://raw.githubusercontent.com/google/fonts/main/ofl/mashanzheng/MaShanZheng-Regular.ttf",
    ),
    (
        "ZhiMangXing-Regular.ttf",
        "https://raw.githubusercontent.com/google/fonts/main/ofl/zhimangxing/ZhiMangXing-Regular.ttf",
    ),
    (
        "LiuJianMaoCao-Regular.ttf",
        "https://raw.githubusercontent.com/google/fonts/main/ofl/liujianmaocao/LiuJianMaoCao-Regular.ttf",
    ),
]


def round_path(d: str) -> str:
    return re.sub(r"-?\d+\.\d+", lambda m: f"{float(m.group(0)):.0f}", d)


def pick_font() -> tuple[Path, TTFont]:
    FONTS_DIR.mkdir(parents=True, exist_ok=True)
    for fname, url in CANDIDATES:
        dest = FONTS_DIR / fname
        if not dest.exists() or dest.stat().st_size < 100_000:
            print(f"Downloading {fname} ...")
            urllib.request.urlretrieve(url, dest)
        tt = TTFont(str(dest))
        cmap = tt.getBestCmap() or {}
        if 0x60F3 in cmap and 0x754C in cmap:
            print(f"Using {fname}: U+60F3={cmap[0x60F3]}, U+754C={cmap[0x754C]}")
            return dest, tt
        print(f"Skip {fname}: missing 想 or 界")
    raise RuntimeError("No candidate OFL brush font contained both 想 and 界")


def main() -> int:
    font_path, tt = pick_font()
    cmap = tt.getBestCmap()
    gset = tt.getGlyphSet()
    upm = tt["head"].unitsPerEm

    target_h = 230.0  # >=200 px tall in 1600x900 viewBox
    chars = ["想", "界"]
    glyph_data = []
    for ch in chars:
        gname = cmap[ord(ch)]
        bp = BoundsPen(gset)
        gset[gname].draw(bp)
        xmin, ymin, xmax, ymax = bp.bounds
        sp = SVGPathPen(gset)
        gset[gname].draw(sp)
        d = round_path(sp.getCommands())
        glyph_data.append((ch, gname, d, xmin, ymin, xmax, ymax))

    max_gh = max(ymax - ymin for *_, ymin, _, ymax in glyph_data)
    scale = target_h / max_gh
    gap = 34.0  # px between 想 and 界
    widths = [(xmax - xmin) * scale for _, _, _, xmin, _, xmax, _ in glyph_data]
    total_w = sum(widths) + gap
    start_x = 800.0 - total_w / 2.0
    center_y = 360.0  # 想界 spans ~245..475; subtitle sits cleanly at ~542, Linh below 565

    parts = []
    cx = start_x
    for (ch, gname, d, xmin, ymin, xmax, ymax), w in zip(glyph_data, widths):
        gh = (ymax - ymin) * scale
        tx = cx - xmin * scale
        ty = center_y + gh / 2.0 + ymin * scale
        parts.append(
            f'    <!-- {ch} (U+{ord(ch):04X}, {gname}) -->\n'
            f'    <path d="{d}" transform="translate({tx:.1f},{ty:.1f}) scale({scale:.5f},{-scale:.5f})"/>'
        )
        cx += w + gap

    svg = f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1600 900" width="1600" height="900">
  <!-- Extracted from {font_path.name} (OFL, upm={upm}) via fontTools SVGPathPen -->
  <rect width="1600" height="900" fill="#f3efe6"/>
  <g id="poster-title" fill="#1a1a1a">
{chr(10).join(parts)}
    <!-- Subtle brush divider + teal seal stamp -->
    <path d="M560 496 Q800 489 1040 496" fill="none" stroke="#1a1a1a" stroke-width="3" stroke-linecap="round" opacity="0.7"/>
    <g id="seal-stamp" transform="translate(1056,422)">
      <rect x="0" y="0" width="38" height="38" rx="4" fill="none" stroke="#2fbfa5" stroke-width="3"/>
      <path d="M9 11 H29 M19 11 V29 M11 21 H27" fill="none" stroke="#2fbfa5" stroke-width="2.4" stroke-linecap="round"/>
    </g>
    <!-- Full Vietnamese title (46 px >= 42 px minimum) -->
    <text x="800" y="544" text-anchor="middle" font-family="Noto Serif, Georgia, serif" font-weight="700" font-size="46" letter-spacing="1.5" fill="#1a1a1a">Tưởng Giới – Đứa Con Trở Về</text>
  </g>
</svg>
'''
    OUT_SVG.parent.mkdir(parents=True, exist_ok=True)
    OUT_SVG.write_text(svg, encoding="utf-8")
    lines = svg.count("\n")
    print(f"Wrote {OUT_SVG} ({lines} lines, {len(svg)} bytes, 想界 h={target_h:.0f}px, total_w={total_w:.0f}px)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
