# JD Dec 15: desktop pull-up cards are reverted to off by default, with a switch in the ☰ menu that turns them on; phones always on.
import sys,json;sys.path.insert(0,'/home/claude/cobrakind/tools/check/l2sheet');sys.path.insert(0,'/home/claude/cobrakind/tools/check')
from harness import *
from playwright.sync_api import sync_playwright
I=lambda r:{'ref':r,'cond':'Excellent','note':'','photos':[],'added':1}
colls=[{'id':'mystuff','name':'All my stuff','desc':'','side':'have','vis':'private','created':1,'all':1,'items':[I(r) for r in ['pm:1062','pm:829','g:snes:1674','g:nes:334']]}]
import time
now=int(time.time()*1000)
watch=[{'ref':r,'c':1,'e':0,'at':now-k*1000,'t':''} for k,r in enumerate(['pm:1062','pm:829','pm:852','g:snes:1674','g:nes:334','g:snes:1671'])]
INIT="try{localStorage.setItem('ck-watch',"+json.dumps(json.dumps(watch))+");localStorage.setItem('ck-colls',%s);if(!sessionStorage.getItem('d15v')){localStorage.removeItem('ck-deskcards');sessionStorage.setItem('d15v','1')}}catch(e){}"%json.dumps(json.dumps(colls))
ok=True
def chk(c,m):
    global ok
    print(('PASS ' if c else 'FAIL ')+m);ok=ok and c
SHEET="(()=>{const s=document.querySelector('.pfw>.pfh');return s?[s.classList.contains('mppin'),getComputedStyle(s).gridColumnStart,document.documentElement.classList.contains('deskcards')]:null})()"
with sync_playwright() as pw:
    b=pw.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--no-sandbox'])
    ctx,pg,errs=page(b,False,False,INIT);pg.set_viewport_size({'width':1280,'height':800})
    pg.goto(BASE+'#basket-mystuff');pg.wait_for_timeout(3500)
    R=pg.evaluate(SHEET);chk(R and not R[0] and R[1]!='1' and not R[2] or (R and not R[0] and not R[2]),f'desktop, default: Holdings is a plain section beside performance, not pinned {R}')
    pg.goto(BASE+'#watchlist');pg.wait_for_timeout(3000);chk(pg.evaluate("!document.querySelector('.pugw')"),'desktop, default: Watchlist has no sheet')
    pg.click('#hamb');pg.wait_for_timeout(800)
    sw=pg.evaluate("(()=>{const b=document.querySelector('[data-deskcards-sw]');return b&&[b.getAttribute('aria-checked'),getComputedStyle(b).display,b.innerText.trim()]})()")
    chk(sw and sw[0]=='false' and sw[1]!='none' and 'Pull-up cards on desktop' in sw[2],f'the ☰ menu has the switch, off {sw}')
    pg.evaluate("document.querySelector('[data-deskcards-sw]').click()");pg.wait_for_timeout(2500)
    chk(pg.evaluate("localStorage.getItem('ck-deskcards')==='1'&&document.documentElement.classList.contains('deskcards')"),'switching it on is remembered')
    try:pg.keyboard.press('Escape')
    except Exception:pass
    pg.goto(BASE+'#watchlist');pg.wait_for_timeout(3000);chk(pg.evaluate("!!document.querySelector('.pugw>.pfh.pug.mppin')"),'switched on: Watchlist is a pull-up card')
    pg.goto(BASE+'#basket-mystuff');pg.wait_for_timeout(3500);R=pg.evaluate(SHEET);chk(R and R[0] and R[2],f'switched on: Holdings pins {R}')
    pg.evaluate("localStorage.setItem('ck-deskcards','0')");pg.reload();pg.wait_for_timeout(3500);R=pg.evaluate(SHEET);chk(R and not R[0] and not R[2],f'switched off again: back to plain {R}')
    print('  errs',[e for e in errs if 'ERR_FAILED' not in e]);ctx.close()
    ctx,pg,errs=page(b,True,False,INIT);pg.goto(BASE+'#watchlist');pg.wait_for_timeout(3000)
    chk(pg.evaluate("!!document.querySelector('.pugw>.pfh.pug')"),'phone: cards always on')
    pg.click('#hamb');pg.wait_for_timeout(900)
    chk(pg.evaluate("(()=>{const b=document.querySelector('[data-deskcards-sw]');return !b||getComputedStyle(b).display==='none'})()"),'phone: the desktop switch is hidden')
    print('  errs',[e for e in errs if 'ERR_FAILED' not in e]);b.close()
print('ALL PASS' if ok else 'SOME FAIL')
