p = r'runs/score/build_score.py'
s = open(p, encoding='utf-8').read()
n = s.count('loudnorm=I=-14:TP=-1.0:LRA=11')
s = s.replace('loudnorm=I=-14:TP=-1.0:LRA=11', 'loudnorm=I=-14:TP=-1.5:LRA=11')
s = s.replace('float(measured["input_tp"]) <= -1.0', 'float(measured["input_tp"]) <= -1.5')
open(p, 'w', encoding='utf-8').write(s)
print('patched occurrences', n)
