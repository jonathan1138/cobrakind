# Dec 19 (JD): no view-only baskets. New basket offers Private / Sell a Lot (have) and My Wishlist / Post my Wants (want); your old
# showcases and shared wishlists read as private; other members' view-only baskets are gone (only for-sale / wanted ones show).
# Phone and desktop, light. Pictures /tmp/simp/nb_*.png
import sys,os,json;exec(open('/home/claude/cobrakind/tools/audit/buttons.py').read().split('out={}')[0])
F=0
def chk(c,m):
    global F
    if not c:F+=1;print('  FAIL',m)
EXTRA=";try{const C=JSON.parse(localStorage.getItem('ck-colls'));C.push({id:'sh1',name:'Old showcase',desc:'',side:'have',vis:'show',created:9,items:[{ref:'g:snes:431',cond:'Loose',note:'',photos:[],added:1}]});localStorage.setItem('ck-colls',JSON.stringify(C))}catch(e){}"
with sync_playwright() as pw:
    br=pw.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--no-sandbox'])
    for ph in (True,False):
        tag='p' if ph else 'd';ctx,pg,errs=page(br,ph,True,INIT+EXTRA);gfonts.use(pg)
        if not ph:pg.set_viewport_size({'width':1227,'height':900})
        pg.goto(BASE+'#home');pg.wait_for_timeout(900);go(pg,'#baskets',3000)
        pg.evaluate("document.querySelector('#app [data-newcoll]').click()");pg.wait_for_timeout(900)
        pg.evaluate("document.querySelector('#intm [data-ns=have]').click()");pg.wait_for_timeout(400)
        hv=pg.evaluate("[...document.querySelectorAll('#ncvis button')].map(b=>b.querySelector('b').textContent)")
        pg.screenshot(path=f'/tmp/simp/nb_{tag}_have.png')
        pg.evaluate("document.querySelector('#intm [data-ns=want]').click()");pg.wait_for_timeout(400)
        wv=pg.evaluate("[...document.querySelectorAll('#ncvis button')].map(b=>b.querySelector('b').textContent)")
        sides=pg.evaluate("[...document.querySelectorAll('#intm [data-ns] small')].map(s=>s.textContent)")
        pg.screenshot(path=f'/tmp/simp/nb_{tag}_want.png')
        print(tag,hv,wv,sides);chk(hv==['Private','Sell a Lot'] and wv==['My Wishlist','Post my Wants'],f'{tag} options')
        pg.keyboard.press('Escape');go(pg,'#basket-sh1',3000)
        k=pg.evaluate("(()=>{const t=document.querySelector('#app');return /Showcase|On display/.test(t.innerText)})()");chk(not k,f'{tag} old showcase still says Showcase')
        go(pg,'#baskets',3000);txt=pg.evaluate("document.querySelector('#app').innerText")
        chk('Showcase' not in txt and 'Not for sale' not in txt,f'{tag} baskets page shows showcases')
        e=[x for x in errs if 'ERR_FAILED' not in x];chk(not e,f'{tag} errors {e[:2]}');ctx.close()
    br.close()
print('FAILS',F)
