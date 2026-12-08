"""Re-run gen_panels.py until every panel of a style exists, one style at a time (ink, flat, paper).
agy's image model returned 503 'no capacity' on 2026-12-08; gen_panels gives up after 4 tries, so this loop re-runs it.
Stops at --until-utc (default 2026-12-08T19:30, i.e. 02:30 ICT)."""
import json, subprocess, sys, time, datetime as dt
from pathlib import Path
HERE = Path(__file__).resolve().parent.parent
beats = [b['id'] for b in json.loads((HERE / 'beats.json').read_text(encoding='utf-8'))['beats']]
until = dt.datetime.fromisoformat(sys.argv[sys.argv.index('--until-utc') + 1] if '--until-utc' in sys.argv else '2026-12-08T19:30').replace(tzinfo=dt.timezone.utc)
def missing(s): return [b for b in beats if not (HERE / 'panels' / s / f'{b}.png').exists()]
for s in ['ink', 'flat', 'paper']:
    while missing(s) and dt.datetime.now(dt.timezone.utc) < until:
        print(time.strftime('%T'), s, 'missing', missing(s), flush=True)
        subprocess.run([sys.executable, '-X', 'utf8', str(HERE / 'gen_panels.py'), '--styles', s])
        if missing(s): time.sleep(600)
    print(time.strftime('%T'), s, 'done' if not missing(s) else 'gave up', flush=True)
