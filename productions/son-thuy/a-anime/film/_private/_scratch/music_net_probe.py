"""Probe Flow Music page for audio/media resource URLs (to fetch track bytes through the page)."""
import json
import sys
import tempfile
from pathlib import Path

sys.path.insert(0, r"C:/Users/tukum/.claude/skills/banana/scripts")
import flow  # noqa: E402

URL = "https://www.flowmusic.app/session/326e9f6b-e905-4a11-8523-dda2c46a393e?t=true"

JS_CODE = r"""
await page.waitForTimeout(3000);
const info = await page.evaluate(() => {
  const res = performance.getEntriesByType("resource").map((e) => e.name).filter((n) => /audio|wav|mp3|m4a|media|track|music|song|stream|blob/i.test(n));
  const media = Array.from(document.querySelectorAll("audio, video")).map((x) => ({ tag: x.tagName, src: x.getAttribute("src"), html: x.outerHTML.slice(0, 400) }));
  const scripts = performance.getEntriesByType("resource").map((e) => e.name).slice(-8);
  return { n: res.length, res: res.slice(-25), media, scripts };
});
return { info, url: page.url(), globals: { files: typeof files, fetch: typeof fetch, snapshot: typeof snapshot } };
"""


def step(tab, code, timeout_s, **job):
    with tempfile.TemporaryDirectory(prefix="mnet-") as d:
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
    with flow.one_tab(URL, wait_s=300) as tab:
        print(json.dumps(step(tab, JS_CODE, 120), ensure_ascii=False)[:5000])


if __name__ == "__main__":
    main()
