# Dec 19 late (JD): an All my stuff item's draft listing: menu rows (Edit Paid Price, Draft listing, Sell this one, Photos, Remove);
# draft page yellow note, Edit draft saves title/description, Sell it lists it (Posted in market chip, Take it off the market);
# a live lot's Cancel this basket deletes it and its listings; removing a lot's last item deletes the lot
import sys,os;exec(open('/home/claude/cobrakind/tools/audit/buttons.py').read().split('out={}')[0])
F=0
def chk(c,m):
    global F
    if not c:F+=1;print('  FAIL',m)
LS="JSON.parse(localStorage.getItem('ck-colls'))"
with sync_playwright() as pw:
    br=pw.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--no-sandbox'])
    for ph in (False,True):
        tag='p' if ph else 'd';ctx,pg,errs=page(br,ph,True,INIT);gfonts.use(pg)
        if not ph:pg.set_viewport_size({'width':1227,'height':900})
        pg.goto(BASE+'#home');pg.wait_for_timeout(900);go(pg,'#basket-mystuff',3000)
        m=pg.evaluate("[...document.querySelector('#app .pfr .bxmenu').children].map(x=>x.textContent.trim()).filter(Boolean)")
        chk(m==['Set Paid Price','Edit Listing (Draft)','Sell this one','Add photos','Remove'],f'{tag} menu {m}')
        h=pg.evaluate("document.querySelector('#app .pfr .bxmenu a.lst').getAttribute('href')");go(pg,h,3000)
        d=pg.evaluate("({rib:(document.querySelector('.pprib')||{}).textContent,y:!!document.querySelector('.ppbk2.drft'),b:[...document.querySelectorAll('.ppacts>.pa')].map(x=>x.textContent.trim())})")
        chk(d['rib']=='Your Draft' and d['y'] and d['b'][:2]==['Edit draft','Sell it'],f'{tag} draft page {d}')
        pg.evaluate("document.querySelector('#app [data-dredit]').click()");pg.wait_for_timeout(1500)
        pg.evaluate("(()=>{document.querySelector('#dret').value='Clean Gorgar, plays great';document.querySelector('#dren').value='Shopped in 2022.';document.querySelector('#intm [data-drgo]').click()})()");pg.wait_for_timeout(2500)
        t=pg.evaluate("[(document.querySelector('#app .ppltitle p')||{}).textContent,(document.querySelector('#app .ppdesc:not(.ppltitle) p')||{}).textContent]")
        chk(t[0]=='Clean Gorgar, plays great',f'{tag} title saved {t}')
        pg.evaluate("document.querySelector('#app .ppacts [data-pubkey]').click()");pg.wait_for_timeout(1200)
        pg.evaluate("document.querySelector('#intm [data-go]').click()");pg.wait_for_timeout(2500)
        l=pg.evaluate("[...document.querySelectorAll('.ppacts>.pa')].map(x=>x.textContent.trim())")
        chk('Take it off the market' in l,f'{tag} live {l}')
        go(pg,'#basket-mystuff',3000)
        c=pg.evaluate("({chip:!!document.querySelector('#app .pfr .pfposted'),m:[...document.querySelector('#app .pfr .bxmenu').children].map(x=>x.textContent.trim()).filter(Boolean)})")
        chk(c['chip'] and 'Take off the market' in c['m'] and 'Listing' in c['m'],f'{tag} stuff after sell {c}')
        # post lot1, then cancel it
        go(pg,'#basket-lot1',3000);pg.evaluate("document.querySelector('#app [data-bkgo]').click()");pg.wait_for_timeout(1200)
        pg.evaluate("document.querySelector('#intm [data-glgo]').click()");pg.wait_for_timeout(2500)
        cb=pg.evaluate("(document.querySelector('#app [data-bkpull]')||{}).textContent")
        chk(cb=='Cancel this basket',f'{tag} cancel button {cb}')
        pg.evaluate("document.querySelector('#app [data-bkpull]').click()");pg.wait_for_timeout(600)
        pg.evaluate("document.querySelector('#ckask [data-cky]').click()");pg.wait_for_timeout(2500)
        g=pg.evaluate(f"({{h:location.hash,ids:{LS}.map(c=>c.id)}})")
        chk(g['h']=='#baskets' and 'lot1' not in g['ids'],f'{tag} cancelled {g}')
        # last item of a lot: removing it deletes the lot
        go(pg,'#basket-wl1',3000)
        n=pg.evaluate("document.querySelectorAll('#app [data-rmit]').length")
        pg.evaluate("document.querySelector('#app [data-rmit]').click()");pg.wait_for_timeout(600)
        q=pg.evaluate("[(document.querySelector('#ckask h2')||{}).textContent,(document.querySelector('#ckask [data-ckn]')||document.querySelector('#ckask .fclear')||{}).textContent]")
        chk(q[0]=='That’s the last item',f'{tag} last item ask {q} n={n}')
        e=[x for x in errs if 'ERR_FAILED' not in x];chk(not e,f'{tag} errors {e[:2]}');print(tag,m,d,t,l,c,cb,g,q);ctx.close()
    br.close()
print('FAILS',F)
