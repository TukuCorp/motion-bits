"""Render the 7.0 s s10 poster finale (still+push + _title_paths.svg write-on).

Reads the approved NB3 text-free poster still (1920x1080 or 2K) and composites
the vector calligraphy, brush divider, Vietnamese title, and #2fbfa5 seal from
v8/sketches/_title_paths.svg with an eased 4% center push-in and brush write-on
per shots-v8.json post_motion_spec. Zero AI-generated text; zero Flow credits.
"""
from __future__ import annotations

import argparse
import io
import math
import subprocess
import sys
import xml.etree.ElementTree as ET
from pathlib import Path

import cairosvg
import cv2
import numpy as np
from PIL import Image, ImageDraw, ImageFont

W, H = 1920, 1080
FPS = 24
DUR_S = 7.0
N_FRAMES = int(round(DUR_S * FPS))  # 168 exact
SVG_NS = "http://www.w3.org/2000/svg"
ET.register_namespace("", SVG_NS)

DEFAULT_SVG = Path("C:/Users/tukum/Downloads/motion-bits/productions/tuong-gioi-storyboard/v8/sketches/_title_paths.svg")
NOTO_SERIF_BOLD = Path("C:/Windows/Fonts/NotoSerif-Bold.ttf")


def ease_in_out_cubic(u: float) -> float:
    u = max(0.0, min(1.0, u))
    return 4 * u * u * u if u < 0.5 else 1 - ((-2 * u + 2) ** 3) / 2


def ease_out_cubic(u: float) -> float:
    u = max(0.0, min(1.0, u))
    return 1 - (1 - u) ** 3


def svg_layer_to_rgba(elements: list[ET.Element], tx: float = 0.0, ty: float = 0.0, scale: float = 1.0) -> np.ndarray:
    """Render selected SVG child elements from a 1600x900 viewBox to 1920x1080 RGBA.

    Optional transform scales around the 1600x900 center (800, 360) and shifts by (tx, ty)
    in 1600x900 coordinates so the lockup sits cleanly inside s10_start.png's blank paper zone.
    """
    root = ET.Element(f"{{{SVG_NS}}}svg", {
        "viewBox": "0 0 1600 900",
        "width": "1600",
        "height": "900",
    })
    attrs = {"fill": "#1a1a1a"}
    if abs(scale - 1.0) > 1e-4 or abs(tx) > 1e-4 or abs(ty) > 1e-4:
        attrs["transform"] = f"translate({800.0 + tx:.2f},{360.0 + ty:.2f}) scale({scale:.4f}) translate(-800,-360)"
    g = ET.SubElement(root, f"{{{SVG_NS}}}g", attrs)
    for el in elements:
        g.append(el)
    svg_bytes = ET.tostring(root, encoding="utf-8", xml_declaration=True)
    png_bytes = cairosvg.svg2png(bytestring=svg_bytes, output_width=W, output_height=H)
    im = Image.open(io.BytesIO(png_bytes)).convert("RGBA")
    return np.array(im, dtype=np.uint8)


def render_vietnamese_subtitle_pil(text: str, baseline_y_1080: int = 548, font_size: int = 43) -> np.ndarray:
    """Render Vietnamese title via PIL NotoSerif-Bold for guaranteed stacked diacritics."""
    im = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    draw = ImageDraw.Draw(im)
    font = ImageFont.truetype(str(NOTO_SERIF_BOLD), font_size)
    cx = W // 2
    # Subtle pale-paper backing halo so text stays crisp over faint ink mist
    draw.text((cx, baseline_y_1080), text, font=font, fill=(243, 239, 230, 175), anchor="ms", stroke_width=4, stroke_fill=(243, 239, 230, 175))
    draw.text((cx, baseline_y_1080), text, font=font, fill=(26, 26, 26, 255), anchor="ms")
    return np.array(im, dtype=np.uint8)


