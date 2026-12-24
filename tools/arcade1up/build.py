"""data/arcade1up.json from tools/arcade1up/list.txt. Usage (repo root): python3 tools/arcade1up/build.py
Rows: [id, name, line, year, [model numbers], launch price, confirmed 0/1]. Ids come from the name and year, so they stay when details are corrected."""
import json, re
L, rows, line, ids = [], [], '', set()
for l in open('tools/arcade1up/list.txt', encoding='utf-8'):
    l = l.strip()
    if not l or l[0] == '#': continue
    if l[0] == '[': line = l[1:-1]; L.append(line); continue
    n, y, m, p, c = l.split('|')
    i = re.sub(r'[^a-z0-9]+', '_', n.lower().replace("'", '')).strip('_') + '_' + y
    assert i not in ids, i
    ids.add(i); rows.append([i, n, len(L) - 1, int(y), m.split(), int(p), int(c == 'c')])
json.dump({'v': 'Dec 2026', 'lines': L, 'r': rows}, open('data/arcade1up.json', 'w', encoding='utf-8'), ensure_ascii=False, separators=(',', ':'))
print(len(rows), 'machines in', len(L), 'lines,', sum(r[6] for r in rows), 'confirmed')
