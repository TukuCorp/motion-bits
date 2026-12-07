"""Deterministic HTML5 Canvas/SVG shot renderer via Playwright Chromium + ffmpeg.

Contract for any shot's index.html:
  - Exposes `window.renderAt(t)` (async or sync) where `t` is time in seconds [0, duration].
  - Sets `window.SHOT_READY = true` once fonts/assets/offscreen textures are initialized.
  - Renders full-bleed into the viewport (W x H).

Usage:
  python -X utf8 scripts/render_html_shot.py <shot_dir> --width 1920 --height 824 --fps 24 --duration 5.0 --out <out.mp4> [--stills] [--only-stills]
"""
import argparse
import functools
import http.server
import json
import os
import socketserver
import subprocess
import sys
import threading
from pathlib import Path

from PIL import Image, ImageDraw, ImageFont
from playwright.sync_api import sync_playwright

sys.stdout.reconfigure(encoding="utf-8")


class QuietHandler(http.server.SimpleHTTPRequestHandler):
    def log_message(self, format, *args):
        pass


def start_server(root_dir: Path):
    handler = functools.partial(QuietHandler, directory=str(root_dir))
    httpd = socketserver.TCPServer(("127.0.0.1", 0), handler)
    port = httpd.server_address[1]
    t = threading.Thread(target=httpd.serve_forever, daemon=True)
    t.start()
    return httpd, port


def make_sheet(stills: list[tuple[str, Path]], out_path: Path):
    imgs = []
    for label, p in stills:
        im = Image.open(p).convert("RGB")
        imgs.append((label, im))
    if not imgs:
        return
    tw = 640
    th = int(tw * imgs[0][1].height / imgs[0][1].width)
    pad = 12
    bar = 28
    sheet = Image.new("RGB", (tw * len(imgs) + pad * (len(imgs) + 1), th + bar + pad * 2), (18, 18, 20))
    draw = ImageDraw.Draw(sheet)
    for i, (label, im) in enumerate(imgs):
        resized = im.resize((tw, th), Image.Resampling.LANCZOS)
        x = pad + i * (tw + pad)
        sheet.paste(resized, (x, pad))
        draw.text((x + 6, pad + th + 6), label, fill=(235, 235, 235))
    sheet.save(out_path, quality=92)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("shot_dir", help="Directory containing index.html")
    ap.add_argument("--width", type=int, default=1920)
    ap.add_argument("--height", type=int, default=824)
    ap.add_argument("--fps", type=int, default=24)
    ap.add_argument("--duration", type=float, default=5.0)
    ap.add_argument("--out", help="Output MP4 path")
    ap.add_argument("--stills", action="store_true", help="Save start/mid/end PNGs and sheet.jpg")
    ap.add_argument("--only-stills", action="store_true", help="Only render stills + sheet, skip MP4")
    ap.add_argument("--serve-root", help="Root dir for HTTP server (default: repo root)")
    args = ap.parse_args()

    shot_dir = Path(args.shot_dir).resolve()
    if not (shot_dir / "index.html").exists():
        sys.exit(f"Missing {shot_dir / 'index.html'}")

    repo_root = Path(args.serve_root).resolve() if args.serve_root else Path(__file__).resolve().parent.parent
    rel_url = shot_dir.relative_to(repo_root).as_posix() + "/index.html"

    httpd, port = start_server(repo_root)
    url = f"http://127.0.0.1:{port}/{rel_url}"
    frames_dir = shot_dir / "frames"
    frames_dir.mkdir(exist_ok=True)

    with sync_playwright() as p:
        browser = p.chromium.launch(headless=True, args=["--disable-gpu-sandbox", "--use-gl=angle"])
        page = browser.new_page(viewport={"width": args.width, "height": args.height}, device_scale_factor=1)
        errors = []
        page.on("pageerror", lambda err: errors.append(str(err)))
        page.on("console", lambda msg: errors.append(msg.text) if msg.type == "error" else None)
        page.goto(url, wait_until="networkidle")
        page.wait_for_function("() => window.SHOT_READY === true", timeout=30000)

        if args.stills or args.only_stills:
            still_times = [
                ("start", 0.08),
                ("mid", args.duration * 0.5),
                ("end", max(0.0, args.duration - 0.12)),
            ]
            saved = []
            for name, t in still_times:
                page.evaluate("async (t) => { await window.renderAt(t); }", t)
                out_png = frames_dir / f"{name}.png"
                page.screenshot(path=str(out_png), type="png")
                saved.append((f"{name} ({t:.2f}s)", out_png))
            make_sheet(saved, shot_dir / "sheet.jpg")
            print(f"stills saved: {frames_dir} + {shot_dir / 'sheet.jpg'}")

        if not args.only_stills:
            if not args.out:
                sys.exit("--out is required unless --only-stills is set")
            out_mp4 = Path(args.out).resolve()
            out_mp4.parent.mkdir(parents=True, exist_ok=True)
            total_frames = int(round(args.duration * args.fps))
            ffmpeg_cmd = [
                "ffmpeg", "-v", "error", "-y",
                "-f", "image2pipe", "-vcodec", "png", "-r", str(args.fps), "-i", "-",
                "-f", "lavfi", "-i", f"anullsrc=r=48000:cl=stereo:d={args.duration}",
                "-c:v", "libx264", "-preset", "medium", "-crf", "18",
                "-pix_fmt", "yuv420p", "-r", str(args.fps),
                "-c:a", "aac", "-b:a", "192k", "-shortest",
                "-movflags", "+faststart", str(out_mp4),
            ]
            proc = subprocess.Popen(ffmpeg_cmd, stdin=subprocess.PIPE, stderr=subprocess.PIPE)
            try:
                for i in range(total_frames):
                    t = i / args.fps
                    page.evaluate("async (t) => { await window.renderAt(t); }", t)
                    png_bytes = page.screenshot(type="png")
                    proc.stdin.write(png_bytes)
            finally:
                proc.stdin.close()
                stderr = proc.stderr.read().decode("utf-8", errors="replace")
                rc = proc.wait()
            if rc != 0:
                sys.exit(f"ffmpeg failed ({rc}): {stderr}")
            probe = json.loads(subprocess.check_output([
                "ffprobe", "-v", "error", "-print_format", "json",
                "-show_format", "-show_streams", str(out_mp4)
            ], text=True, encoding="utf-8"))
            v = next(s for s in probe["streams"] if s["codec_type"] == "video")
            print(f"rendered: {out_mp4}  {float(probe['format']['duration']):.3f}s  "
                  f"{v['width']}x{v['height']} @ {v['r_frame_rate']}  frames={total_frames}")

        if errors:
            print("PAGE ERRORS:", "\n".join(errors), file=sys.stderr)
            sys.exit(1)
        browser.close()
    httpd.shutdown()


if __name__ == "__main__":
    main()
