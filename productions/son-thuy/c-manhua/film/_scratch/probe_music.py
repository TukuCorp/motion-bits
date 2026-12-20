"""Read-only probe #2: composer + message affordances on flowmusic.app session chat."""
import json
import sys
import tempfile
from pathlib import Path

sys.path.insert(0, r"C:/Users/tukum/.claude/skills/banana/scripts")
import flow  # noqa: E402

PROBE = r"""
await page.waitForTimeout(7000);
const dump = await page.evaluate(() => {
  const info = (e) => ({
    tag: e.tagName, type: e.getAttribute("type") || "", role: e.getAttribute("role") || "",
    label: e.getAttribute("aria-label") || "", ph: e.getAttribute("placeholder") || "",
    ce: e.getAttribute("contenteditable") || "", name: e.getAttribute("name") || "",
    text: (e.innerText || "").replace(/\s+/g, " ").trim().slice(0, 70),
    cls: (e.className && String(e.className).slice(0, 50)) || ""
  });
  const inputs = Array.from(document.querySelectorAll("textarea,input,[contenteditable=true]")).map(info).slice(0, 30);
  const buttons = Array.from(document.querySelectorAll("button")).map(info)
    .filter((b) => b.label || b.text).slice(0, 60);
  const audio = document.querySelectorAll("audio").length;
  const links = Array.from(document.querySelectorAll("a")).map((a) => (a.innerText || "").trim().slice(0, 40)).filter(Boolean).slice(0, 20);
  return { inputs, buttons, audio, links };
});
return dump;
"""


def main():
    with flow.one_tab("https://www.flowmusic.app/session?t=true", wait_s=600) as tab:
        with tempfile.TemporaryDirectory(prefix="mprobe-") as d:
            f = Path(d) / "probe.js"
            f.write_text("const job = {};\n" + (flow.JS / "lib.js").read_text(encoding="utf-8") + PROBE, encoding="utf-8")
            _, raw = flow.browse("execute", "--tab", tab, "--file", f, "--timeoutMs", "90000", timeout=120)
    body = raw.split("\n", 1)[1] if raw.startswith("tab:") else raw
    res = flow.first_json(body) or {"raw": body[-3000:]}
    print("INPUTS")
    for x in res.get("inputs", []):
        print(" ", x)
    print("BUTTONS")
    for b in res.get("buttons", []):
        print(" ", b)
    print("audio", res.get("audio"), "links", res.get("links"))


if __name__ == "__main__":
    main()
