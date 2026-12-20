"""Trace network + DOM download mechanics when clicking Flow Music Download -> WAV."""
import json
import sys
import tempfile
from pathlib import Path

sys.path.insert(0, r"C:/Users/tukum/.claude/skills/banana/scripts")
import flow  # noqa: E402

URL = "https://www.flowmusic.app/session/326e9f6b-e905-4a11-8523-dda2c46a393e?t=true"

PATCH_JS = r"""
await page.waitForTimeout(6000);
const ok = await page.evaluate(() => {
  window.__reqs = [];
  const of = window.fetch;
  window.fetch = async function (...args) {
    const url = typeof args[0] === "string" ? args[0] : (args[0] && args[0].url);
    try { window.__reqs.push({ t: Date.now(), kind: "fetch", url: String(url), method: (args[1] && args[1].method) || "GET" }); } catch (e) {}
    const r = await of.apply(this, args);
    try { window.__reqs.push({ t: Date.now(), kind: "fetch_resp", url: String(url), status: r.status, ct: r.headers.get("content-type") }); } catch (e) {}
    return r;
  };
  const ox = XMLHttpRequest.prototype.open;
  XMLHttpRequest.prototype.open = function (m, u, ...rest) {
    try { window.__reqs.push({ t: Date.now(), kind: "xhr", method: m, url: String(u) }); } catch (e) {}
    return ox.call(this, m, u, ...rest);
  };
  const oc = HTMLAnchorElement.prototype.click;
  HTMLAnchorElement.prototype.click = function () {
    try { window.__reqs.push({ t: Date.now(), kind: "anchor_click", href: this.href, download: this.download, target: this.target }); } catch (e) {}
    return oc.call(this);
  };
  const ow = window.open;
  window.open = function (...a) { try { window.__reqs.push({ t: Date.now(), kind: "window_open", args: a.map(String) }); } catch (e) {} return ow.apply(this, a); };
  return true;
});
return { ok, url: page.url() };
"""

CLICK_JS = r"""
await page.keyboard.press("Escape");
await page.waitForTimeout(400);
let labels = [];
let buttons = [];
for (let attempt = 0; attempt < 12; attempt++) {
  labels = []; buttons = [];
  for (const b of await page.locator("button").all()) {
    const l = (await b.getAttribute("aria-label").catch(() => "")) || "";
    if (l.startsWith("More options for ")) { labels.push(l); buttons.push(b); }
  }
  if (labels.some((l) => l.includes(job.title))) break;
  await page.waitForTimeout(2000);
}
const matches = [];
for (let i = 0; i < labels.length; i++) if (labels[i].includes(job.title)) matches.push(i);
if (job.k >= matches.length) return { error: "no match", labels, matches };
const b = buttons[matches[job.k]];
await b.scrollIntoViewIfNeeded().catch(() => {});
await b.click({ force: true, timeout: 8000 }).catch(() => {});
await page.waitForTimeout(1400);
const d = page.getByRole("menuitem", { name: /^Download/ });
await d.first().hover().catch(() => {});
await page.waitForTimeout(1000);
let w = page.getByRole("menuitem", { name: /^WAV/ });
if (!(await visible(w))) { await d.first().click().catch(() => {}); await page.waitForTimeout(1200); }
w = page.getByRole("menuitem", { name: /^WAV/ });
const wvis = await visible(w);
let clicked = false;
if (wvis) { try { await w.first().click({ timeout: 6000 }); clicked = true; } catch (e) {} }
await page.waitForTimeout(6000);
const reqs = await page.evaluate(() => window.__reqs || []);
const res = await page.evaluate(() => performance.getEntriesByType("resource").map((e) => e.name).filter((n) => /wav|audio|download|export|mq|media\.flowmusic/i.test(n)).slice(-20));
return { index: matches[job.k], label: labels[matches[job.k]], wvis, clicked, reqs: reqs.slice(-40), res };
"""


def step(tab, code, timeout_s, **job):
    with tempfile.TemporaryDirectory(prefix="mtrace-") as d:
        f = Path(d) / "step.js"
        f.write_text("const job = " + json.dumps(job) + ";\n" + (flow.JS / "lib.js").read_text(encoding="utf-8") + code, encoding="utf-8")
        _, out = flow.browse("execute", "--tab", tab, "--file", f, "--timeoutMs", str(timeout_s * 1000), timeout=timeout_s + 120)
    body = out.split("\n", 1)[1] if out.startswith("tab:") else out
    res = flow.first_json(body) if body.lstrip().startswith("{") else None
    if res is None:
        print("BODY", body[:1000])
        return {}
    return res


def main():
    title = sys.argv[1]
    k = int(sys.argv[2]) if len(sys.argv) > 2 else 0
    with flow.one_tab(URL, wait_s=300) as tab:
        print("PATCH", step(tab, PATCH_JS, 60))
        res = step(tab, CLICK_JS, 120, title=title, k=k)
        print(json.dumps(res, ensure_ascii=False)[:8000])


if __name__ == "__main__":
    main()
