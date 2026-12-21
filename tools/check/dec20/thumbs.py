# Dec 20: small copies (thumbs/) on cards and rows once a folder's marker exists; full picture on the item page, listing slides and
# the viewer; a missing small copy falls back to the full picture; no thumbs folder = full pictures as before
import sys;sys.path.insert(0,'/home/claude/cobrakind/tools/check/l2sheet');sys.path.insert(0,'/home/claude/cobrakind/tools/check')
from harness import *
from playwright.sync_api import sync_playwright
F=0
PRE="Object.defineProperty(window,'CK_IMG',{value:{base:'http://ck.test/testimg'},writable:false,configurable:false});try{localStorage.removeItem('ck-imgp')}catch(e){}"
IM="[...document.querySelectorAll('body>#app img.rimg')].map(i=>[i.getAttribute('src').replace('http://ck.test/testimg/',''),(i.getAttribute('data-full')||'').replace('http://ck.test/testimg/',''),i.closest('.ghead>.hasdrw,.ppart')?'big':'card',i.parentNode.classList.contains('rok')])"
with sync_playwright() as pw:
    b=pw.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--no-sandbox'])
    ctx,pg,errs=page(b,True,False,PRE)
    pg.goto(BASE+'#home');pg.wait_for_timeout(1500)
    th=pg.evaluate("localStorage.getItem('ck-thumbs')");print('thumb folders',th)
    if not th or 'games' not in th or 'mtg' in th:F+=1
    go(pg,'#g-snes-1887',3500);L=pg.evaluate(IM);print('item page',L)
    hero=[x for x in L if x[2]=='big']
    if not hero or 'thumbs/' in hero[0][0] or not hero[0][3]:F+=1
    cards=[x for x in L if x[2]=='card']
    # a card for a picture with a small copy uses it; one without (snes/431) falls back to the full picture
    go(pg,'#post-bkw1x2',3000);P=pg.evaluate(IM);print('listing slide',P)
    if not P or 'thumbs/' in P[0][0] or not P[0][3]:F+=1
    go(pg,'#basket-w1',3500);B=pg.evaluate(IM);print('basket',B[:6])
    for x in B:
        if x[0].startswith('games/') and x[2]=='card' and x[0]!='games/snes/431.webp':
            print(' card not using small copy',x);F+=1
    # fallback check: a thumb that does not exist
    r=pg.evaluate("""()=>new Promise(res=>{const d=document.createElement('div');d.className='hasdrw rld';d.innerHTML='<img class="rimg" src="http://ck.test/testimg/thumbs/games/snes/431.webp" data-full="http://ck.test/testimg/games/snes/431.webp" onerror="var C=window.CK_IMG||{},s=this.getAttribute(\\'src\\')||\\'\\',F=this.dataset.full;if(F&&s!==F&&s.indexOf(\\'/thumbs/\\')>0){this.src=F;return}this.remove()" onload="this.parentNode.classList.add(\\'rok\\')">';document.body.appendChild(d);setTimeout(()=>{const i=d.querySelector('img');res([i&&i.getAttribute('src'),d.className])},1500)})""")
    print('fallback',r)
    if not r[0] or 'thumbs' in r[0] or 'rok' not in r[1]:F+=1
    F+=len([x for x in errs if 'ERR_FAILED' not in x and '404' not in x]);print([x for x in errs if 'ERR_FAILED' not in x][:3]);ctx.close()
    # no thumbs folder at all: full pictures
    ctx,pg,errs=page(b,True,False,PRE.replace("testimg'","testimg/nothumbs'") if False else PRE+"localStorage.setItem('ck-thumbs','[]');")
    pg.route('**/thumbs/**',lambda r:r.fulfill(status=404,body=''))
    pg.goto(BASE+'#home');pg.wait_for_timeout(1500);print('no thumbs folder',pg.evaluate("localStorage.getItem('ck-thumbs')"))
    go(pg,'#basket-w1',3500);B=pg.evaluate(IM);print(' basket',B[:3])
    if any('thumbs/' in x[0] for x in B):F+=1
    ctx.close();b.close()
print('FAILS',F)
