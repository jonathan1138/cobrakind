import json,re,collections
G=json.load(open('games_raw.json'))
C=json.load(open('wiki/classified.json'))
def secs(p):
    d={};sec=None
    for l in open('src/sf/'+p,encoding='utf-8-sig',errors='replace'):
        l=l.strip()
        if not l or l.startswith(';'):continue
        if l.startswith('[') and l.endswith(']'):sec=l[1:-1];continue
        d.setdefault(sec,[]).append(l)
    return d
cat={}
for l in secs('catver.ini/catver.ini').get('Category',[]):
    if '=' in l:k,v=l.split('=',1);cat[k]=v
par=set(secs('category.ini/Parents Arcade.ini')['ROOT_FOLDER']);mech=set(secs('category.ini/Mechanical Arcade.ini')['ROOT_FOLDER']);boot=set(secs('category.ini/Bootlegs.ini').get('ROOT_FOLDER',[]))
KEEP={'Shooter','Sports','Fighter','Platform','Puzzle','Driving','Maze','Quiz','Music Game','Misc.','Ball & Paddle','Climbing','Multiplay','Whac-A-Mole','Touchscreen','Arcade','Simulation','Board Game','Card Games','Bartop'}
R=collections.Counter();ex=collections.defaultdict(list)
for w,hits in C['mame_not_ours']:
    k=hits[0];g=G[k];root=g['p'] or k;c=cat.get(root,'')
    t=c.replace(' * Mature *','').split(' / ')[0].strip()
    if 'pinball/' in g['src'] or g['src'].startswith('pinball'):r='pinball table'
    elif root in mech:r='mechanical'
    elif root not in par:r='not an arcade parent (console/other)'
    elif 'Mature' in c:r='mature/adult'
    elif t in('Casino','Slot Machine','Medal Game','Tabletop','Utilities','System','Electromechanical') or 'Mahjong' in c or 'Gambling' in c:r='gambling/mahjong/tabletop:'+t
    elif t not in KEEP:r='category '+t
    elif root in boot:r='bootleg'
    elif g['p']:r='clone of '+G[root]['t'][:30]
    else:r='OTHER'
    R[r.split(':')[0] if r.startswith('gambling') else (r if not r.startswith('clone') else 'clone (same game, other name)')]+=1;ex[r.split(' of')[0]].append((w['t'],w['y'],w['m'],k,c))
for k,v in R.most_common():print(v,k)
for key in ['OTHER','category Electromechanical','clone']:
    print('==',key)
    for x in ex.get(key,[])[:40]:print('  ',x)
json.dump(ex,open('reasons.json','w'),indent=0)
