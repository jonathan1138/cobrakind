# Dec 19 simplify audit: print the DOM outline of a few pages so the mocks can target them (no app changes)
import sys;sys.path.insert(0,'tools/audit');sys.argv=['x']
exec(open('tools/audit/buttons.py').read().split('out={}')[0])
OUT=r"""(sel=>{const R=document.querySelector(sel)||document.getElementById('app');const L=[];
const walk=(e,d)=>{if(d>9)return;const r=e.getBoundingClientRect();if(r.height<2)return;const c=(typeof e.className==='string'?e.className:'').trim().split(/\s+/).join('.');
const t=[...e.childNodes].filter(n=>n.nodeType==3).map(n=>n.textContent.trim()).join(' ').slice(0,40);
L.push('  '.repeat(d)+e.tagName.toLowerCase()+(e.id?'#'+e.id:'')+(c?'.'+c:'')+' '+Math.round(r.top+scrollY)+'/'+Math.round(r.height)+(t?' "'+t+'"':''));[...e.children].forEach(x=>walk(x,d+1))};walk(R,0);return L.slice(0,3000).join('\n')})"""
want=sys.argv_pages if hasattr(sys,'argv_pages') else None
import os
NAMES=os.environ['P'].split(',');SEL=os.environ.get('S','#app')
with sync_playwright() as pw:
    b=pw.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--no-sandbox'])
    for name,route,act in PAGES:
        if name not in NAMES:continue
        ctx,pg,errs=page(b,True,True,INIT);gfonts.use(pg)
        pg.goto(BASE+'#home');pg.wait_for_timeout(900)
        if route!='#home':go(pg,route,3000)
        if act:pg.evaluate(act);pg.wait_for_timeout(3200)
        print('=====',name);print(pg.evaluate(OUT+"('%s')"%SEL));ctx.close()
    b.close()