def extract_title_layers(svg_path: Path) -> dict[str, np.ndarray]:
    """Split _title_paths.svg into 5 transparent 1920x1080 RGBA layers fitted to s10's blank center.

    In s10_start.png (1920x1080), Chị Hằng's lower clouds end ~y=345 and Linh's hair crown
    starts ~y=578. Scaling the SVG calligraphy lockup by 0.62 and placing its center at
    1600x900 y=354 (1080p y=425) fits 想界 (~348..490), divider (~502), seal (~448..477),
    and the 43px NotoSerif-Bold Vietnamese title (baseline 548, descenders <=558) cleanly
    inside the blank paper pocket with >=20px clearance above Linh's hair.
    """
    tree = ET.parse(svg_path)
    root = tree.getroot()
    group = root.find(f".//{{{SVG_NS}}}g[@id='poster-title']")
    if group is None:
        raise ValueError(f"Missing g#poster-title in {svg_path}")

    paths = [el for el in list(group) if el.tag == f"{{{SVG_NS}}}path"]
    seal_g = group.find(f"{{{SVG_NS}}}g[@id='seal-stamp']")
    text_el = group.find(f"{{{SVG_NS}}}text")

    if len(paths) < 3 or seal_g is None or text_el is None:
        raise ValueError(f"Unexpected _title_paths.svg structure: paths={len(paths)}, seal={seal_g is not None}, text={text_el is not None}")

    sc = 0.62
    ty = -8.0  # center y=352 in 1600x900 -> 422 in 1080p
    char1 = svg_layer_to_rgba([paths[0]], tx=0.0, ty=ty, scale=sc)  # 想
    char2 = svg_layer_to_rgba([paths[1]], tx=0.0, ty=ty, scale=sc)  # 界
    divider = svg_layer_to_rgba([paths[2]], tx=0.0, ty=ty - 8.0, scale=sc)
    seal = svg_layer_to_rgba([seal_g], tx=0.0, ty=ty, scale=sc)
    sub_text = (text_el.text or "Tưởng Giới – Đứa Con Trở Về").strip()
    if NOTO_SERIF_BOLD.exists():
        subtitle = render_vietnamese_subtitle_pil(sub_text, baseline_y_1080=548, font_size=43)
    else:
        subtitle = svg_layer_to_rgba([text_el], tx=0.0, ty=ty, scale=sc)

    return {
        "char1": char1,
        "char2": char2,
        "divider": divider,
        "subtitle": subtitle,
        "seal": seal,
    }


def load_still_rgb(still_path: Path | None) -> np.ndarray:
    if still_path is None:
        # Dry-run pale rice-paper canvas (#f3efe6) with subtle vignette border
        img = np.full((H, W, 3), (243, 239, 230), dtype=np.uint8)
        yy, xx = np.mgrid[0:H, 0:W].astype(np.float32)
        r = np.sqrt(((xx - W / 2) / (W / 2)) ** 2 + ((yy - H / 2) / (H / 2)) ** 2)
        vig = np.clip((r - 0.65) * 90.0, 0, 55)[..., None]
        return np.clip(img.astype(np.float32) - vig, 0, 255).astype(np.uint8)
    bgr = cv2.imread(str(still_path), cv2.IMREAD_COLOR)
    if bgr is None:
        raise FileNotFoundError(f"Cannot read still image: {still_path}")
    if (bgr.shape[1], bgr.shape[0]) != (W, H):
        bgr = cv2.resize(bgr, (W, H), interpolation=cv2.INTER_LANCZOS4)
    return cv2.cvtColor(bgr, cv2.COLOR_BGR2RGB)


def scale_center_rgb(img: np.ndarray, scale: float) -> np.ndarray:
    """Subpixel center-locked scale without pan or warp."""
    if abs(scale - 1.0) < 1e-6:
        return img.copy()
    M = np.array([
        [scale, 0.0, (1.0 - scale) * (W / 2.0)],
        [0.0, scale, (1.0 - scale) * (H / 2.0)],
    ], dtype=np.float32)
    return cv2.warpAffine(img, M, (W, H), flags=cv2.INTER_CUBIC, borderMode=cv2.BORDER_REPLICATE)


