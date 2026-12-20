"""Probe Flow Music track menu -> Download submenu -> report visible items (no download click)."""
import json
import sys
import tempfile
from pathlib import Path

sys.path.insert(0, r"C:/Users/tukum/.claude/skills/banana/scripts")
import flow  # noqa: E402

URL = "https://www.flowmusic.app/session/326e9f6b-e905-4a11-8523-dda2c46a393e?t=true"

JS_CODE = r"""
await page.keyboard.press("Escape");
await page.waitForTimeout(600);
const more = page.getByRole("button", { name: /More options for / });
await waitFor(async () => (await more.count()) > 0, 45000, 1500, "option buttons");
const total = await more.count();
const labels = [];
for (let i = 0; i < total; i++) labels.push((await more.nth(i).getAttribute("aria-label").catch(() => "")) || "");
return { total, labels: labels.filter((l) => l.includes(job.title)) };
"""

JS_CLICK = r"""
await page.keyboard.press("Escape");
await page.waitForTimeout(400);
const more = page.getByRole("button", { name: "More options for " + job.title });
const n = await more.count();
if (job.index >= n) return { error: "only " + n, count: n };
await more.nth(job.index).click({ force: true, timeout: 8000 }).catch(() => {});
await page.waitForTimeout(1200);
const d = page.getByRole("menuitem", { name: /^Download/ });
const vis = await visible(d).catch(() => false);
await d.first().hover().catch(() => {});
await page.waitForTimeout(900);
let items = [];
for (const it of await page.getByRole("menuitem").all()) {
  items.push({ text: (await it.innerText().catch(() => "")).replace(/\s+/g, " ").trim(), dis: await it.getAttribute("aria-disabled").catch(() => null), vis: await it.isVisible().catch(() => false) });
}
return { n, vis, items };
"""


def step(tab, code, timeout_s, **job):
    with tempfile.TemporaryDirectory(prefix="mprobe-") as d:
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
    with flow.one_tab(URL, wait_s=300) as tab:
        print(json.dumps(step(tab, JS_CODE, 120, title=title), ensure_ascii=False))
        for i in range(int(sys.argv[2]) if len(sys.argv) > 2 else 2):
            print("CLICK", i, json.dumps(step(tab, JS_CLICK, 120, title=title, index=i), ensure_ascii=False))


if __name__ == "__main__":
    main()
