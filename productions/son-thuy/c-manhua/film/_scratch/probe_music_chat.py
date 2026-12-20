"""Read-only: print the recent chat text of the shared Flow Music session to see what the Producer answered."""
import json
import sys
import tempfile
from pathlib import Path

sys.path.insert(0, r"C:/Users/tukum/.claude/skills/banana/scripts")
import flow  # noqa: E402

PROBE = r"""
await page.waitForTimeout(9000);
const txt = await bodyText();
const marks = ["bronze-age mountain-and-flood", "trống war drums", "manhua mood", "candidate A", "candidate B"];
let cut = Math.max(0, txt.length - 5000);
for (const m of marks) { const i = txt.lastIndexOf(m); if (i >= 0) cut = Math.min(cut, Math.max(0, i - 200)); break; }
if (txt.lastIndexOf("candidate A") > 0) cut = Math.min(cut, txt.lastIndexOf("candidate A") - 400);
// also collect titles of "More options for" buttons in DOM order
const names = [];
for (const b of await page.getByRole("button", { name: /^More options for / }).all()) {
  const l = await b.getAttribute("aria-label").catch(() => ""); if (l) names.push(l.replace(/^More options for /, ""));
}
return { len: txt.length, names: names.slice(0, 14), excerpt: txt.slice(cut, cut + 3800) };
"""


def main():
    with flow.one_tab("https://www.flowmusic.app/session/326e9f6b-e905-4a11-8523-dda2c46a393e?t=true", wait_s=600) as tab:
        with tempfile.TemporaryDirectory(prefix="mprobe-") as d:
            f = Path(d) / "probe.js"
            f.write_text("const job = {};\n" + (flow.JS / "lib.js").read_text(encoding="utf-8") + PROBE, encoding="utf-8")
            _, raw = flow.browse("execute", "--tab", tab, "--file", f, "--timeoutMs", "90000", timeout=120)
    body = raw.split("\n", 1)[1] if raw.startswith("tab:") else raw
    res = flow.first_json(body) or {"raw": body[-3000:]}
    print("NAMES:", res.get("names"))
    print("EXCERPT:\n", res.get("excerpt") or res)


if __name__ == "__main__":
    main()
