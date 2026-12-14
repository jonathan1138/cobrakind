import sys;sys.path.insert(0,'/home/claude/cobrakind/tools/check/l2sheet')
from harness import *
from playwright.sync_api import sync_playwright
SEED=open('/home/claude/cobrakind/tools/check/chat/flow_shots.py').read().split('SEED=r"""')[1].split('"""')[0]
with sync_playwright() as pw:
    b=pw.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--no-sandbox'])
    ctx,pg,errs=page(b,True,False,SEED)
    pg.goto(BASE+'#home');pg.wait_for_timeout(1300);go(pg,'#messages-102',1500)
    print(pg.evaluate("""(()=>{const o=[];const w=document.querySelector('.w.inroom');const f=(e,d)=>{if(d>3)return;const r=e.getBoundingClientRect(),c=getComputedStyle(e);o.push('  '.repeat(d)+(e.tagName+'.'+String(e.className).split(' ').join('.'))+' '+Math.round(r.top)+'-'+Math.round(r.bottom)+' x'+Math.round(r.left)+'-'+Math.round(r.right)+' '+c.display+(c.display==='none'?'':''));if(c.display!=='none')for(const k of e.children)f(k,d+1)};f(w,0);return o})()"""))
    print(pg.evaluate("[document.querySelector('#tabbar')&&document.querySelector('#tabbar').getBoundingClientRect().top, innerHeight, document.documentElement.scrollHeight]"))
    print(pg.evaluate("""(()=>{const o=[];const w=document.querySelector('.w.inroom');let e=w;while(e&&e!==document.body){let n=e.nextElementSibling;while(n){const r=n.getBoundingClientRect();if(r.height>0)o.push(n.tagName+'#'+n.id+'.'+String(n.className).slice(0,30)+' '+Math.round(r.top)+'-'+Math.round(r.bottom));n=n.nextElementSibling}const c=getComputedStyle(e.parentElement);o.push('parent '+e.parentElement.tagName+'#'+e.parentElement.id+' pb='+c.paddingBottom+' mb='+c.marginBottom+' minh='+c.minHeight);e=e.parentElement}return o})()"""))
