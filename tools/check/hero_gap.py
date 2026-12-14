import sys;sys.path.insert(0,'/home/claude/cobrakind/tools/check/l2sheet')
from harness import *
from playwright.sync_api import sync_playwright
with sync_playwright() as pw:
    b=pw.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--no-sandbox'])
    ctx,pg,errs=page(b,True,False,"localStorage.setItem('ck-agg','[\"m:items\"]')")
    pg.goto(BASE+'#home');pg.wait_for_timeout(1300);go(pg,'#m-aggregator',3000);go(pg,'#post-16vl4ci',2500)
    print(pg.evaluate("(()=>{const m=document.querySelector('[data-pa=msg]');const c=getComputedStyle(m);return [m.className,c.height,c.padding,c.fontSize]})()"))
    href=pg.evaluate("[...document.querySelectorAll('.crumbs a, nav a')].map(a=>a.getAttribute('href')+' '+a.textContent).join(' | ')");print(href)
    pg.evaluate("location.hash=[...document.querySelectorAll('a')].find(a=>a.textContent.trim()==='Modern video games').getAttribute('href')");pg.wait_for_timeout(2500)
    print(pg.evaluate("location.hash"))
    print(pg.evaluate("""(()=>{const h=document.querySelector('.w h1'),j=document.querySelector('.mjrow');const o=[];let e=h;for(let k=0;k<5&&e;k++){const c=getComputedStyle(e),r=e.getBoundingClientRect();o.push((e.className||e.tagName)+' top='+Math.round(r.top)+' bot='+Math.round(r.bottom)+' mt='+c.marginTop+' mb='+c.marginBottom+' pt='+c.paddingTop+' pb='+c.paddingBottom);e=e.nextElementSibling}
      o.push('h1 parent '+h.parentElement.className);return o})()"""))
    pg.screenshot(path='/tmp/ks/hero.png')
    print(pg.evaluate("""(()=>{const h=document.querySelector('.w h1'),p=h.parentElement,c=getComputedStyle(p),j=document.querySelector('.mjrow'),b=j.firstElementChild,cb=getComputedStyle(b);return ['parent',p.tagName,c.display,c.gap,c.rowGap,c.flexDirection,'gp',p.parentElement.className,'btn',cb.marginTop,cb.height,getComputedStyle(j).display,j.getBoundingClientRect().height,b.getBoundingClientRect().top]})()"""))
    print(pg.evaluate("""(()=>{const h=document.querySelector('.w.hero');const c=getComputedStyle(h);return ['hero',c.display,c.rowGap,c.gridTemplateRows,c.gridTemplateColumns,c.alignContent,[...h.children].map(e=>(e.className||e.tagName)+':'+getComputedStyle(e).display).join(',')]})()"""))
