import base64, json, sys, tempfile
from pathlib import Path
sys.path.insert(0, r"C:/Users/tukum/.claude/skills/banana/scripts")
import flow

URL = "https://flow.google.com/u/1/project/0a391405-e87a-44de-9d3b-a68745637cbd"
JS_TMPL = r"""
const tiles = page.getByRole("button", { name: "Open image in editor" });
const n = await tiles.count().catch(() => 0);
if (n > 0) { await tiles.nth(n - 1).click({ timeout: 15000 }).catch(() => {}); await page.waitForTimeout(4000); }
const r = await page.evaluate(async (off, want) => {
  let imgs = [];
  for (let k = 0; k < 20; k++) {
    imgs = Array.from(document.querySelectorAll("img")).map((i) => ({ src: i.currentSrc || i.src, w: i.naturalWidth, h: i.naturalHeight })).filter((i) => i.w >= 800);
    if (imgs.length) break;
    await new Promise((r) => setTimeout(r, 1000));
  }
  imgs.sort((a, b) => b.w * b.h - a.w * a.h);
  const best = imgs[0];
  if (!best) return { error: "no big img", all: Array.from(document.querySelectorAll("img")).map((i) => [i.naturalWidth, i.naturalHeight, (i.currentSrc || i.src).slice(0, 50)]) };
  if (!window.__g || window.__src !== best.src) {
    const img = new Image(); img.crossOrigin = "anonymous";
    await new Promise((ok) => { img.onload = () => ok(true); img.onerror = () => ok(false); setTimeout(() => ok(false), 20000); img.src = best.src; });
    const c = document.createElement("canvas"); c.width = 1920; c.height = 1080;
    const ctx = c.getContext("2d"); ctx.drawImage(img, 0, 0, 1920, 1080);
    window.__g = c.toDataURL("image/png"); window.__src = best.src;
  }
  const d = window.__g;
  return { total: d.length, off: off, part: d.slice(off, off + want), nat: [best.w, best.h] };
}, job.off, job.n);
return r;
"""
def run(tab, off, n):
    with tempfile.TemporaryDirectory() as d:
        f = Path(d) / "g.js"
        f.write_text("const job = " + json.dumps({"off": off, "n": n}) + ";\n" + (flow.JS / "lib.js").read_text(encoding="utf-8") + JS_TMPL, encoding="utf-8")
        _, out = flow.browse("execute", "--tab", tab, "--file", f, "--timeoutMs", "120000", timeout=150)
    body = out.split("\n", 1)[1] if out.startswith("tab:") else out
    return flow.first_json(body), len(out)

with flow.one_tab(URL, wait_s=900) as tab:
    r, L = run(tab, 0, 300)
    print("probe", {k: (v if k != "part" else (len(v) if v else v, (v or "")[:40])) for k, v in (r or {}).items()}, "rawlen", L)
    total = r["total"] if r and r.get("total") else 0
    if total:
        parts, off, CH = [], 0, 400000
        while off < total:
            rr, LL = run(tab, off, CH)
            p = rr.get("part") or ""
            parts.append(p); off += len(p)
            print(" got", off, "/", total, "raw", LL, flush=True)
            if not p:
                break
        data = "".join(parts)
        if data.startswith("data:image/png;base64,"):
            b = base64.b64decode(data.split(",", 1)[1])
            out = Path(r"C:/Users/tukum/Downloads/motion-bits/productions/son-thuy/c-manhua/film/frames/T3.png")
            out.write_bytes(b)
            print("WROTE", out, len(b))
        else:
            print("bad data head", data[:60], "len", len(data))
