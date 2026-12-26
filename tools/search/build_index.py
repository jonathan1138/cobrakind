# Builds the Search page's list ahead of time (JD, Dec 22): the app's own srBuild() runs in a headless browser on the full catalogs.
# Writes data/search_idx/0..7.json (repeated text in shared tables, then the items in even slices; small enough that reading one never
# freezes a phone) and data/by_tags.json (how many items carry each tag, for the "By X" pages). Run again whenever a catalog changes:
#   python3 tools/search/build_index.py && python3 tools/search/verify_index.py
import json,os,sys
sys.path.insert(0,'/home/claude/cobrakind/tools/check/l2sheet')
from harness import *
from playwright.sync_api import sync_playwright
ROOT='/home/claude/cobrakind'
s=open(f'{ROOT}/index.html').read()
anchor="async function srBuild(){"
assert s.count(anchor)==1
s=s.replace(anchor,"window.__srFull=()=>srBuild();window.__noAcc=x=>noAcc(x);window.__byx=()=>BYX;\n"+anchor,1)
PAGE=s
ENC=r"""async()=>{const X=await __srFull();const L=X.items,DA=__noAcc;const keys=new Set();L.forEach(it=>Object.keys(it).forEach(k=>keys.add(k)));
 const tab=()=>{const m=new Map(),a=[];return {a,id:v=>{let i=m.get(v);if(i===undefined){i=a.length;a.push(v);m.set(v,i)}return i}}};
 const SUB=tab(),MKS=tab(),MC=tab(),F=tab(),SR=tab(),HP=tab();const c={t:[],k:'',h:[],hs:[],sub:[],y:[],pop:[],mks:[],mc:[],f:[],s:[],x:{}};
 L.forEach((it,i)=>{c.t.push(it.t);c.k+=it.k;{const h=it.href,j=h.lastIndexOf('-');if(j>0&&h.length-j<=8){c.h.push(HP.id(h.slice(0,j+1)));c.hs.push(h.slice(j+1))}else{c.h.push(HP.id(h));c.hs.push(0)}}c.sub.push(SUB.id(it.sub));c.y.push(it.y);c.pop.push(it.pop);c.mks.push(MKS.id(JSON.stringify(it.mks)));c.mc.push(MC.id(it.mc));c.f.push(F.id(JSON.stringify(it.f)));
  {const d=DA(it.t);c.s.push(it.s===d?0:it.s.startsWith(d+' ')?SR.id(it.s.slice(d.length+1))+1:it.s)}const ex={};for(const k of Object.keys(it))if(!['t','k','href','sub','y','pop','mks','mc','f','s','a','nl'].includes(k))ex[k]=it[k];if(Object.keys(ex).length)c.x[i]=ex});
 const by={};for(const [mk,rows] of Object.entries(__byx())){const I=L.filter(it=>it.mks.includes(mk)),tags={};for(const [key] of rows){const C=new Map();I.forEach(it=>{const v=it.f&&it.f[key];(Array.isArray(v)?v:v==null||v===''?[]:[v]).forEach(x=>C.set(x,(C.get(x)||0)+1))});tags[key]=[...C]}by[mk]={n:I.length,tags}}
 return JSON.stringify({n:L.length,keys:[...keys],T:{sub:SUB.a,mks:MKS.a,mc:MC.a,f:F.a,sr:SR.a,hp:HP.a},c,by})}"""
with sync_playwright() as pw:
    b=pw.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--no-sandbox'])
    ctx,pg,errs=page(b,True,False,'')
    hit=lambda route:route.fulfill(status=200,body=PAGE,headers={'content-type':'text/html'})
    pg.route(BASE,hit);pg.route(BASE+'index.html',hit)
    pg.goto(BASE+'#home');pg.wait_for_timeout(3000)
    out=pg.evaluate(ENC);ctx.close();b.close()
J=json.loads(out);print('items',J['n'],'keys',J['keys'],'tables',{k:len(v) for k,v in J['T'].items()})
def save(f,o):
    p=f'{ROOT}/data/{f}.json';open(p,'w').write(json.dumps(o,separators=(',',':'),ensure_ascii=False));print(f,os.path.getsize(p))
os.makedirs(f'{ROOT}/data/search_idx',exist_ok=True)
T,c,n=J['T'],J['c'],J['n'];SLICES=5
parts=[{'T':{k:T[k] for k in g}} for g in (('mks','mc','f'),('sub','hp'),('sr',))]
for q in range(SLICES):
    a,b=n*q//SLICES,n*(q+1)//SLICES
    parts.append({'T':{},'c':{**{k:v[a:b] for k,v in c.items() if k!='x'},'x':{int(i)-a:v for i,v in c['x'].items() if a<=int(i)<b}}})
for i,p in enumerate(parts):save(f'search_idx/{i}',p)
save('by_tags',J['by'])
