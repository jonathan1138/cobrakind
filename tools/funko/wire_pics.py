# (JD, Dec 23) Funko Pop! photos: show the real photo over the drawn box where one is hosted (<CK_IMG.base>/funko/<Pop id>.webp).
# Photos: the Funko fandom wiki's line pages (funko.fandom.com, "Pop! <line>" tables: number, name, photo), matched to data/funko.json
# by line, box number and name, variant words checked (tools/funko/match_fandom.py). data/art/funko.json lists the Pops that have one.
# Run from the repo root:  python3 tools/funko/wire_pics.py   (refuses if already wired; ANCHOR xN if the app changed)
import sys, os, re
ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), '..', '..'))
P = os.path.join(ROOT, 'index.html'); s = open(P, encoding='utf-8').read()
if "IMGART.funko" in s: sys.exit('already wired (IMGART.funko is in index.html)')
done = []
def rep(a, b):
    global s
    n = s.count(a)
    if n != 1: sys.exit(f'ANCHOR x{n}: {a[:140]}')
    s = s.replace(a, b); done.append(a[:50])
rep("function fkObj(m,big){return imgShow(fkObjD(m,big),'funko',()=>popDraw(m,m.l,fkNum(m)))}",
    "function fkObj(m,big){const f=artReady('funko'),A=IMGART.funko,a=A&&A[m.i];return artTag(imgShow(fkObjD(m,big),'funko',()=>popDraw(m,m.l,fkNum(m)),a&&imgBase()?`${imgBase()}/funko/${m.i}.webp`:null,a?'fandom':null),f,()=>fkObj(m,big))}")
rep(" handheld:[['libretro','libretro-thumbnails Handheld Electronic Game: front scans']],",
    " handheld:[['libretro','libretro-thumbnails Handheld Electronic Game: front scans']],\n funko:[['fandom','Funko fandom wiki: box and figure photos']],")
rep("const IMGREAL=new Set([", "const IMGREAL=new Set(['funko',")
rep("['mtg','pokemon','pinball',", "['mtg','pokemon','pinball','funko',")
rep("{k:'funko',n:'Funko Pop! Vinyl',page:'#admin-funko',kind:'Box photos',src:'none yet',next:'Needs a hobbyDB licence; the Funko affiliate feed would cover new releases.'}",
    "{k:'funko',n:'Funko Pop! Vinyl',page:'#admin-funko',kind:'Box photos',src:'Funko fandom wiki',next:'Matched by line, box number and name. The rest need hobbyDB, the Funko affiliate feed or members\\' photos.'}")
rep(" const [HHD0,HHA]=await Promise.all([load('data/handheld.json')", " const FKA0=await load('data/art/funko.json').catch(()=>({}));\n const [HHD0,HHA]=await Promise.all([load('data/handheld.json')")
rep("funko:[FK.length,0],", "funko:[FK.length,Object.keys(FKA0).length],")
rep("No real box photos yet: the places that have them (hobbyDB, the Funko fandom wiki, Funko's own site) can't be reached from where the images are gathered, so this page is also the full missing list.",
    "Pop! Vinyl photos come from the Funko fandom wiki where a Pop could be matched by line, box number and name; the other lines have none yet (hobbyDB and Funko's own site can't be used), so for them this page is the full missing list.")
mm = re.search(r"const CKDV='ck-data-(\d+)'", s)
if not mm: sys.exit('ANCHOR CKDV not found')
s = s.replace(mm.group(0), "const CKDV='ck-data-%d'" % (int(mm.group(1)) + 1)); done.append('CKDV')
# Pops added from the wiki (w:1) credit the wiki, like the Star Wars ones
rep("note:m.l==='Star Wars'?", "note:m.l==='Star Wars'||m.w?")
open(P, 'w', encoding='utf-8').write(s); print('wired', len(done), 'hooks')
