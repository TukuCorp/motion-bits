"""Probe: open the track's 'More options' menu for a title and list menu items + recent chat tail."""
import json
import sys
import tempfile
from pathlib import Path

sys.path.insert(0, r"C:/Users/tukum/.claude/skills/banana/scripts")
import flow  # noqa: E402

URL = "https://www.flowmusic.app/session/326e9f6b-e905-4a11-8523-dda2c46a393e?t=true"
JS = r"""
await page.waitForTimeout(9000);
const title = job.title;
const more = page.getByRole("button", { name: "More options for " + title });
const n = await more.count();
let opened = false, err = "";
if (n > 0) {
  try {
    await more.last().scrollIntoViewIfNeeded().catch(() => {});
    await more.last().click({ timeout: 8000 });
    opened = true;
  } catch (e) { err = String(e).slice(0, 200); }
  await page.waitForTimeout(2000);
}
const items = [];
for (const it of await page.getByRole("menuitem").all()) {
  items.push({ text: (await it.innerText().catch(() => "")).replace(/\s+/g, " ").trim().slice(0, 60), dis: await it.getAttribute("aria-disabled").catch(() => null) });
}
const text = await bodyText();
return { n, opened, err, items, tail: text.slice(-700), url: page.url() };
"""


def main():
    title = sys.argv[1] if len(sys.argv) > 1 else "Mountain Flood"
    with flow.one_tab(URL, wait_s=900) as tab:
        with tempfile.TemporaryDirectory(prefix="mprobe-") as d:
            f = Path(d) / "probe.js"
            f.write_text("const job = " + json.dumps({"title": title}) + ";\n" + (flow.JS / "lib.js").read_text(encoding="utf-8") + JS, encoding="utf-8")
            _, raw = flow.browse("execute", "--tab", tab, "--file", f, "--timeoutMs", "120000", timeout=150)
    body = raw.split("\n", 1)[1] if raw.startswith("tab:") else raw
    res = flow.first_json(body) or {"raw": body[-2500:]}
    print(json.dumps(res, ensure_ascii=False, indent=1)[:4000])


if __name__ == "__main__":
    main()
