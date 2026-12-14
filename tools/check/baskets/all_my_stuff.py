"""All my stuff: every member has it, it fills from have baskets, trades pull from it, deals done take out what you gave and add what you got.
   python3 tools/check/baskets/all_my_stuff.py [light]   (screenshots to /tmp/ks/st_*.png)"""
import sys,json;sys.path.insert(0,'/home/claude/cobrakind/tools/check/l2sheet')
from harness import *
from playwright.sync_api import sync_playwright
LT='light' in sys.argv;PH=True;tag='l' if LT else 'k'
colls=[{'id':'shelf','name':'SNES shelf','desc':'','side':'have','vis':'show','created':1,'items':[{'ref':r,'cond':'Complete in box','note':'','photos':[],'added':1} for r in ['g:snes:1674','g:snes:1671','g:snes:1887','g:snes:340','hw:snes:0']]}]
EMPTY="try{localStorage.setItem('ck-agg','[\"m:items\"]');localStorage.removeItem('ck-colls');localStorage.removeItem('ck-trades')}catch(e){}"
FULL="try{localStorage.setItem('ck-agg','[\"m:items\"]');localStorage.setItem('ck-colls',%s);localStorage.removeItem('ck-trades')}catch(e){}"%json.dumps(json.dumps(colls))
CO="JSON.parse(localStorage.getItem('ck-colls')).map(c=>c.id+':'+c.items.map(i=>i.sold?'x':'o').join('')).join(' ')"
with sync_playwright() as pw:
    b=pw.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--no-sandbox'])
    ctx,pg,errs=page(b,PH,LT,EMPTY)
    def tap(sel,wait=900):
        el=pg.locator(sel).first;el.scroll_into_view_if_needed();el.tap();pg.wait_for_timeout(wait)
    pg.goto(BASE+'#home');pg.wait_for_timeout(1500)
    go(pg,'#collections',2000);pg.screenshot(path='/tmp/ks/st_%s_empty.png'%tag);print('empty colls',pg.evaluate(CO),'| callout',pg.evaluate("(document.querySelector('.stcall')||{}).innerText"))
    go(pg,'#m-aggregator',3000);go(pg,'#post-16vl4ci',2500);tap('.ppdock .btn',900);tap('.kindsw [data-kind=trade]',1500)
    pg.screenshot(path='/tmp/ks/st_%s_trempty.png'%tag);print('nudge',pg.evaluate("(document.querySelector('.stnudge')||{}).innerText"))
    ctx.close()
    ctx,pg,errs2=page(b,PH,LT,FULL);errs+=errs2
    pg.goto(BASE+'#home');pg.wait_for_timeout(1500)
    go(pg,'#collections',2000);print('seeded',pg.evaluate(CO));pg.screenshot(path='/tmp/ks/st_%s_list.png'%tag)
    go(pg,'#coll-mystuff',2000);pg.screenshot(path='/tmp/ks/st_%s_page.png'%tag);print("page",pg.evaluate("(document.querySelector(\".w h1,.w h2\")||{}).innerText"),'| delete?',pg.locator('[data-delcoll]').count())
    tap('[data-bkcm]',1200);pg.locator('[data-sppk]').nth(0).click();pg.wait_for_timeout(200);pg.locator('[data-sppk]').nth(1).click();pg.wait_for_timeout(200);tap('[data-cmt=new]',300)
    pg.screenshot(path='/tmp/ks/st_%s_split.png'%tag);tap('[data-cmgo]',900);pg.fill('#ncn','Best two');tap('#ncgo',1800)
    nid=pg.evaluate("location.hash").split('-')[1];print('after copy to new',nid,pg.evaluate(CO))
    go(pg,'#coll-shelf',1800);tap('[data-bkcm]',1200);tap('[data-cmm=move]',300);pg.locator('[data-sppk]').nth(4).click();pg.wait_for_timeout(200);tap('[data-cmt="%s"]'%nid,300)
    pg.screenshot(path='/tmp/ks/st_%s_move.png'%tag);print('go says',pg.locator('[data-cmgo]').inner_text());tap('[data-cmgo]',1500);print('after move',pg.evaluate(CO))
    go(pg,'#coll-mystuff',1800);pg.locator('.pfr .pfm summary').last.click();pg.wait_for_timeout(300);pg.locator('.pfm[open] [data-rmit], #intm .pfms [data-rmit]').first.click();pg.wait_for_timeout(700);print('ask',pg.evaluate("(document.querySelector('.ckask h2,.ckask b,[role=alertdialog] h2')||{}).innerText"))
    pg.locator('button',has_text='Remove everywhere').first.click();pg.wait_for_timeout(1200);print('after remove',pg.evaluate(CO))
    go(pg,'#m-aggregator',3000);go(pg,'#post-16vl4ci',2500);tap('.ppdock .btn',900);tap('.kindsw [data-kind=trade]',1500);tap('[data-trbk]',1200)
    pg.screenshot(path='/tmp/ks/st_%s_trpick.png'%tag)
    pg.locator('[data-trpk]').nth(0).click();pg.wait_for_timeout(300);tap('[data-trdone]',1200);tap('[data-trsend]',3000)
    t=json.loads(pg.evaluate("localStorage.getItem('ck-trades')"))[0];print('give src',[g.get('src') for g in t['give']],'get',[g.get('ref') for g in t['get']])
    for k in range(10):
        pg.wait_for_timeout(1500);t=json.loads(pg.evaluate("localStorage.getItem('ck-trades')"))[0]
        if t['status']!='pending':break
    go(pg,'#messages-%s'%t['thread'],1500)
    if pg.locator('.flow [data-trx^=\"acccnt\"]').count():tap('.flow [data-trx^=\"acccnt\"]',1500)
    if pg.locator('.flow [data-trx^=\"confirm\"]').count():tap('.flow [data-trx^=\"confirm\"]',1500)
    go(pg,'#messages-%s'%t['thread'],1500);tap('.flow [data-fds]',600);tap('.flow [data-fds]',600);tap('.flow a.fb.ok',1500)
    pg.locator('[role=radio]').nth(3).tap();pg.wait_for_timeout(200);tap('[data-ds="done"]',1500)
    print('after done',pg.evaluate(CO))
    print('stuff got',pg.evaluate("JSON.parse(localStorage.getItem('ck-colls')).find(c=>c.all).items.filter(i=>i.from==='trade').map(i=>i.ref+' / '+i.note)"))
    go(pg,'#coll-mystuff',2000);pg.screenshot(path='/tmp/ks/st_%s_after.png'%tag)
    print([e for e in errs+errs2 if "ERR_FAILED" not in e][:3])
