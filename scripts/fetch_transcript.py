"""Save a YouTube video's captions as source/<id>-transcript/<id>-<slug>.txt (format in AGENTS.md).

Usage: python -X utf8 scripts/fetch_transcript.py <video id> [<video id> ...]
"""
import json, re, subprocess, sys, tempfile
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]


def fetch(vid: str) -> str:
    url = f"https://www.youtube.com/watch?v={vid}"
    done = list((ROOT / "source").glob(f"{vid}-transcript/*.txt"))
    if done:
        return f"exists {done[0].relative_to(ROOT)}"
    with tempfile.TemporaryDirectory() as tmp:
        subprocess.run(
            ["yt-dlp", "--skip-download", "--write-subs", "--write-auto-subs", "--sub-langs", "en,en-US,en-GB,en-orig",
             "--sub-format", "json3", "--write-info-json", "-o", f"{tmp}/v.%(ext)s", url],
            check=False, capture_output=True, text=True)
        info = json.loads(Path(tmp, "v.info.json").read_text("utf-8"))
        manual = [k for k in info.get("subtitles", {}) if k.startswith("en")]
        subs = {p.name.split(".")[1]: p for p in Path(tmp).glob("v.*.json3")}
        lang = next((k for k in [*manual, "en-orig", "en"] if k in subs), None)
        if lang is None:
            return f"no English captions for {vid}"
        events = json.loads(subs[lang].read_text("utf-8"))["events"]
    lines = []
    for e in events:
        text = re.sub(r"\s+", " ", "".join(s.get("utf8", "") for s in e.get("segs", []))).strip()
        if text:
            s = e["tStartMs"] // 1000
            lines.append(f"[{s // 60:02d}:{s % 60:02d}] {text}")
    slug = re.sub(r"[^a-z0-9]+", "-", info["title"].lower()).strip("-")[:70]
    out = ROOT / "source" / f"{vid}-transcript" / f"{vid}-{slug}.txt"
    out.parent.mkdir(parents=True, exist_ok=True)
    kind = "manual" if lang in manual else "auto"
    out.write_text(f"# {info['title']}\n# {url}\n# duration={info['duration']}s · source={kind} {lang} · "
                   f"built from JSON3 caption events\n" + "\n".join(lines) + "\n", "utf-8")
    words = sum(len(l.split()) - 1 for l in lines)
    return f"{out.relative_to(ROOT)} | {info['duration']}s | {kind} {lang} | {len(lines)} lines, {words} words"


for v in sys.argv[1:]:
    print(fetch(v))
