"""Inspect Flow Music Download -> WAV menu item DOM and network on click."""
import json
import sys
import tempfile
from pathlib import Path

sys.path.insert(0, r"C:/Users/tukum/.claude/skills/banana/scripts")
import flow  # noqa: E402

URL = "https://www.flowmusic.app/session/326e9f6b-e905-4a11-8523-dda2c46a393e?t=true"

JS_CODE = r"""
await page.keyboard.press("Escape");
await page.waitForTimeout(500);
const labels = [];
const buttons = [];
for (const b of await page.locator("button").all()) {
  const l = (await b.getAttribute("aria-label").catch(() => "")) || "";
  if (l.startsWith("More options for ")) { labels.push(l); buttons.push(b); }
}
const matches = [];
for (let i = 0; i < labels.length; i++) if (labels[i].includes(job.title)) matches.push(i);
if (job.k < 0 || job.k >= matches.length) return { labels, matches };
const b = buttons[matches[job.k]];
await b.scrollIntoViewIfNeeded().catch(() => {});
await b.click({ force: true, timeout: 8000 }).catch(() => {});
await page.waitForTimeout(1200);
const d = page.getByRole("menuitem", { name: /^Download/ });
await d.first().hover().catch(() => {});
await page.waitForTimeout(900);
const w = page.getByRole("menuitem", { name: /^WAV/ });
const html = await w.first().evaluate((el) => el.outerHTML.slice(0, 1500)).catch((e) => "ERR " + e);
const visited = [];
if (job.click) {
  try { await w.first().click({ timeout: 5000 }); } catch (e) {}
  await page.waitForTimeout(3000);
}
return { labels, matches, html, visited, url: page.url() };
"""


def step(tab, code, timeout_s, **job):
    with tempfile.TemporaryDirectory(prefix="mhtml-") as d:
        f = Path(d) / "step.js"
        f.write_text("const job = " + json.dumps(job) + ";\n" + (flow.JS / "lib.js").read_text(encoding="utf-8") + code, encoding="utf-8")
        _, out = flow.browse("execute", "--tab", tab, "--file", f, "--timeoutMs", str(timeout_s * 1000), timeout=timeout_s + 120)
    body = out.split("\n", 1)[1] if out.startswith("tab:") else out
    res = flow.first_json(body) if body.lstrip().startswith("{") else None
    if res is None:
        print("BODY", body[:1200])
        return {}
    return res


def main():
    title = sys.argv[1]
    k = int(sys.argv[2]) if len(sys.argv) > 2 else 0
    click = len(sys.argv) > 3 and sys.argv[3] == "click"
    with flow.one_tab(URL, wait_s=300) as tab:
        print(json.dumps(step(tab, JS_CODE, 150, title=title, k=k, click=click), ensure_ascii=False)[:4000])


if __name__ == "__main__":
    main()
