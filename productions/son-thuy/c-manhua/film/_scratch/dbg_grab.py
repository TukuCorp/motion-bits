import json, sys, tempfile
from pathlib import Path
sys.path.insert(0, r"C:/Users/tukum/.claude/skills/banana/scripts")
import flow

URL = "https://flow.google.com/u/1/project/0a391405-e87a-44de-9d3b-a68745637cbd"
STORE = r"""
await page.waitForTimeout(4000);
const meta = await page.evaluate(async () => {
  if (window.__grab && window.__grab.length > 1000) return { cached: true, len: window.__grab.length };
  return { cached: false, len: 0, imgs: Array.from(document.querySelectorAll("img")).map((i) => [i.naturalWidth, i.naturalHeight, (i.currentSrc || i.src).slice(0, 60)]).slice(0, 6) };
});
return meta;
"""
with flow.one_tab(URL, wait_s=900) as tab:
    with tempfile.TemporaryDirectory() as d:
        f = Path(d) / "s.js"
        f.write_text("const job = {};\n" + (flow.JS / "lib.js").read_text(encoding="utf-8") + STORE, encoding="utf-8")
        _, out = flow.browse("execute", "--tab", tab, "--file", f, "--timeoutMs", "90000", timeout=120)
    print("STORE OUT", out[:600].replace("\n", " "))
    # now read a tiny slice through the already stored window.__grab (if cached) via a tiny file
    for n in (100, 200000):
        js = ("const job = {\"n\": %d};\n" % n) + (flow.JS / "lib.js").read_text(encoding="utf-8") + r"""
const r = await page.evaluate((n) => { const d = window.__grab || ""; const p = d.slice(0, n); return { len: d.length, plen: p.length, head: p.slice(0, 40) }; }, job.n);
return r;
"""
        f2 = Path(d) / f"r{n}.js"
        f2.write_text(js, encoding="utf-8")
        _, out2 = flow.browse("execute", "--tab", tab, "--file", f2, "--timeoutMs", "60000", timeout=90)
        print("READ", n, "->", out2[:400].replace("\n", " "), "... total out len", len(out2))
