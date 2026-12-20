"""Probe a Flow project chat and recover its latest generated image without a new generation.

Usage: python -X utf8 film/_scratch/rescue_image.py <chat-url> <out.png> [--probe-only]
"""
import json
import sys
import tempfile
from pathlib import Path

sys.path.insert(0, r"C:/Users/tukum/.claude/skills/banana/scripts")
import assets  # noqa: E402
import flow  # noqa: E402

PROBE_JS = r"""
let txt = "";
for (let i = 0; i < 24; i++) {
  txt = await bodyText().catch(() => "");
  if (txt.length > 400) break;
  await page.waitForTimeout(2500);
}
await page.waitForTimeout(3000);
txt = await bodyText().catch(() => txt);
const tiles = await page.getByRole("button", { name: "Open image in editor" }).count().catch(() => -1);
const stop = await page.getByRole("button", { name: "Stop" }).count().catch(() => -1);
const vids = await page.getByRole("button", { name: /Video|Play|Download/i }).count().catch(() => -1);
return { len: txt.length, tiles, stop, vids, url: page.url(), textHead: txt.slice(0, 700), textTail: txt.slice(-1400) };
"""


def main():
    url, out = sys.argv[1], Path(sys.argv[2])
    probe_only = "--probe-only" in sys.argv
    with flow.one_tab(url, wait_s=2400) as tab:
        with tempfile.TemporaryDirectory(prefix="probe-") as d:
            f = Path(d) / "probe.js"
            f.write_text("const job = {};\n" + (flow.JS / "lib.js").read_text(encoding="utf-8") + PROBE_JS, encoding="utf-8")
            _, raw = flow.browse("execute", "--tab", tab, "--file", f, "--timeoutMs", "60000", timeout=90)
        body = raw.split("\n", 1)[1] if raw.startswith("tab:") else raw
        res = flow.first_json(body) or {"raw": body[-1200:]}
        print("PROBE", json.dumps(res, ensure_ascii=False), flush=True)
        if probe_only:
            return
        if (res.get("tiles") or 0) < 1:
            raise SystemExit("no image tile in chat")
        before = flow.listing(".png", ".jpg", ".jpeg", ".webp")
        g = flow.step(tab, "image_get", 480, labels=["2K Original size", "2K Upscaled", "1K Original size"])
        rawf = flow.new_file(before, ".png", ".jpg", ".jpeg", ".webp")
    im = assets.save_image(rawf, out, (1920, 1080))
    rawf.unlink(missing_ok=True)
    print(json.dumps({"out": str(out), **assets.check(out), "source": g["label"], "chat": url, "mode": im.mode}, ensure_ascii=False))


if __name__ == "__main__":
    main()
