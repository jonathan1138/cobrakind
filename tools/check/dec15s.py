# JD Dec 15: listing photos show on phones again (the side-by-side fit no longer zeroes them when stacked); desktop fit kept.
# A Done button sits over the phone keyboard for any text field and closes it.
import sys,json;sys.path.insert(0,'/home/claude/cobrakind/tools/check/l2sheet');sys.path.insert(0,'/home/claude/cobrakind/tools/check')
from harness import *
import gfonts
from playwright.sync_api import sync_playwright
AGG="localStorage.setItem('ck-agg',JSON.stringify(['m:items']))"
SH='--shots' in sys.argv
ok=True
def chk(c,m):
    global ok
    print(('PASS ' if c else 'FAIL ')+m);ok=ok and c
with sync_playwright() as pw:
    b=pw.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--no-sandbox'])
    for phone in [True,False]:
        for light in ([False,True] if phone else [False]):
            ctx,pg,errs=page(b,phone,light,AGG);gfonts.use(pg);tag=('phone' if phone else 'desktop')+(' l' if light else ' d')
            pg.goto(BASE);pg.wait_for_timeout(1200)
            go(pg,'m-aggregator',3500);P1=pg.evaluate("(()=>{const a=[...document.querySelectorAll('a[href^=\x22#post-\x22]')].map(a=>a.getAttribute('href').slice(1)).filter(h=>!/^post-bk/.test(h));return a[0]||null})()")
            chk(P1,f'{tag}: found a market listing {P1}')
            for h in [P1,'post-bkl2x1']:
                go(pg,h,3200)
                H=pg.evaluate("(()=>{const e=document.querySelector('.ppcarw'),i=document.querySelector('.ppslide');return [e?Math.round(e.getBoundingClientRect().height):null,i?Math.round(i.getBoundingClientRect().width):null,document.querySelector('.ppR').classList.contains('ppfit')]})()")
                chk(H[0] and H[0]>=200 and H[1]>=200,f'{tag} {h}: listing photo shows {H}')
                if not phone:chk(H[2],f'{tag} {h}: desktop keeps the side-by-side fit')
                if SH and phone:pg.screenshot(path=f"/tmp/ks/d15s_{h}_{tag.replace(' ','_')}.png")
            if phone:
                pg.evaluate("document.querySelector('[data-pfbd],button,a')");go(pg,'search',2500)
                inp=pg.evaluate("(()=>{const i=document.querySelector('#app input[type=search],#app input[type=text]');if(!i)return null;i.focus();return i.id||i.className})()");pg.wait_for_timeout(300)
                D=pg.evaluate("(()=>{const b=document.getElementById('kbdone');return b&&[b.hidden,b.textContent.trim(),Math.round(innerWidth-b.getBoundingClientRect().right)]})()")
                chk(inp and D and not D[0] and D[1]=='Done',f'{tag}: focusing a text field shows Done {inp} {D}')
                if SH:pg.screenshot(path=f"/tmp/ks/d15s_kb_{tag.replace(' ','_')}.png")
                pg.tap('#kbdone');pg.wait_for_timeout(300)
                E=pg.evaluate("[document.activeElement&&document.activeElement.tagName,document.getElementById('kbdone').hidden]")
                chk(E[0]!='INPUT' and E[1],f'{tag}: Done closes the keyboard and hides {E}')
            else:
                chk(pg.evaluate("!document.getElementById('kbdone')"),f'{tag}: no Done button with a mouse')
            print('  errs',[e for e in errs if 'ERR_FAILED' not in e]);ctx.close()
    b.close()
print('ALL PASS' if ok else 'SOME FAIL')
