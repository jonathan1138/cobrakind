# Builds data/search_idx.json: the Search page's list, prepared ahead (JD, Dec 22). The app's own srIndex() runs in a headless browser on the
# full catalogs; its items are written compactly (shared tables for repeated text). Run again whenever a catalog in data/ changes:
#   python3 tools/search/build_index.py
import json,os,sys
sys.path.insert(0,'/home/claude/cobrakind/tools/check/l2sheet')
from harness import *
from playwright.sync_api import sync_playwright
ROOT='/home/claude/cobrakind'
s=open(f'{ROOT}/index.html').read()
anchor="return st.srIdx={items:out,DA};\n}"
assert s.count(anchor)==1
s=s.replace(anchor,anchor+"\ntry{window.__srFull=()=>{st.srIdx=null;return srIndex(true)}}catch(e){}",1)
PAGE=s
ENC=r"""async()=>{const X=await __srFull();const L=X.items,DA=X.DA;const keys=new Set();L.forEach(it=>Object.keys(it).forEach(k=>keys.add(k)));
 const tab=()=>{const m=new Map(),a=[];return {a,id:v=>{let i=m.get(v);if(i===undefined){i=a.length;a.push(v);m.set(v,i)}return i}}};
 const SUB=tab(),MKS=tab(),MC=tab(),F=tab(),SR=tab(),HP=tab();const c={t:[],k:'',h:[],hs:[],sub:[],y:[],pop:[],mks:[],mc:[],f:[],s:[],x:{}};
 L.forEach((it,i)=>{c.t.push(it.t);c.k+=it.k;{const h=it.href,j=h.lastIndexOf('-');if(j>0&&h.length-j<=8){c.h.push(HP.id(h.slice(0,j+1)));c.hs.push(h.slice(j+1))}else{c.h.push(HP.id(h));c.hs.push(0)}}c.sub.push(SUB.id(it.sub));c.y.push(it.y);c.pop.push(it.pop);c.mks.push(MKS.id(JSON.stringify(it.mks)));c.mc.push(MC.id(it.mc));c.f.push(F.id(JSON.stringify(it.f)));
  {const d=DA(it.t);c.s.push(it.s===d?0:it.s.startsWith(d+' ')?SR.id(it.s.slice(d.length+1))+1:it.s)}const ex={};for(const k of Object.keys(it))if(!['t','k','href','sub','y','pop','mks','mc','f','s','a','nl'].includes(k))ex[k]=it[k];if(Object.keys(ex).length)c.x[i]=ex});
 return JSON.stringify({v:1,n:L.length,keys:[...keys],T:{sub:SUB.a,mks:MKS.a,mc:MC.a,f:F.a,sr:SR.a,hp:HP.a},c})}"""
with sync_playwright() as pw:
    b=pw.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--no-sandbox'])
    ctx,pg,errs=page(b,True,False,'')
    hit=lambda route:route.fulfill(status=200,body=PAGE,headers={'content-type':'text/html'})
    pg.route(BASE,hit);pg.route(BASE+'index.html',hit)
    pg.goto(BASE+'#home');pg.wait_for_timeout(3000)
    out=pg.evaluate(ENC);ctx.close();b.close()
J=json.loads(out);print('items',J['n'],'keys',J['keys'],'tables',{k:len(v) for k,v in J['T'].items()})
J.pop('keys')
open(f'{ROOT}/data/search_idx.json','w').write(json.dumps(J,separators=(',',':'),ensure_ascii=False))
print('bytes',os.path.getsize(f'{ROOT}/data/search_idx.json'))
