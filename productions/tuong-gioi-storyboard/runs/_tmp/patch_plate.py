import json

p = r'runs/ink/tools/build_shot.py'
s = open(p, encoding='utf-8').read()
old = """    for ld in layer_defs:
        m = poly_mask((H, W), ld["polygons"])
        masks.append(m)
        union = cv2.bitwise_or(union, m)"""
new = """    for ld in layer_defs:
        m = poly_mask((H, W), ld["polygons"])
        masks.append(m)
        if ld.get("inpaint_plate", True):
            union = cv2.bitwise_or(union, m)"""
assert old in s, "pattern not found"
s = s.replace(old, new)
open(p, 'w', encoding='utf-8').write(s)

c = json.load(open(r'runs/ink/shots/b06.config.json', encoding='utf-8'))
for l in c['layers']:
    if l['name'] == 'foreground_rocks':
        l['inpaint_plate'] = False
        l['polygons'] = [[[0.0, 0.872], [0.17, 0.878], [0.29, 0.865], [0.33, 0.89],
                          [0.42, 0.885], [0.60, 0.90], [0.80, 0.885], [1.0, 0.865],
                          [1.0, 1.0], [0.0, 1.0]]]
json.dump(c, open(r'runs/ink/shots/b06.config.json', 'w', encoding='utf-8'),
          ensure_ascii=False, indent=2)
print('patched ok')
