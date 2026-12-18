# data/arcade.json  {v, src, g:[genres], m:[makers], s:[series], r:[rows]}
# row: [set, title, maker#, year, yearText, vertical, genre#, subgenre, players, series#|-1, best(0-100), flags, credit, fullTitle, board, parentSet]
# flags: 1 prototype, 2 not yet working in MAME, 4 discrete logic (TTL, no CPU), 8 not in MAME (added from Wikipedia's arcade list, extra_wikipedia.json), 16 adult (catver.ini * Mature *)
import json,collections
I=json.load(open('items_stage.json'))
import os
X=os.path.join(os.path.dirname(os.path.abspath(__file__)),'extra_wikipedia.json')
if os.path.exists(X):I+=json.load(open(X))
BRD={'neogeo.cpp':'Neo Geo MVS','cps1.cpp':'Capcom CPS-1','cps2.cpp':'Capcom CPS-2','cps3.cpp':'Capcom CPS-3','naomi.cpp':'Sega NAOMI','stv.cpp':'Sega ST-V','model1.cpp':'Sega Model 1','model2.cpp':'Sega Model 2','model3.cpp':'Sega Model 3',
 'zn.cpp':'Sony ZN','ksys573.cpp':'Konami System 573','taito_f3.cpp':'Taito F3','taito_f2.cpp':'Taito F2','pgm.cpp':'IGS PGM','pgm2.cpp':'IGS PGM2','dc_atomiswave.cpp':'Sammy Atomiswave','namcops2.cpp':'Namco System 246',
 'namcos12.cpp':'Namco System 12','namcos11.cpp':'Namco System 11','namcos22.cpp':'Namco System 22','namcos2.cpp':'Namco System 2','namcos1.cpp':'Namco System 1','vsnes.cpp':'Nintendo Vs. System','decocass.cpp':'DECO Cassette System',
 'segas16b.cpp':'Sega System 16B','segas16a.cpp':'Sega System 16A','segas18.cpp':'Sega System 18','segas32.cpp':'Sega System 32','system1.cpp':'Sega System 1','system16.cpp':'Sega System 16','segaxbd.cpp':'Sega X Board','segaybd.cpp':'Sega Y Board',
 'chihiro.cpp':'Sega Chihiro','lindbergh.cpp':'Sega Lindbergh','triforce.cpp':'Triforce','midtunit.cpp':'Midway T-Unit','midwunit.cpp':'Midway Wolf Unit','midyunit.cpp':'Midway Y-Unit','midvunit.cpp':'Midway V-Unit','seattle.cpp':'Midway Seattle',
 'konamigx.cpp':'Konami GX','djmain.cpp':'Konami DJ Main','twinkle.cpp':'Konami Twinkle','firebeat.cpp':'Konami Firebeat','m72.cpp':'Irem M72','m92.cpp':'Irem M92','toaplan2.cpp':'Toaplan 2','psikyosh.cpp':'Psikyo SH2','cave.cpp':'Cave 68000','cv1k.cpp':'Cave CV1000'}
G=sorted({i['g'] for i in I});M=sorted({i['mf'] or 'Unknown' for i in I});S=sorted({i['se'] for i in I if i['se']})
gi={g:k for k,g in enumerate(G)};mi={m:k for k,m in enumerate(M)};si={s:k for k,s in enumerate(S)}
R=[]
for i in sorted(I,key=lambda x:x['t'].lower()):
    mf=i['mf'] or 'Unknown';fl=(1 if i['pr'] else 0)|(2 if i['nw'] else 0)|(4 if i['ttl'] else 0)|(8 if i.get('nm') else 0)|(16 if i.get('mat') else 0)
    R.append([i['k'],i['t'],mi[mf],i['y'],i['ys'] if i['ys']!=str(i['y']) else '',i['v'],gi[i['g']],i['sg'],i['pl'] or 0,si.get(i['se'],-1),i['b'],fl,
              i['co'] if i['co']!=mf else '',i['full'] if i['full']!=i['t'] else '',BRD.get((i.get('src') or '').split('/')[-1],''),i['par']])
D={'v':'MAME 0.289','src':'MAME driver source (mamedev/mame) and progetto-SNAPS support files (catver.ini, players.ini, series.ini, bestgames.ini), plus games not in MAME from Wikipedia\'s List of arcade video games','g':G,'m':M,'s':S,'r':R}
s=json.dumps(D,separators=(',',':'),ensure_ascii=False)
open(os.environ.get('ARC_OUT','/home/claude/cobrakind/data/arcade.json'),'w').write(s)
import gzip;print(len(R),len(s),len(gzip.compress(s.encode())),len(M),'makers',len(S),'series')
print(collections.Counter(r[14] for r in R).most_common(8))
