# (JD, Dec 23) Handheld games: Wikimedia Commons photos for 77 more games, credited under the photo.
# data/art/handheld.json entries: ['b', libretro file] (front scans, no credit needed) or ['c', author, licence, Commons page].
# This shows the right source for each photo and a "Photo: author, licence" line on the game page (not for public domain/CC0).
# Run from the repo root on main:  python3 tools/handheld/wire_commons.py   (refuses if already wired; ANCHOR xN if the app changed)
import sys, os, re
ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), '..', '..'))
P = os.path.join(ROOT, 'index.html'); s = open(P, encoding='utf-8').read()
if 'function hhCredit(' in s: sys.exit('already wired (hhCredit is in index.html)')
done = []
def rep(a, b):
    global s
    n = s.count(a)
    if n != 1: sys.exit(f'ANCHOR x{n}: {a[:140]}')
    s = s.replace(a, b); done.append(a[:50])
rep("a&&imgBase()?`${imgBase()}/handheld/${m.k}.webp`:null,a?'libretro':null", "a&&imgBase()?`${imgBase()}/handheld/${m.k}.webp`:null,a?(a[0]==='c'?'wikimedia':'libretro'):null")
rep(" handheld:[['libretro','libretro-thumbnails Handheld Electronic Game: front scans']],", " handheld:[['libretro','libretro-thumbnails Handheld Electronic Game: front scans'],['wikimedia','Wikimedia Commons: photos (credited)']],")
rep("async function viewHh(k){", """/* under a Commons photo on the game page, when its licence asks for credit (anything but public domain or CC0) */
function hhCredit(m){const A=IMGART.handheld,a=A&&A[m.k];if(!a||a[0]!=='c'||/^(Public domain|CC0)$/i.test(a[2]||'')||imgMode('handheld')!=='real'||!imgBase()||imgOff('handheld','wikimedia'))return '';
 const who=String(a[1]||'').replace(/^No machine-readable author provided\\.\\s*/i,'').replace(/\\s*assumed \\(based on copyright claims\\)\\.?/i,'').trim();
 return ` <span class="phcr"><a href="${esc(a[3])}" target="_blank" rel="noopener">Photo: ${who?esc(who)+', ':''}${esc(a[2])}</a></span>`}
async function viewHh(k){if(!IMGART.handheld)IMGART.handheld=await load('data/art/handheld.json').catch(()=>({}));""")
rep("m.disp+' screen'):''}.`,\n  facts,rels:", "m.disp+' screen'):''}.${uph?'':hhCredit(m)}`,\n  facts,rels:")
mm = re.search(r"const CKDV='ck-data-(\d+)'", s)
if not mm: sys.exit('ANCHOR CKDV not found')
s = s.replace(mm.group(0), "const CKDV='ck-data-%d'" % (int(mm.group(1)) + 1)); done.append('CKDV')
open(P, 'w', encoding='utf-8').write(s); print('wired', len(done), 'hooks')
