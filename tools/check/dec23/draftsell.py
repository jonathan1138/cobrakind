# (JD, Dec 23 16:57) selling from All my stuff: the swipe has Listing (edit the draft); Sell on a draft nobody reviewed opens
# Review your listing first, then the Sell sheet (which has Edit listing); once reviewed, Sell goes straight to the Sell sheet.
import sys,os;exec(open('/home/claude/cobrakind/tools/audit/buttons.py').read().split('out={}')[0])
F=[]
def chk(c,m):
    if not c:F.append(m);print('  FAIL',m)
with sync_playwright() as pw:
    br=pw.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--no-sandbox'])
    for light in (False,True):
        ctx,pg,errs=page(br,True,light,INIT);gfonts.use(pg)
        pg.goto(BASE+'#home');pg.wait_for_timeout(900);go(pg,'#basket-mystuff',3000)
        sw=pg.evaluate("[...document.querySelector('#app .pfr .pfra').children].map(x=>x.textContent.trim())");print('swipe',sw)
        chk(sw==['Photo','Price','Listing','Sell','Remove'],('swipe',sw))
        pg.evaluate("document.querySelector('#app .pfr [data-pfsell]').click()");pg.wait_for_timeout(1500)
        h=pg.evaluate("[(document.querySelector('#intm h2')||{}).textContent,(document.querySelector('#intm [data-drgo]')||{}).textContent]");print(' first sell',h)
        chk(h==['Review your listing','Save and continue'],('review',h))
        pg.fill('#dren','Clean copy')
        pg.evaluate("document.querySelector('#intm [data-drgo]').click()");pg.wait_for_timeout(1200)
        h2=pg.evaluate("[(document.querySelector('#intm .sheet.issell h2')||{}).textContent,!!document.querySelector('#intm [data-bkpedit]')]");print(' then',h2)
        chk(h2[0] and h2[0].startswith('Sell') and h2[1],('sell sheet',h2))
        pg.screenshot(path=f"/tmp/ds_{'l' if light else 'd'}.png")
        pg.evaluate("document.querySelector('#intm [data-go]').click()");pg.wait_for_timeout(2500)
        sw2=pg.evaluate("[...document.querySelector('#app .pfr .pfra').children].map(x=>x.textContent.trim())");print(' after list',sw2)
        chk('Unlist' in sw2,('unlist',sw2))
        # unlist, then sell again: straight to the Sell sheet
        pg.evaluate("document.querySelector('#app .pfr [data-pfsell]').click()");pg.wait_for_timeout(1200)
        pg.evaluate("document.querySelector('#ckask [data-cky]').click()");pg.wait_for_timeout(2500)
        pg.evaluate("document.querySelector('#app .pfr [data-pfsell]').click()");pg.wait_for_timeout(1500)
        h3=pg.evaluate("(document.querySelector('#intm .sheet.issell h2')||document.querySelector('#intm h2')||{}).textContent");print(' quick sell',h3)
        chk(h3 and h3.startswith('Sell'),('quick',h3))
        e=[x for x in errs if 'ERR_FAILED' not in x];chk(not e,('errs',e[:2]));ctx.close()
print('FAILS',len(F),F)
