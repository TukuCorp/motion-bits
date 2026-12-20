"""List DOM affordances (buttons/links) for a track title on Flow Music."""
import json
import sys
import tempfile
from pathlib import Path

sys.path.insert(0, r"C:/Users/tukum/.claude/skills/banana/scripts")
import flow  # noqa: E402

URL = "https://www.flowmusic.app/session/326e9f6b-e905-4a11-8523-dda2c46a393e?t=true"

JS = r"""
await page.waitForTimeout(6000);
const out = await page.evaluate((title) => {
  const res = { buttons: [], links: [], textHits: [] };
  for (const b of document.querySelectorAll("button")) {
    const s = (b.getAttribute("aria-label") || "") + " || " + (b.innerText || b.textContent || "").trim().slice(0, 60);
    if (s.includes(title)) res.buttons.push({ label: b.getAttribute("aria-label"), text: (b.innerText || "").slice(0, 60) });
  }
  for (const a of document.querySelectorAll("a")) {
    const s = (a.getAttribute("href") || "") + " || " + (a.innerText || "").trim().slice(0, 60);
    if (s.includes(title)) res.links.push({ href: a.getAttribute("href"), text: (a.innerText || "").slice(0, 60) });
  }
  for (const el of document.querySelectorAll("*")) {
    if (el.children.length === 0 && (el.textContent || "").trim() === title) {
      let p = el, chain = [];
      for (let i = 0; i < 6 && p; i++) { chain.push({ tag: p.tagName, cls: (p.className || "").toString().slice(0, 80), attrs: Array.from(p.attributes || []).filter((a) => a.name.startsWith("data-") || a.name === "href").map((a) => a.name + "=" + a.value).slice(0, 6) }); p = p.parentElement; }
      res.textHits.push(chain);
    }
  }
  return res;
}, job.title);
return out;
"""


def main():
    title = sys.argv[1]
    with flow.one_tab(URL, wait_s=300) as tab:
        with tempfile.TemporaryDirectory() as d:
            f = Path(d) / "s.js"
            f.write_text("const job = " + json.dumps({"title": title}) + ";\n" + (flow.JS / "lib.js").read_text(encoding="utf-8") + JS, encoding="utf-8")
            _, raw = flow.browse("execute", "--tab", tab, "--file", f, "--timeoutMs", "60000", timeout=120)
    body = raw.split("\n", 1)[1] if raw.startswith("tab:") else raw
    print(body[:6000])


if __name__ == "__main__":
    main()
