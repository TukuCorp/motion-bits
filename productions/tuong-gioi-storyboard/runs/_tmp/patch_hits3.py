p = r'runs/score/build_score.py'
s = open(p, encoding='utf-8').read()
a = 'hit(trongcai, 6.0, 0.10, 0.9, dur_s=1.6, align_peak=True)'
b = 'hit(trongcai, 6.0, 0.045, 0.9, dur_s=1.6, align_peak=True)  # -55ms: mix-check onset offset'
assert a in s
s = s.replace(a, b)
open(p, 'w', encoding='utf-8').write(s)
print('patched drum placement')
