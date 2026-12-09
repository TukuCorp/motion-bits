import csv, json, subprocess, pathlib
rows = {r['id']: r for r in csv.DictReader(open('runs/tools/flow_queue.tsv', encoding='utf-8'), delimiter='\t')}
order = ['f13', 'f14', 'f24', 'f26', 'f27', 'f02', 'f25', 'f30']
total = 0
for i in order:
    r = rows[i]
    total += int(r['credits'] or 0)
    p = pathlib.Path(r['out'])
    strip = p.with_name(p.stem + '_strip.png')
    pr = json.loads(subprocess.run(['ffprobe', '-v', 'error', '-show_entries',
                                    'stream=width,height:format=duration', '-of', 'json', str(p)],
                                   capture_output=True, text=True).stdout)
    s = pr['streams'][0]
    print(i, r['status'], 'credits=' + r['credits'], r['account'],
          f"{s['width']}x{s['height']}", 'dur=' + pr['format']['duration'],
          'strip=' + str(strip.exists()), r['out'])
print('TSV credits sum today rows:', total, '| balance drop 1018->986 =', 1018 - 986)
print('f21 status (must be untouched):', rows['f21']['status'], repr(rows['f21']['credits']))
st = json.loads(pathlib.Path('runs/_tmp/v5flow2/state.json').read_text(encoding='utf-8'))
print('state initial/last:', st['initial_balance'], st['last_balance'], 'stopped:', st['stopped'])
for i in order:
    g = st['ids'][i]['gate']
    print(i, 'score=%.4f pop=%.3f pop_local=%.3f pop_local_pass=%s dims_final=%s recovery=%s' % (
        g['score'], g['pop_score'], g['pop_local_score'], g['pop_local_pass'],
        st['ids'][i].get('dims_final'), st['ids'][i].get('recovery720', 'none (direct 720p)')))
