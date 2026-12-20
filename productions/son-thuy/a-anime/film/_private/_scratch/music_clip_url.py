"""Click Play <title> on Flow Music and capture the media.flowmusic.app clip URL it streams."""
import json
import sys
import tempfile
from pathlib import Path

sys.path.insert(0, r"C:/Users/tukum/.claude/skills/banana/scripts")
import flow  # noqa: E402

URL = "https://www.flowmusic.app/session/326e9f6b-e905-4a11-8523-dda2c46a393e?t=true"

JS = r"""
await page.keyboard.press("Escape");
await page.waitForTimeout(500);
const before = await page.evaluate(() => performance.getEntriesByType("resource").map((e) => e.name));
const clicked = await page.evaluate((title) => {
  const btn = Array.from(document.querySelectorAll("button")).find((b) => (b.getAttribute("aria-label") || "").startsWith("Play " + title));
  if (!btn) return false;
  btn.scrollIntoView({ block: "center" });
  btn.click();
  return true;
}, job.title);
if (!clicked) return { error: "no play button", title: job.title };
let found = [];
for (let i = 0; i < 15 && !found.length; i++) {
  await page.waitForTimeout(1000);
  const now = await page.evaluate(() => performance.getEntriesByType("resource").map((e) => e.name));
  const fresh = now.filter((u, idx) => !before.includes(u) && /\/clips\/.*\.m4a|\.m4a|\.mp3|\.wav/.test(u));
  found = fresh;
}
const song = await page.evaluate((title) => {
  const a = Array.from(document.querySelectorAll("a")).find((x) => (x.innerText || "").trim() === title);
  return a ? a.getAttribute("href") : null;
}, job.title);
return { clicked, fresh: found.slice(-5), song };
"""


def main():
    title = sys.argv[1]
    with flow.one_tab(URL, wait_s=300) as tab:
        with tempfile.TemporaryDirectory() as d:
            f = Path(d) / "s.js"
            f.write_text("const job = " + json.dumps({"title": title}) + ";\n" + (flow.JS / "lib.js").read_text(encoding="utf-8") + JS, encoding="utf-8")
            _, raw = flow.browse("execute", "--tab", tab, "--file", f, "--timeoutMs", "90000", timeout=150)
    body = raw.split("\n", 1)[1] if raw.startswith("tab:") else raw
    print(body[:3000])


if __name__ == "__main__":
    main()
