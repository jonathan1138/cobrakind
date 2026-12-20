# Dec 19 evening (JD's refactor): baskets are lots for sale and want lists only, always posted; no Copy / Copy or move; Sell some
# from All my stuff picks items into a new lot or one of yours; no board on baskets; each All my stuff item Public/Private (Public
# by default) and the public ones show as "My collection" (#me-mycoll) and on members' profiles (Collection tab), grouped by market,
# with one message board; saved baskets show with saved listings; How baskets work on Baskets and the home page.
import sys,os;exec(open('/home/claude/cobrakind/tools/audit/buttons.py').read().split('out={}')[0])
F=0
def chk(c,m):
    global F
    if not c:F+=1;print('  FAIL',m)
with sync_playwright() as pw:
    br=pw.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--no-sandbox'])
    for ph in (False,True):
        tag='p' if ph else 'd';ctx,pg,errs=page(br,ph,True,INIT+";try{localStorage.setItem('ck-bksaved',JSON.stringify(['b1']))}catch(e){}");gfonts.use(pg)
        if not ph:pg.set_viewport_size({'width':1227,'height':900})
        pg.goto(BASE+'#home');pg.wait_for_timeout(900)
        go(pg,'#baskets',3000);chk(not pg.evaluate("!!document.querySelector('#app .bkhow3')"),f'{tag} baskets no how3')
        go(pg,'#welcome',3000);chk(pg.evaluate("!!document.querySelector('#app .hmcm')"),f'{tag} home collection section')
        go(pg,'#basket-mystuff',3200)
        c=pg.evaluate("({copy:document.querySelectorAll('#app [data-bkcm],#app [data-pfcopy]').length,board:document.querySelectorAll('#app .cboard').length,pub:document.querySelectorAll('#app [data-pfpub]').length})")
        chk(c['copy']==0 and c['board']==0 and c['pub']>0,f'{tag} stuff {c}')
        pg.evaluate("document.querySelector('#app [data-bkcm2]').click()");pg.wait_for_timeout(1200)
        sh=pg.evaluate("({h:(document.querySelector('#intm h2')||{}).textContent,nw:(document.querySelector('#intm .cmto .nw')||{}).textContent})");chk(sh['h']=='Sell some' and 'New lot' in (sh['nw'] or ''),f'{tag} sell some {sh}')
        pg.keyboard.press('Escape');pg.evaluate("document.querySelector('#intm').hidden=true")
        pg.evaluate("document.querySelector('#app [data-pfpub]').click()");pg.wait_for_timeout(500)
        go(pg,'#me-mycoll',3000);m=pg.evaluate("({rows:document.querySelectorAll('#app .pccard .pcrow').length,board:!!document.querySelector('#app .cboard'),groups:document.querySelectorAll('#app .pccard .mkg').length})")
        chk(m['rows']==3 and m['board'] and m['groups']>=1,f'{tag} my collection {m}')
        go(pg,'#u-ava-r',3000);pg.evaluate("document.querySelector('#app [data-mt=colls]').click()");pg.wait_for_timeout(2500)
        u=pg.evaluate("({rows:document.querySelectorAll('#app .pccard .pcrow').length,board:!!document.querySelector('#app .cboard')})");chk(u['rows']>0 and u['board'],f'{tag} member {u}')
        go(pg,'#basket-b1',3000);chk(pg.evaluate("document.querySelectorAll('#app .cboard').length")==0,f'{tag} b1 board')
        go(pg,'#me-saved',3000);chk(pg.evaluate("!!document.querySelector('#app [data-unsavebk]')"),f'{tag} saved basket')
        pg.evaluate("document.querySelector('#app .pnav,body')");go(pg,'#baskets',2500);pg.evaluate("(()=>{const b=document.querySelector('#app [data-newcoll],#app [data-mgrnew]');b&&b.click()})()");pg.wait_for_timeout(800)
        chk(pg.evaluate("document.querySelector('#ncvis')&&document.querySelector('#ncvis').hidden"),f'{tag} new basket choice hidden')
        print(tag,c,sh,m,u)
        e=[x for x in errs if 'ERR_FAILED' not in x];chk(not e,f'{tag} errors {e[:2]}');ctx.close()
    br.close()
print('FAILS',F)
