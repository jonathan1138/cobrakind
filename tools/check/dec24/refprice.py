# (totals are shown rounded to $10)
# Dec 24: Set Ref Price in All my stuff: value, total and the Baskets card use it, market's value stays everywhere else, Use Market Price undoes it
exec(open('/home/claude/cobrakind/tools/audit/buttons.py').read().split('out={}')[0])
import re
F=[];num=lambda t:int(re.sub(r'[^\d]','',t.split('.')[0] or '0') or 0)
with sync_playwright() as pw:
    br=pw.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--no-sandbox'])
    for ph in (True,False):
        ctx,pg,errs=page(br,ph,not ph,INIT);pg.goto(BASE+'#basket-mystuff');pg.wait_for_timeout(2500)
        hit=pg.tap if ph else pg.click;P='/tmp/ck_ref%d'%ph
        row='.pfr[data-k="3"]' if ph else '.pftrow[data-k="3"]';V=row+(' .pfrvb' if ph else ' .pftv')
        tot=lambda:num(pg.evaluate("document.querySelector('.pftot').textContent"));val=lambda:num(pg.evaluate("s=>document.querySelector(s+'>b').textContent",V))
        t0,v0=tot(),val()
        if ph:pg.evaluate("s=>document.querySelector(s).scrollIntoView({block:'center'})",V);pg.wait_for_timeout(500)
        hit(V);pg.wait_for_timeout(500);pg.screenshot(path=P+'a.png')
        if pg.evaluate("document.querySelector('#pd-h').textContent+document.querySelector('#pdin').value")!='Set Ref Price':F.append(('sheet',ph))
        pg.fill('#pdin','500');pg.wait_for_timeout(200);pg.screenshot(path=P+'b.png');hit('#pdgo');pg.wait_for_timeout(1200)
        if val()!=500 or abs(tot()-(t0-v0+500))>10 or not pg.query_selector(row+' .pfmr'):F.append(('set',ph,val(),tot(),t0,v0))
        pg.screenshot(path=P+'c.png')
        if ph:
            pg.evaluate("s=>document.querySelector(s+' .pft2,'+s+' .pfart').click()",row);pg.wait_for_timeout(700);pg.screenshot(path=P+'d.png')
            d=pg.evaluate("(document.querySelector('[data-dtrp]')||{}).textContent");pg.evaluate("(document.querySelector('#intm [data-close]')||{click(){}}).click()")
            if d is not None and '$500' not in d:F.append(('detail',d))
            print('detail',d)
        else:
            pg.evaluate("s=>document.querySelector(s+' .pfm summary').click()",row);pg.wait_for_timeout(400);pg.screenshot(path=P+'d.png')
            if '$500' not in (pg.evaluate("s=>(document.querySelector(s+' .bxmenu [data-pfref]')||{}).textContent||''",row)):F.append('menu')
        go(pg,'#baskets',2500);c=num(pg.evaluate("document.querySelector('.bka2n,.bkhcv b').textContent"))
        if abs(c-(t0-v0+500))>10:F.append(('card',ph,c))
        lot=pg.evaluate("[...document.querySelectorAll('.bkr2v,.bmcards .bmc b')].map(e=>e.textContent).join(' ')");go(pg,'#coll-lot1',2000)
        if '$500' in pg.evaluate("document.querySelector('.pfh')?.innerText||''"):F.append(('leaks into the lot',ph))
        go(pg,'#basket-mystuff',2200);pg.evaluate("s=>document.querySelector(s).click()",V);pg.wait_for_timeout(400);hit('[data-pdclr]');pg.wait_for_timeout(1200)
        if (val(),tot())!=(v0,t0) or pg.query_selector('.pfmr'):F.append(('undo',ph,val(),tot()))
        F+=[e for e in errs if 'PAGEERR' in e];ctx.close()
print('FAILS',len(F),F)
