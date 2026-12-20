"""Debug Flow Music list + one WAV download attempt with network/DOM trace."""
import json
import sys
import tempfile
from pathlib import Path

sys.path.insert(0, r"C:/Users/tukum/.claude/skills/banana/scripts")
import flow  # noqa: E402

URL = "https://www.flowmusic.app/session/326e9f6b-e905-4a11-8523-dda2c46a393e?t=true"

LIST_JS = r"""
await page.waitForTimeout(2000);
const labels = [];
for (const b of await page.locator("button").all()) {
  const l = (await b.getAttribute("aria-label").catch(() => "")) || "";
  if (l.startsWith("More options for ")) labels.push(l);
}
return { labels, n: labels.length };
"""

CLICK_JS = r"""
await page.keyboard.press("Escape");
await page.waitForTimeout(500);
const labels = [];
const buttons = [];
for (const b of await page.locator("button").all()) {
  const l = (await b.getAttribute("aria-label").catch(() => "")) || "";
  if (l.startsWith("More options for ")) { labels.push(l); buttons.push(b); }
}
if (job.index >= buttons.length) return { error: "index", n: buttons.length, labels };
const b = buttons[job.index];
await b.scrollIntoViewIfNeeded().catch(() => {});
await b.click({ force: true, timeout: 8000 }).catch((e) => {});
await page.waitForTimeout(1200);
const d = page.getByRole("menuitem", { name: /^Download/ });
const dvis = await d.first().isVisible().catch(() => false);
await d.first().hover().catch(() => {});
await page.waitForTimeout(900);
const w = page.getByRole("menuitem", { name: /^WAV/ });
const wvis = await w.first().isVisible().catch(() => false);
let clicked = false;
if (wvis) {
  try { await w.first().click({ timeout: 5000 }); clicked = true; } catch (e) { return { label: labels[job.index], dvis, wvis, clicked, err: String(e).slice(0, 200) }; }
}
await page.waitForTimeout(4000);
return { label: labels[job.index], dvis, wvis, clicked, labels };
"""


def step(tab, code, timeout_s, **job):
    with tempfile.TemporaryDirectory(prefix="mlist-") as d:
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
    before = flow.listing(".wav", ".mp3", ".m4a")
    with flow.one_tab(URL, wait_s=300) as tab:
        print("LIST", json.dumps(step(tab, LIST_JS, 120), ensure_ascii=False))
        idx = int(sys.argv[1]) if len(sys.argv) > 1 else -1
        if idx >= 0:
            print("CLICK", json.dumps(step(tab, CLICK_JS, 120, index=idx), ensure_ascii=False))
    after = flow.listing(".wav", ".mp3", ".m4a")
    fresh = {str(p): m for p, m in after.items() if before.get(p) != m}
    print("FRESH", json.dumps(fresh))


if __name__ == "__main__":
    main()
