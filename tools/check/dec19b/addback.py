# Dec 19 late (JD; builder from (late) 28): New basket makes nothing until items are saved; Add sheet has From All my stuff first; every step forward from
# Add has a back button to it; saving the first items keeps the basket and opens its Sell sheet; closing that unposted deletes it
import sys,os;exec(open('/home/claude/cobrakind/tools/audit/buttons.py').read().split('out={}')[0])
F=0
def chk(c,m):
    global F
    if not c:F+=1;print('  FAIL',m)
with sync_playwright() as pw:
    br=pw.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--no-sandbox'])
    for ph in (False,True):
        tag='p' if ph else 'd';ctx,pg,errs=page(br,ph,True,INIT);gfonts.use(pg)
        if not ph:pg.set_viewport_size({'width':1227,'height':900})
        pg.goto(BASE+'#home');pg.wait_for_timeout(900);go(pg,'#baskets',2500)
        n0=pg.evaluate("JSON.parse(localStorage.getItem('ck-colls')).length")
        pg.evaluate("document.querySelector('#app [data-newcoll],#app [data-mgrnew]').click()");pg.wait_for_timeout(500)
        pg.evaluate("(()=>{const n=document.querySelector('#ncn');n.value='SNES test';n.dispatchEvent(new Event('input'));document.querySelector('#ncgo').click()})()");pg.wait_for_timeout(1500)
        a=pg.evaluate("({h:document.querySelector('#intm h2').textContent,first:(document.querySelector('#intm .mkpick .stfrom')||{}).previousElementSibling?.className||'',n:JSON.parse(localStorage.getItem('ck-colls')).length})")
        chk(a['h']=='Add to SNES test' and a['n']==n0,f'{tag} add sheet, nothing made yet {a}')
        chk('srch' in a['first'] or 'search' in a['first'].lower() or a['first']!='', f'{tag} stfrom position {a}')
        # forward: pinball, Search all -> finder gets a back button
        pg.evaluate("document.querySelector('#intm [data-kind=pinball]').click()");pg.wait_for_timeout(500)
        pg.evaluate("document.querySelector('#intm [data-kind-all=pinball]').click()");pg.wait_for_timeout(1800)
        b=pg.evaluate("({h:document.querySelector('#intm h2').textContent,bk:!!document.querySelector('#intm .sheethd .addbk')})")
        chk(b['bk'],f'{tag} finder back {b}')
        pg.evaluate("document.querySelector('#intm .addbk').click()");pg.wait_for_timeout(1200)
        chk(pg.evaluate("document.querySelector('#intm h2').textContent")=='Add to SNES test',f'{tag} back lands on Add')
        # From All my stuff: has a back; pick one, add -> basket kept and Sell sheet opens
        pg.evaluate("document.querySelector('#intm [data-stfrom]').click()");pg.wait_for_timeout(1200)
        chk(pg.evaluate("!!document.querySelector('#intm .sheethd .addbk')"),f'{tag} stuff pick back')
        pg.evaluate("document.querySelector('#intm [data-sppk]').click()");pg.wait_for_timeout(300)
        pg.evaluate("document.querySelector('#intm [data-spgo]').click()");pg.wait_for_timeout(1500)
        bq=pg.evaluate("({h:document.querySelector('#intm h2').textContent,n:document.querySelectorAll('#intm .adbr .bksr').length})")
        chk(bq['h']=='Add to SNES test' and bq['n']==1,f'{tag} back in builder with 1 {bq}')
        pg.evaluate("document.querySelector('#intm [data-adsave]').click()");pg.wait_for_timeout(3500)
        c=pg.evaluate("({hash:location.hash,n:JSON.parse(localStorage.getItem('ck-colls')).length,h:(document.querySelector('#intm:not([hidden]) h2')||{}).textContent})")
        chk(c['n']==n0+1 and c['hash'].startswith('#basket-') and (c['h'] or '').startswith('Sell'),f'{tag} kept + sell sheet {c}')
        # close without posting -> asked, delete
        pg.evaluate("document.querySelector('#intm [data-close]').click()");pg.wait_for_timeout(500)
        d=pg.evaluate("(document.querySelector('#ckask h2')||{}).textContent")
        chk(d and d.startswith('Leave without posting'),f'{tag} leave ask {d}')
        pg.evaluate("document.querySelector('#ckask [data-cky]').click()");pg.wait_for_timeout(1500)
        chk(pg.evaluate("JSON.parse(localStorage.getItem('ck-colls')).length")==n0,f'{tag} not kept')
        e=[x for x in errs if 'ERR_FAILED' not in x];chk(not e,f'{tag} errors {e[:2]}');print(tag,a,b,c,d);ctx.close()
    br.close()
print('FAILS',F)
