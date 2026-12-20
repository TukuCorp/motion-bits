"""List media clip URLs on Flow Music after clicking Play <title> (all matching, fresh or not)."""
import json
import sys
import tempfile
from pathlib import Path

sys.path.insert(0, r"C:/Users/tukum/.claude/skills/banana/scripts")
import flow  # noqa: E402

URL = "https://www.flowmusic.app/session/326e9f6b-e905-4a11-8523-dda2c46a393e?t=true"

JS = r"""
await page.waitForTimeout(5000);
const clicked = await page.evaluate((title) => {
  const btn = Array.from(document.querySelectorAll("button")).find((b) => (b.getAttribute("aria-label") || "").startsWith("Play " + title));
  if (!btn) return false;
  btn.scrollIntoView({ block: "center" });
  btn.click();
  return true;
}, job.title);
await page.waitForTimeout(6000);
const out = await page.evaluate(() => {
  const clips = performance.getEntriesByType("resource").map((e) => e.name).filter((u) => /\/clips\/|\.m4a|\.mp3|\.wav|stream|audio/i.test(u));
  const audio = Array.from(document.querySelectorAll("audio, video")).map((a) => ({ tag: a.tagName, src: a.src, cur: a.currentSrc, html: a.outerHTML.slice(0, 300) }));
  const titleNow = document.title;
  return { clips, audio, titleNow };
});
return { clicked, ...out };
"""


def main():
    title = sys.argv[1]
    with flow.one_tab(URL, wait_s=300) as tab:
        with tempfile.TemporaryDirectory() as d:
            f = Path(d) / "s.js"
            f.write_text("const job = " + json.dumps({"title": title}) + ";\n" + (flow.JS / "lib.js").read_text(encoding="utf-8") + JS, encoding="utf-8")
            _, raw = flow.browse("execute", "--tab", tab, "--file", f, "--timeoutMs", "90000", timeout=150)
    body = raw.split("\n", 1)[1] if raw.startswith("tab:") else raw
    print(body[:4000])


if __name__ == "__main__":
    main()
