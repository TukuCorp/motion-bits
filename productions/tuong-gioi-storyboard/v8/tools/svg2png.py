"""Render an SVG file to PNG via cairosvg and verify the output."""
import sys
from pathlib import Path
import cairosvg
from PIL import Image


def main() -> int:
    if len(sys.argv) < 3:
        print("Usage: python -X utf8 svg2png.py <in.svg> <out.png> [width]")
        return 2
    src = Path(sys.argv[1])
    dst = Path(sys.argv[2])
    width = int(sys.argv[3]) if len(sys.argv) > 3 else 1600
    if not src.exists():
        print(f"ERROR: missing input SVG: {src}")
        return 1
    dst.parent.mkdir(parents=True, exist_ok=True)
    cairosvg.svg2png(url=str(src), write_to=str(dst), output_width=width)
    with Image.open(dst) as im:
        w, h = im.size
    size_kb = dst.stat().st_size / 1024.0
    print(f"OK {dst} ({w}x{h}, {size_kb:.1f} KB)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
