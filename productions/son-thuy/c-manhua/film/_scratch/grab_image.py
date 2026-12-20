"""Grab the latest generated image of a Flow chat straight from the page in resumable slices (no new generation).

Each browse-execute call re-derives the 1920x1080 PNG dataURL in the page and returns one slice of it.
Usage: python -X utf8 film/_scratch/grab_image.py <chat-url> <out.png>
"""
import base64
import json
import sys
import tempfile
from pathlib import Path

sys.path.insert(0, r"C:/Users/tukum/.claude/skills/banana/scripts")
import flow  # noqa: E402

JS = r"""
const meta0 = await page.evaluate(() => ({ grab: !!(window.__grab && window.__grab.length > 1000), url: location.href }));
if (!meta0.grab) {
  await page.waitForTimeout(2500);
  const tiles = page.getByRole("button", { name: "Open image in editor" });
  const n = await tiles.count().catch(() => 0);
  if (n > 0) { await tiles.nth(n - 1).click({ timeout: 15000 }).catch(() => {}); await page.waitForTimeout(5000); }
  const made = await page.evaluate(async () => {
    const imgs = Array.from(document.querySelectorAll("img")).map((i) => ({ src: i.currentSrc || i.src, w: i.naturalWidth, h: i.naturalHeight }));
    imgs.sort((a, b) => b.w * b.h - a.w * a.h);
    const best = imgs[0];
    if (!best) return { error: "no img" };
    const img = new Image(); img.crossOrigin = "anonymous";
    await new Promise((ok) => { img.onload = () => ok(true); img.onerror = () => ok(false); setTimeout(() => ok(false), 25000); img.src = best.src; });
    try {
      const c = document.createElement("canvas"); c.width = 1920; c.height = 1080;
      const ctx = c.getContext("2d"); ctx.drawImage(img, 0, 0, 1920, 1080);
      window.__grab = c.toDataURL("image/png");
      window.__grabmeta = { w: img.naturalWidth, h: img.naturalHeight, src: best.src.slice(0, 100) };
    } catch (e) { return { error: String(e).slice(0, 200) }; }
    return window.__grabmeta;
  });
  if (made.error) return { error: made.error };
}
const res = await page.evaluate((off, n, total) => {
  const d = window.__grab || "";
  return { total: d.length, off, part: d.slice(off, off + n), meta: window.__grabmeta || {} };
}, job.off || 0, job.n || 0, 0);
return res;
"""


def run_js(tab, job, timeout_s=120):
    with tempfile.TemporaryDirectory(prefix="grab-") as d:
        f = Path(d) / "g.js"
        f.write_text("const job = " + json.dumps(job) + ";\n" + (flow.JS / "lib.js").read_text(encoding="utf-8") + JS, encoding="utf-8")
        _, raw = flow.browse("execute", "--tab", tab, "--file", f, "--timeoutMs", str(timeout_s * 1000), timeout=timeout_s + 30)
    body = raw.split("\n", 1)[1] if raw.startswith("tab:") else raw
    res = flow.first_json(body) if body.lstrip().startswith("{") else None
    if res is None:
        raise RuntimeError("no json: " + body[:500])
    return res


def main():
    url, out = sys.argv[1], Path(sys.argv[2])
    CH = int(sys.argv[3]) if len(sys.argv) > 3 else 1200000
    with flow.one_tab(url, wait_s=1800) as tab:
        chunks, off, total = [], 0, None
        while True:
            r = run_js(tab, {"off": off, "n": CH}, timeout_s=150)
            if r.get("error"):
                print("ERR", r); return 3
            if total is None:
                total = int(r["total"]); print("total chars", total, "meta", r.get("meta"))
            part = r.get("part", "")
            chunks.append(part); off += len(part)
            print("  got", off, "/", total, flush=True)
            if off >= total or not part:
                break
        data = "".join(chunks)
    b = base64.b64decode(data.split(",", 1)[1])
    out.write_bytes(b)
    print("wrote", out, len(b))
    return 0


if __name__ == "__main__":
    sys.exit(main())
