"""Probe 3: force-click 'More options for <title>' (nth 0..2) and list menu items."""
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
const more = page.getByRole("button", { name: /More options for / });
const total = await more.count();
for (let idx = 0; idx < total; idx++) {
  const lab = (await more.nth(idx).getAttribute("aria-label").catch(() => "")) || "";
  if (!lab.includes(job.title)) continue;
  await page.keyboard.press("Escape");
  await page.waitForTimeout(400);
  let clicked = false, err = "";
  try { await more.nth(idx).click({ force: true, timeout: 8000 }); clicked = true; } catch (e) { err = String(e).slice(0, 160); }
  await page.waitForTimeout(1800);
  const items = [];
  for (const it of await page.getByRole("menuitem").all()) {
    items.push({ text: (await it.innerText().catch(() => "")).replace(/\s+/g, " ").trim().slice(0, 50), dis: await it.getAttribute("aria-disabled").catch(() => null) });
  }
  out.push({ idx, lab, clicked, err, items });
}
return { total, out };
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
