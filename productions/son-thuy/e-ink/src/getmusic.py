"""Download finished Flow Music tracks by title: python -X utf8 getmusic.py "Delta Clash" ../audio/score"""
import json, sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / "d-graphic/src"))
import music_chat as m
title, prefix, n = sys.argv[1], Path(sys.argv[2]), 0
with m.flow.one_tab(m.URL, wait_s=1800) as tab:
    m.step(tab, "await page.waitForTimeout(15000); await page.screenshot().catch(() => {}); return {ok: true};", 60)
    for i in range(3):
        before = m.flow.listing(".wav")
        g = m.step(tab, m.GET_JS, 420, title=title, index=i)
        if g.get("error"): break
        raw = m.flow.new_file(before, ".wav", timeout_s=120); data = raw.read_bytes()
        if any(p.read_bytes() == data for p in prefix.parent.glob(prefix.name + "-*.wav")): raw.unlink(); continue
        n += 1; out = prefix.parent / f"{prefix.name}-{n}.wav"; out.write_bytes(data); raw.unlink()
        m.flow.log(kind="music", project="son-thuy", out=str(out), credits=0, title=title); print(out, len(data))
print("done", n)
