import subprocess, shutil, sys
AGY = shutil.which('agy.exe') or shutil.which('agy')
P = 'C:/Users/tukum/Downloads/motion-bits/productions/tuong-gioi-storyboard/panels/ink/poses/'
moves = [('b07','p2','p3','the chain-whip and the arm holding it'), ('b03','p1','p2','the girl Linh (her body pose only, face unchanged)')]
for beat, a, b, obj in moves:
    p = (f"Use your image generation/edit tool. Image A: {P}{beat}_{a}.png . Image B: {P}{beat}_{b}.png . They are two key poses of the same ink-wash animation frame. "
         f"Make two in-between drawings in sequence, in one session. Step 1: edit Image A and change ONLY {obj}: move it one third of the way from its pose in A toward its pose in B. Keep composition, camera, background, line weight, ink texture and every other character pixel-identical. Save as {P}{beat}_{a}a.png . "
         f"Step 2: edit the Step 1 result the same way, moving {obj} another third toward B (two thirds total). Save as {P}{beat}_{a}b.png . Same size as Image A. Reply only with the two saved paths, or the exact error text.")
    r = subprocess.run([AGY, '-p', p, '--dangerously-skip-permissions', '--print-timeout', '600s'], capture_output=True, text=True, encoding='utf-8', errors='replace')
    print(beat, r.returncode, (r.stdout or '')[-600:], (r.stderr or '')[-300:], flush=True)
    if '429' in (r.stdout or '') + (r.stderr or '') or 'EXHAUSTED' in (r.stdout or '').upper():
        sys.exit(2)
