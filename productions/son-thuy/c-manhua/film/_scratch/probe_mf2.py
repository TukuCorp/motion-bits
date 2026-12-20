"""Probe 2: for each 'More options for <title>' button, evaluate-click it and list the menu items."""
import json
import sys
import tempfile
from pathlib import Path

sys.path.insert(0, r"C:/Users/tukum/.claude/skills/banana/scripts")
import flow  # noqa: E402

URL = "https://www.flowmusic.app/session/326e9f6b-e905-4a11-8523-dda2c46a393e?t=true"
JS = r"""
await page.waitForTimeout(9000);
const out = [];
const n = await page.getByRole("button", { name: "More options for " + job.title }).count();
for (let idx = 0; idx < n && idx < 4; idx++) {
  await page.keyboard.press("Escape");
  await page.waitForTimeout(500);
  const info = await page.evaluate((title, i) => {
    const want = "More options for " + title;
    const all = Array.from(document.querySelectorAll('button,[role="button"],a'));
    const bs = all.filter((b) => { const l = (b.getAttribute("aria-label") || ""); return l.includes("More options") && l.includes(title); });
    const el = bs[i];
    if (!el) return { found: false, labels: all.map((b) => b.getAttribute("aria-label") || "").filter((l) => l.includes("More options")).slice(0, 8) };
    const r = el.getBoundingClientRect();
    const top = document.elementFromPoint(r.left + r.width / 2, r.top + r.height / 2);
    el.scrollIntoView({ block: "center" });
    el.click();
    return { found: true, tag: el.tagName, rect: [Math.round(r.x), Math.round(r.y), Math.round(r.width), Math.round(r.height)], coveredBy: top ? (top.tagName + "." + String(top.className).slice(0, 40)) : "", inline: top === el || el.contains(top) };
  }, job.title, idx);
  await page.waitForTimeout(1800);
  const items = [];
  for (const it of await page.getByRole("menuitem").all()) {
    items.push({ text: (await it.innerText().catch(() => "")).replace(/\s+/g, " ").trim().slice(0, 50), dis: await it.getAttribute("aria-disabled").catch(() => null) });
  }
  const dialogs = await page.getByRole("dialog").count().catch(() => 0);
  out.push({ idx, info, items, dialogs });
}
return { n, out };
"""


def main():
    title = sys.argv[1] if len(sys.argv) > 1 else "Mountain Flood"
    with flow.one_tab(URL, wait_s=900) as tab:
        with tempfile.TemporaryDirectory(prefix="mprobe-") as d:
            f = Path(d) / "probe.js"
            f.write_text("const job = " + json.dumps({"title": title}) + ";\n" + (flow.JS / "lib.js").read_text(encoding="utf-8") + JS, encoding="utf-8")
            _, raw = flow.browse("execute", "--tab", tab, "--file", f, "--timeoutMs", "150000", timeout=180)
    body = raw.split("\n", 1)[1] if raw.startswith("tab:") else raw
    res = flow.first_json(body) or {"raw": body[-2500:]}
    print(json.dumps(res, ensure_ascii=False, indent=1)[:5000])


if __name__ == "__main__":
    main()
