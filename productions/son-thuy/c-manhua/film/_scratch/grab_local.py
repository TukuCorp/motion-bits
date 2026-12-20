"""Grab the generated image from a Flow chat page and POST it to a local one-shot HTTP server (no new generation).

Usage: python -X utf8 film/_scratch/grab_local.py <chat-url> <out.png>
Works around browse execute's result-size cap: the page itself POSTs the 1920x1080 PNG dataURL to 127.0.0.1.
"""
import base64
import json
import sys
import tempfile
import threading
from http.server import BaseHTTPRequestHandler, HTTPServer
from pathlib import Path

sys.path.insert(0, r"C:/Users/tukum/.claude/skills/banana/scripts")
import flow  # noqa: E402

PORT = 8791
RESULT = {"data": None}


class H(BaseHTTPRequestHandler):
    def log_message(self, *a):
        pass

    def do_OPTIONS(self):
        self.send_response(204)
        self.send_header("Access-Control-Allow-Origin", "*")
        self.send_header("Access-Control-Allow-Headers", "*")
        self.send_header("Access-Control-Allow-Methods", "POST, OPTIONS")
        self.end_headers()

    def do_POST(self):
        n = int(self.headers.get("Content-Length", "0"))
        body = self.rfile.read(n)
        RESULT["data"] = body
        self.send_response(200)
        self.send_header("Access-Control-Allow-Origin", "*")
        self.send_header("Content-Type", "text/plain")
        self.end_headers()
        self.wfile.write(b"ok")


JS = r"""
await page.waitForTimeout(4000);
await page.evaluate(async (port) => {
  let best = null;
  for (let k = 0; k < 20; k++) {
    const imgs = Array.from(document.querySelectorAll("img")).map((i) => ({ el: i, src: i.currentSrc || i.src, w: i.naturalWidth, h: i.naturalHeight })).filter((i) => i.w >= 800 && !i.src.startsWith("data:"));
    imgs.sort((a, b) => b.w * b.h - a.w * a.h);
    if (imgs.length) { best = imgs[0]; break; }
    await new Promise((r) => setTimeout(r, 1000));
  }
  if (!best) { window.__sent = "no big img"; return; }
  try {
    const img = new Image(); img.crossOrigin = "anonymous";
    await new Promise((ok) => { img.onload = () => ok(); img.onerror = () => ok(); setTimeout(ok, 20000); img.src = best.src; });
    const c = document.createElement("canvas"); c.width = 1920; c.height = 1080;
    const ctx = c.getContext("2d"); ctx.drawImage(img, 0, 0, 1920, 1080);
    const d = c.toDataURL("image/png");
    const r = await fetch("http://127.0.0.1:" + port + "/save", { method: "POST", mode: "no-cors", headers: { "Content-Type": "text/plain" }, body: d });
    window.__sent = "sent " + d.length + " " + best.w + "x" + best.h;
  } catch (e) { window.__sent = "ERR " + String(e).slice(0, 200); }
}, job.port);
await page.waitForTimeout(4000);
return { sent: window.__sent || "unknown" };
"""


def main():
    url, out = sys.argv[1], Path(sys.argv[2])
    srv = HTTPServer(("127.0.0.1", PORT), H)
    t = threading.Thread(target=srv.serve_forever, daemon=True)
    t.start()
    try:
        with flow.one_tab(url, wait_s=1800) as tab:
            with tempfile.TemporaryDirectory(prefix="grab-") as d:
                f = Path(d) / "g.js"
                f.write_text("const job = " + json.dumps({"port": PORT}) + ";\n" + (flow.JS / "lib.js").read_text(encoding="utf-8") + JS, encoding="utf-8")
                _, raw = flow.browse("execute", "--tab", tab, "--file", f, "--timeoutMs", "120000", timeout=150)
        print("PAGE:", raw.strip().replace("\n", " ")[-300:])
    finally:
        srv.shutdown()
    data = RESULT["data"]
    if not data:
        print("no data posted"); return 3
    head, b64 = data.split(b",", 1)
    b = base64.b64decode(b64)
    out.write_bytes(b)
    print("wrote", out, len(b), "head", head[:30])
    return 0


if __name__ == "__main__":
    sys.exit(main())
