# (Dec 21) CKLZ lazy pictures: count picture downloads per page (fewer than before), check pictures on screen do arrive, and that a
# sideways row and a scrolled list fetch their pictures as they come into view. Usage: python3 lazyimg.py
import time
exec(open('/tmp/bk/bx.py').read().split('\nwith sync_playwright()')[0])
R=[]
with sync_playwright() as pw:
    b=pw.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--no-sandbox'])
    ctx,pg,errs=page(b,True,False,SEED+';'+IMG+W)
    pg.on('request',lambda r:R.append(r.url) if '/testimg/' in r.url or 'scryfall' in r.url or 'tcgdex' in r.url else None)
    pg.goto(BASE+'#home');pg.wait_for_timeout(2500)
    def cnt(lbl,act,wait=3000):
        R.clear();act();pg.wait_for_timeout(wait)
        on=pg.evaluate("""()=>{const L=[...document.querySelectorAll('body>#app img.rimg')].filter(i=>{const r=i.getBoundingClientRect();return r.width>8&&r.bottom>60&&r.top<innerHeight-70&&r.right>0&&r.left<innerWidth});return [L.length,L.filter(i=>i.complete&&i.naturalWidth>0).length,document.querySelectorAll('body>#app img.rimg').length,document.querySelectorAll('body>#app img.rimg[data-src]').length]}""")
        print(f'{lbl:26} downloads {len(R):4}   on screen {on[0]:3} loaded {on[1]:3}   in page {on[2]:4} waiting {on[3]:4}',window.CKLZ.stats() if False else pg.evaluate("window.CKLZ?CKLZ.stats():null"))
        return on
    cnt('Home',lambda:None)
    cnt('Markets',lambda:pg.evaluate("location.hash='#m-items'"))
    cnt('Retro games (Recent)',lambda:pg.evaluate("location.hash='#games'"),4500)
    cnt(' swipe a Recent row',lambda:pg.evaluate("()=>{const s=document.querySelector('body>#app .bkexsc,body>#app .mprec .bkexr');const t=document.querySelector('body>#app .mprecm .bkexsc')||s;if(t){t.scrollIntoView({block:'center'});t.scrollLeft=900}}"))
    cnt('Trends',lambda:pg.evaluate("[...document.querySelectorAll('.mptabs .pill')].find(x=>x.textContent.trim()==='Trends').click()"))
    cnt(' scroll Trends list',lambda:pg.evaluate("()=>{const h=[...document.querySelectorAll('body>#app .mp-st .hrow')];h[Math.min(9,h.length-1)].scrollIntoView({block:'center'})}"))
    cnt('Baskets',lambda:pg.evaluate("location.hash='#baskets'"),4500)
    cnt(' scroll to explore rows',lambda:pg.evaluate("()=>{const e=document.querySelector('body>#app .bkex');e&&e.scrollIntoView({block:'start'})}"))
    cnt('All my stuff',lambda:pg.evaluate("location.hash='#basket-mystuff'"))
    cnt('Magic market',lambda:pg.evaluate("location.hash='#mtg'"),4500)
    print(errs[:3]);ctx.close();b.close()
