# Dec 20 FONT GUARD: no Space Grotesk on Baskets, All my stuff or any basket page (desktop and phone, light and dark).
# Only the hero banner h1 and the cover art (.hasdrw, svg) may use it. Run this after any change to these pages.
import sys,os;exec(open('/home/claude/cobrakind/tools/audit/buttons.py').read().split('out={}')[0])
JS=r"""(()=>{const R=[];document.querySelectorAll('#app *').forEach(e=>{if(e.closest('svg,.hasdrw')||e.matches('.clhead h1'))return;const t=[...e.childNodes].filter(n=>n.nodeType===3).map(n=>n.textContent).join('').trim();if(!t||!e.offsetWidth)return;if(/Grotesk/.test(getComputedStyle(e).fontFamily))R.push(e.tagName.toLowerCase()+'.'+(typeof e.className==='string'?e.className:'')+' «'+t.slice(0,24)+'»')});return R})()"""
F=[]
with sync_playwright() as pw:
    br=pw.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--no-sandbox'])
    for ph in (False,True):
        for lt in (True,False):
            ctx,pg,errs=page(br,ph,lt,INIT)
            if not ph:pg.set_viewport_size({'width':1290,'height':900})
            pg.goto(BASE+'#home');pg.wait_for_timeout(900)
            for h in ('#baskets','#basket-mystuff'):
                go(pg,h,2200);pg.wait_for_timeout(600);bad=pg.evaluate(JS)
                if bad:F.append((h,'phone' if ph else 'desk',bad[:6]))
            go(pg,'#baskets',2000);href=pg.evaluate("(document.querySelector('a[href^=\"#basket-\"]:not([href=\"#basket-mystuff\"])')||{}).getAttribute&&document.querySelector('a[href^=\"#basket-\"]:not([href=\"#basket-mystuff\"])').getAttribute('href')")
            if href:
                go(pg,href,2200);bad=pg.evaluate(JS)
                if bad:F.append((href,'phone' if ph else 'desk',bad[:6]))
            ctx.close()
    br.close()
print('FAILS',len(F),F)
