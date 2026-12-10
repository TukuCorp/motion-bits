import shutil, pathlib, json
src = pathlib.Path('productions/tuong-gioi-storyboard/runs/tools/flow_drive.js')
dst = pathlib.Path('productions/tuong-gioi-storyboard/v7/lanes/v7flow/flow_v7_drive.js')
dst.parent.mkdir(parents=True, exist_ok=True)
shutil.copy2(src, dst)
print(dst, dst.stat().st_size)
beats = json.loads(pathlib.Path('productions/tuong-gioi-storyboard/v7/beats-v7.json').read_text(encoding='utf-8'))
d = dst.parent / 'prompts'
d.mkdir(exist_ok=True)
for b in beats['beats']:
    if b['id'] in ('v7_03', 'v7_05', 'v7_06'):
        p = b['flow_prompt'].replace('@Linh face', "Linh's face").replace('@Linh', 'Linh')
        (d / f"{b['id']}_prompt.txt").write_text(p, encoding='utf-8')
        print(b['id'], b['flow_dur'], p[:160])