def composite_rgba(dst_rgb: np.ndarray, layer_rgba: np.ndarray, mask: np.ndarray | float) -> np.ndarray:
    """Alpha-blend RGBA layer onto RGB canvas using scalar or HxW float mask in [0, 1]."""
    alpha = (layer_rgba[..., 3].astype(np.float32) / 255.0) * mask
    if isinstance(alpha, np.ndarray):
        if float(alpha.max()) <= 1e-4:
            return dst_rgb
        a3 = alpha[..., None]
    else:
        if alpha <= 1e-4:
            return dst_rgb
        a3 = alpha
    out = dst_rgb.astype(np.float32) * (1.0 - a3) + layer_rgba[..., :3].astype(np.float32) * a3
    return np.clip(out, 0, 255).astype(np.uint8)


def diagonal_wipe_mask(coord_grid: np.ndarray, progress: float, feather: float = 0.14) -> np.ndarray:
    """Smooth feathered brush write-on mask along normalized 0..1 coordinate grid."""
    if progress <= 0.0:
        return np.zeros_like(coord_grid, dtype=np.float32)
    if progress >= 1.0:
        return np.ones_like(coord_grid, dtype=np.float32)
    head = progress * (1.0 + feather)
    return np.clip((head - coord_grid) / feather, 0.0, 1.0).astype(np.float32)


def precompute_bbox_grid(layer_rgba: np.ndarray, diag_weight_y: float = 0.65) -> np.ndarray:
    """Normalized 0..1 coordinate field across a layer's non-empty bounding box."""
    ys, xs = np.where(layer_rgba[..., 3] > 8)
    if len(xs) == 0:
        return np.zeros((H, W), dtype=np.float32)
    x0, x1 = float(xs.min()), max(float(xs.max()), float(xs.min()) + 1.0)
    y0, y1 = float(ys.min()), max(float(ys.max()), float(ys.min()) + 1.0)
    yy, xx = np.mgrid[0:H, 0:W].astype(np.float32)
    nx = np.clip((xx - x0) / (x1 - x0), 0.0, 1.0)
    ny = np.clip((yy - y0) / (y1 - y0), 0.0, 1.0)
    return (1.0 - diag_weight_y) * nx + diag_weight_y * ny


def transform_seal(seal_rgba: np.ndarray, scale: float) -> np.ndarray:
    """Scale the seal around its own center for a crisp ink-stamp landing."""
    ys, xs = np.where(seal_rgba[..., 3] > 8)
    if len(xs) == 0 or abs(scale - 1.0) < 1e-4:
        return seal_rgba
    cx = float(xs.min() + xs.max()) / 2.0
    cy = float(ys.min() + ys.max()) / 2.0
    M = np.array([
        [scale, 0.0, (1.0 - scale) * cx],
        [0.0, scale, (1.0 - scale) * cy],
    ], dtype=np.float32)
    return cv2.warpAffine(seal_rgba, M, (W, H), flags=cv2.INTER_CUBIC, borderMode=cv2.BORDER_CONSTANT, borderValue=(0, 0, 0, 0))


