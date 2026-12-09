import json, zipfile, re, os, sys
from multiprocessing import Pool
sys.path.insert(0, '/home/claude/work/drawn2')
import batch2 as B2
if __name__ == '__main__':
    CK = '/home/claude/cobrakind/'; BX = '/home/claude/work/boxart/'
    modern = json.load(open(CK + 'data/art/games_modern.json'))
    jobs = []
    with zipfile.ZipFile(BX + 'boxart-games-tgdb.zip') as z:
        for n in z.namelist():
            m = re.match(r'games/([^/]+)/(\d+)\.webp$', n)
            if m and m.group(1) in modern and m.group(2) in modern[m.group(1)]:
                jobs.append((BX + 'boxart-games-tgdb.zip', n, 'g/' + m.group(1), m.group(2), 'game', m.group(1)))
    print('jobs', len(jobs), flush=True)
    out = {}
    with Pool(2) as P:
        for g, i, s in P.imap_unordered(B2.work, jobs, chunksize=64):
            if s: out.setdefault(g, {})[i] = s
    od = CK + 'data/art/v2/'
    for g, d in out.items():
        f = od + g + '.json'; cur = json.load(open(f)) if os.path.exists(f) else {}
        for k, v in d.items(): cur.setdefault(k, v)
        json.dump(cur, open(f, 'w'), separators=(',', ':'))
    print('done', {g: len(json.load(open(od + g + '.json'))) for g in out}, flush=True)
