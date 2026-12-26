"""One Omni shot from one text file: free still, live price, one 10 s native 720p take, frame sheet, motion check, join.

  python -X utf8 scripts/omni_shot.py shots/clash.txt            free: paints the still, or pulls it from an earlier take, then stops
  python -X utf8 scripts/omni_shot.py shots/clash.txt --pay 30   buys the take if the live price is exactly 30, then checks it
  python -X utf8 scripts/omni_shot.py shots/clash.txt --check    checks a take that is already on disk
  python -X utf8 scripts/omni_shot.py shots/clash.txt --fetch    collects a paid take whose download failed, without buying again

The shot file holds settings, then the prompts:

  project: son-thuy-omni-test      ledger name the credits count under
  cap: 150                         most credits that project may ever spend
  refs: ../stills/action.png, ...  reference pictures for the still, in prompt order (paths from the shot file)
  start: clash.mp4 230             instead of refs and a STILL part: open on frame 230 of an earlier take and join the two
  STILL
  <prompt for the still>
  TAKE
  <prompt for the take>

Results sit beside the shot file: <name>.png, <name>.mp4, <name>.sheet.jpg, <name>.check.json, and <name>.joined.mp4 with `start`.
Look at the still before paying: the take copies its pose, so a wrong still cannot be fixed by the prompt.
"""
import argparse, json, re, shutil, subprocess, sys, tempfile, time
from pathlib import Path
from types import SimpleNamespace

ROOT = Path(__file__).resolve().parents[1]
sys.path[:0] = [str(ROOT / "scripts"), str(ROOT / "productions/son-thuy/d-graphic/src")]
import motion_check  # noqa: E402
import omni  # noqa: E402
from flow import Stop  # noqa: E402

BANANA = Path.home() / ".claude/skills/banana/scripts/banana.py"
SECONDS, FPS = 10, 24


def read(path):
    """Settings above the first part, then STILL and TAKE. Anything missing or misspelt stops here, before the browser opens."""
    path = Path(path).resolve()
    shot, part = {"STILL": [], "TAKE": []}, None
    for line in path.read_text(encoding="utf-8").splitlines():
        if line.strip() in ("STILL", "TAKE"):
            part = line.strip()
        elif part:
            shot[part].append(line)
        elif line.strip():
            key, _, value = line.partition(":")
            if key.strip() not in ("project", "cap", "refs", "start"):
                raise Stop(f"unknown setting '{key.strip()}' in {path.name}")
            shot[key.strip()] = value.strip()
    shot.update({k: "\n".join(shot[k]).strip() for k in ("STILL", "TAKE")})
    lacking = [k for k in ("project", "cap", "TAKE") if not shot.get(k)]
    if lacking or bool(shot["STILL"]) == bool(shot.get("start")):
        raise Stop(f"{path.name} needs project, cap, TAKE, and either STILL or start" + (f"; missing {', '.join(lacking)}" if lacking else ""))
    shot["cap"] = int(shot["cap"])
    shot["refs"] = [str((path.parent / r.strip()).resolve()) for r in shot.get("refs", "").split(",") if r.strip()]
    if shot.get("start"):
        clip, frame = shot["start"].rsplit(None, 1)
        if int(frame) < 12:
            raise Stop("start needs frame 12 or later: the join is measured against the 12 steps before it")
        shot["start"] = ((path.parent / clip).resolve(), int(frame))

    def beside(ending):
        return path.parent / (path.stem + ending)
    return SimpleNamespace(**{k.lower(): v for k, v in {"start": None, **shot}.items()}, name=path.stem,
                           png=beside(".png"), mp4=beside(".mp4"), sheet=beside(".sheet.jpg"), report=beside(".check.json"), joined=beside(".joined.mp4"))


def still(s):
    if s.start:
        clip, frame = s.start
        subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-i", str(clip), "-vf", f"select=eq(n\\,{frame})", "-frames:v", "1", str(s.png)], check=True)
        if not s.png.exists():
            raise Stop(f"{clip.name} has no frame {frame}")
        return
    r = subprocess.run([sys.executable, "-X", "utf8", str(BANANA), "image", "--project", s.project, "--prompt", s.still, "--size", "1920x1080", "--out", str(s.png), "--ref", *s.refs], stdout=subprocess.PIPE, text=True, encoding="utf-8")
    if r.returncode:
        raise Stop(json.loads(r.stdout)["stopped"])


