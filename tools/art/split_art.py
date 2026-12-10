"""Split the big picture lists into small files the app loads only when a page shows those items (Dec 10 audit).
games.json -> data/art/g/<platform>.json, games_modern.json -> data/art/gm/<platform>.json,
pokemon.json -> data/art/pk/<0-15>.json and mtg.json -> data/art/mt/<0-63>.json, bucketed by the sum of the
set id's character codes (same as d2b() in the app). The full files stay for the admin pages. Rerun after they change."""
import json,os,shutil
ART=os.path.join(os.path.dirname(__file__),'..','..','data','art')
def d2b(s,n):return sum(ord(c) for c in s)%n
def out(sub,name,obj):
    os.makedirs(os.path.join(ART,sub),exist_ok=True)
    with open(os.path.join(ART,sub,name+'.json'),'w') as f:json.dump(obj,f,separators=(',',':'),ensure_ascii=False)
for src,sub in (('games.json','g'),('games_modern.json','gm')):
    shutil.rmtree(os.path.join(ART,sub),ignore_errors=True)
    for k,v in json.load(open(os.path.join(ART,src))).items():out(sub,k,v)
for src,sub,n in (('pokemon.json','pk',16),('mtg.json','mt',64)):
    shutil.rmtree(os.path.join(ART,sub),ignore_errors=True)
    B={}
    for k,v in json.load(open(os.path.join(ART,src))).items():B.setdefault(d2b(k,n),{})[k]=v
    for b in range(n):out(sub,str(b),B.get(b,{}))
