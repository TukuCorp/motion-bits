p = r'runs/score/build_score.py'
s = open(p, encoding='utf-8').read()

old = """    def hit(audio, search_s, at_s, gain, dur_s=2.0, pan=0.0):
        on = find_onset(audio, search_s)
        excerpt = audio[on:on + int(dur_s * SR)]
        add(excerpt, at_s, gain, pan=pan, fade_in=0.004, fade_out=0.15)
"""
new = """    def hit(audio, search_s, at_s, gain, dur_s=2.0, pan=0.0, align_peak=False):
        on = find_onset(audio, search_s)
        excerpt = audio[on:on + int(dur_s * SR)]
        place_at = at_s
        if align_peak and len(excerpt) > int(0.6 * SR):
            mono = np.abs(excerpt[:int(0.6 * SR)]).max(axis=1)
            win = int(0.010 * SR)
            n = len(mono) // win
            energies = mono[:n * win].reshape(n, win).max(axis=1)
            peak_off = float(np.argmax(energies)) * 0.010
            place_at = max(0.0, at_s - peak_off)
        add(excerpt, place_at, gain, pan=pan, fade_in=0.004, fade_out=0.15)
"""
assert old in s
s = s.replace(old, new)

reps = [
    ('hit(trongcai, 2.0, 0.10, 0.9, dur_s=1.6)', 'hit(trongcai, 2.0, 0.10, 0.9, dur_s=1.6, align_peak=True)'),
    ('hit(bell, 5.0, 13.0, 0.55, dur_s=4.0)', 'hit(bell, 5.0, 13.0, 0.55, dur_s=4.0, align_peak=True)'),
    ('hit(gong, 2.0, 39.0, 0.75, dur_s=1.8)', 'hit(gong, 2.0, 39.0, 0.75, dur_s=1.8, align_peak=True)'),
    ('hit(gong, 6.0, 39.45, 0.7, dur_s=1.8)', 'hit(gong, 6.0, 39.45, 0.7, dur_s=1.8, align_peak=True)'),
    ('hit(gong, 10.0, 48.0, 0.8, dur_s=2.6)', 'hit(gong, 10.0, 48.0, 0.8, dur_s=2.6, align_peak=True)'),
    ('hit(boom, 0.3, 55.50, 0.95, dur_s=3.5)', 'hit(boom, 0.3, 55.50, 0.95, dur_s=3.5, align_peak=True)'),
]
for a, b in reps:
    assert a in s, a
    s = s.replace(a, b)
open(p, 'w', encoding='utf-8').write(s)
print('hit alignment patched')
