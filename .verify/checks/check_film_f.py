"""Film F checks: python check_film_f.py code | film   (run from the repo root)"""
import json, subprocess, sys
from pathlib import Path

F = Path("productions/son-thuy/f-cinema")


def code():
    py = sorted((F / "src").glob("*.py"))
    for p in py:
        compile(p.read_text(encoding="utf-8"), str(p), "exec")
        assert len(p.read_text(encoding="utf-8").splitlines()) <= 1000, f"{p} is over 1000 lines"
    js = sorted((F / "src").glob("*.json"))
    for p in js:
        json.loads(p.read_text(encoding="utf-8"))
    mods = sorted((F / "previs").glob("*.js"))
    for p in mods:
        r = subprocess.run(["node", "--check", str(p)], capture_output=True, text=True)
        assert r.returncode == 0, f"{p}: {r.stderr[-300:]}"
    assert not (F / "src/queue.py").exists(), "queue.py shadows the standard library"
    print(f"code_ok py={len(py)} json={len(js)} js={len(mods)}")


def film():
    shots = json.loads((F / "src/cut_full2.json").read_text(encoding="utf-8"))["shots"]
    want = sum(s["n"] for s in shots)
    out = subprocess.run(["ffprobe", "-v", "error", "-show_entries", "stream=codec_type,width,height,nb_frames",
                          "-of", "json", str(F / "film/full2.mp4")], capture_output=True, text=True, check=True).stdout
    st = {s["codec_type"]: s for s in json.loads(out)["streams"]}
    v = st["video"]
    assert "audio" in st, "no sound track"
    assert (v["width"], v["height"]) == (1920, 1080), (v["width"], v["height"])
    assert int(v["nb_frames"]) == want, f"film has {v['nb_frames']} frames, cut file says {want}"
    print(f"film_ok shots={len(shots)} frames={want} seconds={want / 24:.2f}")


{"code": code, "film": film}[sys.argv[1]]()
