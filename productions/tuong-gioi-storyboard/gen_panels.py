"""Generate missing storyboard panels with agy image gen after the image-quota reset.
Usage: python -X utf8 gen_panels.py [--wait-until-utc 2026-12-08T13:35]"""
import json, subprocess, sys, time, shutil, datetime as dt
from pathlib import Path
from concurrent.futures import ThreadPoolExecutor
HERE = Path(__file__).resolve().parent
cfg = json.loads((HERE / 'beats.json').read_text(encoding='utf-8'))
AGY = shutil.which('agy.exe') or shutil.which('agy')
if '--wait-until-utc' in sys.argv:
    t = dt.datetime.fromisoformat(sys.argv[sys.argv.index('--wait-until-utc') + 1]).replace(tzinfo=dt.timezone.utc)
    while (d := (t - dt.datetime.now(dt.timezone.utc)).total_seconds()) > 0:
        print(f'waiting {d/60:.0f} min', flush=True); time.sleep(min(d, 600))
def job(style, b):
    out = HERE / 'panels' / style / f"{b['id']}.png"
    p = (f"Generate one image with your image generation tool and save it as PNG to {out.as_posix()} . Do nothing else. "
         f"Prompt: \"{cfg['style'][style]}. Scene: {b['scene']}.\" Reply only with the saved path or the error.")
    for attempt in range(4):
        r = subprocess.run([AGY, '-p', p, '--dangerously-skip-permissions', '--print-timeout', '300s'], capture_output=True, text=True, encoding='utf-8', errors='replace')
        if out.exists(): return f'OK {style}/{b["id"]}'
        tail = (r.stdout + r.stderr)[-300:]
        print(f'retry {style}/{b["id"]} #{attempt}: {tail}', flush=True)
        time.sleep(900 if '429' in tail or 'EXHAUSTED' in tail else 30)
    return f'FAIL {style}/{b["id"]}'
STYLES = sys.argv[sys.argv.index('--styles') + 1].split(',') if '--styles' in sys.argv else ['ink', 'flat', 'paper']
if '--after' in sys.argv:
    while not (HERE / sys.argv[sys.argv.index('--after') + 1]).exists(): time.sleep(120)
# One style at a time, in priority order, so the first style is complete before the next starts.
for s in STYLES:
    todo = [(s, b) for b in cfg['beats'] if not (HERE / 'panels' / s / f"{b['id']}.png").exists()]
    print('todo', s, len(todo), flush=True)
    with ThreadPoolExecutor(3) as ex:
        for res in ex.map(lambda a: job(*a), todo): print(res, flush=True)
    (HERE / 'panels' / f'DONE-{s}.txt').write_text(time.strftime('%F %T'), encoding='utf-8')