def render_s10(still_path: Path | None, svg_path: Path, out_mp4: Path, preview_png: Path | None = None) -> None:
    base_rgb = load_still_rgb(still_path)
    layers = extract_title_layers(svg_path)
    g_c1 = precompute_bbox_grid(layers["char1"], diag_weight_y=0.68)
    g_c2 = precompute_bbox_grid(layers["char2"], diag_weight_y=0.68)
    g_div = precompute_bbox_grid(layers["divider"], diag_weight_y=0.0)
    g_sub = precompute_bbox_grid(layers["subtitle"], diag_weight_y=0.0)

    out_mp4.parent.mkdir(parents=True, exist_ok=True)
    cmd = [
        "ffmpeg", "-y",
        "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}", "-r", str(FPS),
        "-i", "-",
        "-c:v", "libx264", "-crf", "18", "-preset", "medium", "-pix_fmt", "yuv420p",
        "-movflags", "+faststart",
        str(out_mp4),
    ]
    proc = subprocess.Popen(cmd, stdin=subprocess.PIPE, stderr=subprocess.PIPE)
    assert proc.stdin is not None

    preview_frame_idx = int(round(4.5 * FPS))
    for i in range(N_FRAMES):
        t = i / FPS
        # Slow 4% center push-in (100% -> 104%), gently easing across 0..6.8 s so no static freeze triggers
        push_u = ease_in_out_cubic(t / 6.8)
        frame = scale_center_rgb(base_rgb, 1.0 + 0.04 * push_u)

        # Brush write-on timing per shots-v8.json post_motion_spec:
        # 0.40-2.40 s: 想界 calligraphy; 2.05-2.55 s: brush divider;
        # 2.40-3.40 s: Vietnamese subtitle; 3.30-3.75 s: #2fbfa5 seal stamp
        p_c1 = ease_out_cubic((t - 0.40) / 1.00)
        p_c2 = ease_out_cubic((t - 1.30) / 1.10)
        p_div = ease_out_cubic((t - 2.05) / 0.50)
        p_sub = ease_out_cubic((t - 2.40) / 1.00)
        p_seal = ease_out_cubic((t - 3.30) / 0.45)

        if p_c1 > 0.0:
            frame = composite_rgba(frame, layers["char1"], diagonal_wipe_mask(g_c1, p_c1, 0.16))
        if p_c2 > 0.0:
            frame = composite_rgba(frame, layers["char2"], diagonal_wipe_mask(g_c2, p_c2, 0.16))
        if p_div > 0.0:
            frame = composite_rgba(frame, layers["divider"], diagonal_wipe_mask(g_div, p_div, 0.12))
        if p_sub > 0.0:
            sub_mask = diagonal_wipe_mask(g_sub, p_sub, 0.18) * min(1.0, p_sub * 1.4)
            frame = composite_rgba(frame, layers["subtitle"], sub_mask)
        if p_seal > 0.0:
            seal_scale = 1.18 - 0.18 * p_seal
            seal_img = transform_seal(layers["seal"], seal_scale)
            frame = composite_rgba(frame, seal_img, min(1.0, p_seal * 1.25))

        # Subtle 0.8% breathing push on title+poster together after write-on so final hold stays alive
        if t > 3.5:
            frame = scale_center_rgb(frame, 1.0 + 0.008 * ease_in_out_cubic((t - 3.5) / 3.5))

        if preview_png is not None and i == preview_frame_idx:
            preview_png.parent.mkdir(parents=True, exist_ok=True)
            Image.fromarray(frame).save(preview_png)

        # Fade-in (0.30 s) and final resolve fade-to-black (0.40 s, stays < 0.45 s blackdetect)
        gain = 1.0
        if t < 0.30:
            gain = max(0.0, t / 0.30)
        elif t > DUR_S - 0.40:
            gain = max(0.0, (DUR_S - t) / 0.40)
        if gain < 0.999:
            frame = np.clip(frame.astype(np.float32) * gain, 0, 255).astype(np.uint8)

        proc.stdin.write(frame.tobytes())

    proc.stdin.close()
    err = proc.stderr.read().decode("utf-8", errors="replace") if proc.stderr else ""
    rc = proc.wait()
    if rc != 0:
        raise RuntimeError(f"ffmpeg s10 render failed (rc={rc}): {err[-600:]}")
    print(f"OK rendered s10 poster clip: {out_mp4} ({N_FRAMES} frames, {DUR_S:.3f} s)")


def main() -> int:
    ap = argparse.ArgumentParser(description="Render Tưởng Giới v8 s10 poster still+push clip")
    ap.add_argument("--still", default=None, help="Path to approved s10_start.png (omit with --test-paper)")
    ap.add_argument("--test-paper", action="store_true", help="Render on pale rice-paper test canvas (dry-run)")
    ap.add_argument("--svg", default=str(DEFAULT_SVG), help="Path to _title_paths.svg")
    ap.add_argument("--out", required=True, help="Output MP4 path")
    ap.add_argument("--preview", default=None, help="Optional PNG preview at t=4.5s")
    args = ap.parse_args()

    if not args.still and not args.test_paper:
        ap.error("Provide --still <path> or --test-paper")
    still_path = Path(args.still) if args.still else None
    render_s10(still_path, Path(args.svg), Path(args.out), Path(args.preview) if args.preview else None)
    return 0


if __name__ == "__main__":
    sys.exit(main())
