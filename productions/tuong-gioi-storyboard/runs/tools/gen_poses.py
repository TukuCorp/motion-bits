"""Pilot pose drawings + depth plates via agy image edit. Sequential (image quota). Writes DONE-<beat>.txt per beat."""
import subprocess, shutil, time, sys
from pathlib import Path
import cv2
SB = Path(__file__).resolve().parents[2]
AGY = shutil.which('agy.exe') or shutil.which('agy')
KEEP = ("Keep the composition, framing, camera, background, line weight, ink-wash texture, lighting and every other character "
        "pixel-identical; change ONLY what is described. Output at 2K resolution if your tool allows.")
import csv
# Jobs come from runs/tools/pose-queue.tsv (window, beat, out, delta). Done items (file exists) are skipped,
# so one run per 5-hour agy image window just picks up where the last stopped. Stops at the first 429.
with open(SB / 'runs/tools/pose-queue.tsv', encoding='utf-8') as f:
    JOBS = [(r['beat'], r['out'], r['delta']) for r in csv.DictReader(f, delimiter='\t')]
probe = SB.parents[1] / '_mb/nb3probe/b07_edit.png'
done = {}
for beat, rel, delta in JOBS:
    panel = SB / f'panels/ink/{beat}.png'; out = SB / 'panels/ink' / rel
    if not out.exists():
        p = (f"Use your image tool to EDIT the existing image {panel.as_posix()} : {delta} {KEEP} "
             f"Save the result as PNG to {out.as_posix()} . Do nothing else. Reply only with the saved path or the exact error.")
        for attempt in range(3):
            r = subprocess.run([AGY, '-p', p, '--dangerously-skip-permissions', '--print-timeout', '300s'], capture_output=True, text=True, encoding='utf-8', errors='replace')
            if out.exists(): break
            tail = (r.stdout + r.stderr)[-300:]; print('retry', rel, attempt, tail, flush=True)
            if '429' in tail or 'EXHAUSTED' in tail:
                print('QUOTA EXHAUSTED - stop; rerun after the next 5-hour reset', flush=True); sys.exit(2)
            time.sleep(30)
    if out.exists():
        im = cv2.imread(str(out)); ref = cv2.imread(str(panel))
        if im.shape[:2] != ref.shape[:2]:
            cv2.imwrite(str(out), cv2.resize(im, (ref.shape[1], ref.shape[0]), interpolation=cv2.INTER_LANCZOS4))
        print('OK', rel, flush=True)
    else:
        print('FAIL', rel, flush=True)
    done.setdefault(beat, []).append(out.exists())
# b07_p1 = the slack-chain probe edit
p1 = SB / 'panels/ink/poses/b07_p1.png'
if not p1.exists() and probe.exists():
    ref = cv2.imread(str(SB / 'panels/ink/b07.png')); im = cv2.imread(str(probe))
    cv2.imwrite(str(p1), cv2.resize(im, (ref.shape[1], ref.shape[0]), interpolation=cv2.INTER_LANCZOS4))
for beat, oks in done.items():
    (SB / f'panels/ink/poses/DONE-{beat}.txt').write_text(f'{sum(oks)}/{len(oks)} ok {time.strftime("%F %T")}', encoding='utf-8')
print('ALL DONE', flush=True)
