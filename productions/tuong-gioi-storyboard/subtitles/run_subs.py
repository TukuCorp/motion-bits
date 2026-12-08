"""Wait for the panel job (panels/DONE.txt), then have agy write the subtitles."""
import subprocess, shutil, time
from pathlib import Path
HERE = Path(__file__).resolve().parent
done = HERE.parent / 'panels' / 'DONE-ink.txt'
while not done.exists():
    print('waiting for panels', flush=True); time.sleep(300)
AGY = shutil.which('agy.exe') or shutil.which('agy')
p = f"Read the brief {(HERE / 'brief-subs.md').as_posix()} and execute it fully. Work in {HERE.as_posix()}."
for attempt in range(3):
    r = subprocess.run([AGY, '-p', p, '--dangerously-skip-permissions', '--print-timeout', '900s'], cwd=HERE, capture_output=True, text=True, encoding='utf-8', errors='replace')
    print((r.stdout + r.stderr)[-800:], flush=True)
    if (HERE / 'subs.json').exists(): break
    time.sleep(600)
(HERE / 'SUBS_DONE.txt').write_text(time.strftime('%F %T'), encoding='utf-8')
