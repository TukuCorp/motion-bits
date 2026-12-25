"""Run steps in order: "edit:c21" = free still edit from keys/<id>.edit.txt, "take:c2:3:b" = paid take (id, seconds, suffix; painted stills only). A failed paid take stops the queue."""
import subprocess, sys
from pathlib import Path
F = Path(__file__).resolve().parents[1]
STILLS = {"c1": ["c11", "c12", "c13"], "c2": ["c21", "c22", "c23"], "c3": ["c31", "c32a", "c32b", "c33"], "c4": ["c41", "c42", "c43"], "c34": ["c34a", "c34b", "c34c"]}
BAN = Path.home() / ".claude/skills/banana/scripts/banana.py"
def sh(*a):
    r = subprocess.run([sys.executable, "-X", "utf8", *map(str, a)], capture_output=True, text=True, encoding="utf-8")
    return r.returncode, (r.stdout + r.stderr)[-500:]
for step in sys.argv[1:]:
    kind, k, *x = step.split(":")
    if kind == "edit":
        src, new = F / f"keys/v1/{k}.png", F / f"keys/{k}.new.png"
        for _ in range(2):
            code, o = sh(BAN, "image", "--prompt", f"@{F / f'keys/{k}.edit.txt'}", "--ref", src, "--out", new, "--size", "1920x1080", "--project", "son-thuy")
            if new.exists():
                new.replace(F / f"keys/{k}.png"); print(step, "ok", flush=True); break
            print(step, "failed", o, flush=True)
    else:
        sec, suf = x
        code, o = sh(F.parent / "d-graphic/src/omni.py", "--video", F / f"previs/out/{k}.mp4", "--ref", *[F / f"keys/{s}.png" for s in STILLS[k]], "--prompt", f"@{F / f'prompts/{k}.txt'}", "--seconds", sec, "--res", "720p", "--project", "son-thuy-f", "--cap", "60", "--out", F / f"takes/{k}{suf}.mp4")
        print(step, "exit", code, o, flush=True)
        if code:
            sys.exit(1)
print("queue done", flush=True)