def pay(s, price):
    """omni.py refuses any live price but 30, and anything that would take the project over its cap."""
    if price != 3 * SECONDS:
        raise Stop(f"a {SECONDS} s 720p take costs {3 * SECONDS} credits; --pay {price} does not match")
    if not s.png.exists():
        raise Stop("no still yet: run without --pay first, and look at it")
    if s.mp4.exists() or omni.bought(s.mp4):
        raise Stop(f"{s.name} was already bought; use --check or --fetch, or copy the shot file to a new name for a second take")
    omni.LABELS = ["720p Original size", "720p Upscaled", "1080p Upscaled"]  # the original keeps the true last frame for a join
    return omni.run(SimpleNamespace(video=None, ref=[str(s.png)], prompt=s.take, seconds=SECONDS, res="720p", project=s.project, cap=s.cap, out=str(s.mp4), dry_run=False))


# The clip's player on the chat page: its source is a short-lived signed link, which curl can save when Flow's own download stalls.
PLAYER = '''const wake = async (n) => { for (let i = 0; i < n; i++) { await page.screenshot().catch(() => {}); await page.waitForTimeout(800); } };
await wake(6); await page.getByRole("button", { name: "Videos", exact: true }).first().click({ timeout: 20000 }); await wake(3);
const g = await page.evaluate(() => { const e = Array.from(document.querySelectorAll("[role=group]")).find(e => { const r = e.getBoundingClientRect(); return r.width > 180 && r.height > 100; }); if (!e) return null; const r = e.getBoundingClientRect(); return [r.x + r.width / 2, r.y + Math.min(r.height, innerHeight - r.y) / 2]; });
if (!g) return { src: null }; await page.mouse.click(g[0], g[1]); await page.waitForTimeout(6000);
return { src: await page.evaluate(() => { const v = document.querySelector("video"); return v && v.currentSrc; }) };'''


def fetch(s):
    """Collect a take that is in the ledger as paid but not on disk. Never presses Approve, so it cannot spend."""
    row = omni.bought(s.mp4)
    if not row or s.mp4.exists():
        raise Stop(f"{s.mp4.name} is already on disk" if row else f"{s.name} was never bought; use --pay")
    with tempfile.TemporaryDirectory() as t:
        js = Path(t) / "player.js"
        js.write_text(PLAYER, encoding="utf-8")
        with omni.flow.one_tab(row["chat"]) as tab:
            time.sleep(6)
            _, text = omni.flow.browse("execute", "--tab", tab, "--file", js, "--timeoutMs", 60000, timeout=80)
        link = re.search(r'https://flow-content\.google/video/[^"\s]+', text)
        if not link:
            raise Stop("no clip on the chat page yet; wait a few minutes and run --fetch again. If the chat shows it was never approved, nothing was spent: copy the shot file to a new name")
        part = Path(t) / "clip.mp4"
        subprocess.run(["curl", "-sS", "-L", "--fail", "--max-time", "60", "-o", str(part), link[0]], check=True)
        shutil.move(str(part), s.mp4)


def check(s):
    """What the frames can show. Whether it looks right at speed, and how it sounds, still needs a person."""
    f = motion_check.frames(s.mp4)
    out = {"clip": s.mp4.name, **motion_check.motion(f), "step_from_still": round(motion_check.step(motion_check.frames(s.png)[0], f[0]), 2)}
    motion_check.sheet(s.mp4, s.sheet, 0, len(f) / FPS, 3)
    if s.start:
        out["join"] = motion_check.join(s.start[0], s.start[1], s.mp4, 1, s.joined)
    s.report.write_text(json.dumps(out, indent=1), encoding="utf-8")
    return out


def main(argv=None):
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    p.add_argument("shot")
    g = p.add_mutually_exclusive_group()
    g.add_argument("--pay", type=int, metavar="CREDITS"); g.add_argument("--check", action="store_true"); g.add_argument("--fetch", action="store_true")
    a = p.parse_args(argv)
    try:
        s = read(a.shot)
        if a.pay is not None:
            pay(s, a.pay)
        elif a.fetch:
            fetch(s)
        elif not a.check:
            if not s.png.exists():
                still(s)
            print(json.dumps({"still": str(s.png), "next": f"look at it, then run again with --pay {3 * SECONDS}; delete it to paint another"}))
            return 0
        print(json.dumps(check(s)))
        return 0
    except (Stop, ValueError) as e:
        print(json.dumps({"stopped": str(e)}))
        return 2


if __name__ == "__main__":
    sys.exit(main())
