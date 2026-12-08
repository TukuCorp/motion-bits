p = r'runs/score/build_score.py'
s = open(p, encoding='utf-8').read()
reps = [
    ('hit(trongcai, 2.0, 0.10, 0.9, dur_s=1.6, align_peak=True)',
     'hit(trongcai, 6.0, 0.10, 0.9, dur_s=1.6, align_peak=True)'),
    ('hit(bell, 5.0, 13.0, 0.55, dur_s=4.0, align_peak=True)',
     'hit(bell, 15.0, 13.0, 0.85, dur_s=4.0, align_peak=True)'),
]
for a, b in reps:
    assert a in s, a
    s = s.replace(a, b)
open(p, 'w', encoding='utf-8').write(s)
print('patched searches')
