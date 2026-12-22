# Checks data/search_idx.json against a fresh full build: every item, every field, same order (JD, Dec 22)
import json,sys
sys.path.insert(0,'/home/claude/cobrakind/tools/check/l2sheet')
from harness import *
from playwright.sync_api import sync_playwright
ROOT='/home/claude/cobrakind'
s=open(f'{ROOT}/index.html').read()
anchor="return st.srIdx={items:out,DA};\n}"
assert s.count(anchor)==1
PAGE=s.replace(anchor,anchor+"\ntry{window.__sr=f=>{st.srIdx=null;return srIndex(f)}}catch(e){}",1)
CMP=r"""async()=>{const A=(await __sr(true)).items,B=(await __sr(false)).items;if(A===B)return 'same object?';
 const bad=[];if(A.length!==B.length)bad.push('length '+A.length+' vs '+B.length);
 const eq=(x,y)=>JSON.stringify(x)===JSON.stringify(y);
 for(let i=0;i<A.length&&bad.length<10;i++){const a=A[i],b=B[i];const K=new Set([...Object.keys(a),...Object.keys(b)]);for(const k of K)if(!eq(a[k],b[k])){bad.push(i+' '+k+' '+JSON.stringify(a[k]).slice(0,80)+' | '+JSON.stringify(b[k]).slice(0,80));break}}
 return {n:A.length,bad}}"""
with sync_playwright() as pw:
    b=pw.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--no-sandbox'])
    ctx,pg,errs=page(b,True,False,'')
    hit=lambda route:route.fulfill(status=200,body=PAGE,headers={'content-type':'text/html'})
    pg.route(BASE,hit);pg.goto(BASE+'#home');pg.wait_for_timeout(3000)
    r=pg.evaluate(CMP);print(r);ctx.close();b.close()
print('OK' if isinstance(r,dict) and not r['bad'] else 'MISMATCH')
