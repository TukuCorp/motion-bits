"""Render previs shots: python render.py s01 s02  ->  out/s01.mp4 (1280x720, 24 fps) and out/s01.strip.jpg (6 fps, timed)."""
import base64, functools, http.server, io, math, subprocess, sys, threading
from pathlib import Path
from PIL import Image, ImageDraw
from playwright.sync_api import sync_playwright
HERE = Path(__file__).resolve().parent

class Quiet(http.server.SimpleHTTPRequestHandler):
    def log_message(self, *a): pass

def main(seg, folder=HERE):  # folder: any productions/son-thuy/<film>/previs with its own index.html
    out = folder / "out"; out.mkdir(exist_ok=True)
    srv = http.server.ThreadingHTTPServer(("127.0.0.1", 0), functools.partial(Quiet, directory=str(HERE.parents[1])))
    threading.Thread(target=srv.serve_forever, daemon=True).start()
    with sync_playwright() as p:
        b = p.chromium.launch(channel="chrome", args=["--use-angle=d3d11", "--enable-gpu", "--ignore-gpu-blocklist"])
        pg = b.new_page(viewport={"width": 1280, "height": 720}); errs = []
        pg.on("pageerror", lambda e: errs.append(str(e)))
        pg.on("console", lambda m: errs.append(m.text) if m.type == "error" else None)
        pg.goto(f"http://127.0.0.1:{srv.server_address[1]}/{folder.parent.name}/previs/index.html?seg={seg}")
        try: pg.wait_for_function("window.previs", timeout=30000)
        except Exception: sys.exit("page failed: " + " | ".join(errs)[:1500])
        dur, cuts = pg.evaluate("[previs.dur, previs.cuts]"); n = round(dur * 24); frames = []
        for i in range(0, n, 12):
            frames += [base64.b64decode(x.split(",")[1]) for x in pg.evaluate("([a,b])=>{const o=[];for(let i=a;i<b;i++)o.push(previs.frame(i/24));return o}", [i, min(n, i + 12)])]
        b.close()
    ff = subprocess.Popen(["ffmpeg", "-y", "-loglevel", "error", "-f", "mjpeg", "-r", "24", "-i", "-", "-c:v", "libx264", "-crf", "14", "-pix_fmt", "yuv420p", "-movflags", "+faststart", str(out / f"{seg}.mp4")], stdin=subprocess.PIPE)
    for f in frames: ff.stdin.write(f)
    ff.stdin.close(); ff.wait()
    pick = list(range(0, n, 4)); cols = 8; w, h = 240, 135
    sheet = Image.new("RGB", (cols * w, math.ceil(len(pick) / cols) * h))
    for k, i in enumerate(pick):
        im = Image.open(io.BytesIO(frames[i])).resize((w, h)); ImageDraw.Draw(im).text((4, 3), f"{i/24:.2f}", fill="#000")
        sheet.paste(im, (k % cols * w, k // cols * h))
    sheet.save(out / f"{seg}.strip.jpg", quality=88)
    print(seg, n, "frames, cuts", cuts, "errors", errs[:3])

if __name__ == "__main__":
    for s in sys.argv[1:]: main(s)
