# Dec 20: adding to a basket: after Add you land back on the same market list (Arcade machines), with the item in the tray; Back from an item returns to the finder with its search
import sys,os;exec(open('/home/claude/cobrakind/tools/audit/buttons.py').read().split('out={}')[0])
F=[]
with sync_playwright() as pw:
    br=pw.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--no-sandbox'])
    for ph in (False,True):
        ctx,pg,errs=page(br,ph,True,INIT)
        if not ph:pg.set_viewport_size({'width':1290,'height':900})
        pg.goto(BASE+'#home');pg.wait_for_timeout(900);go(pg,'#basket-lot1',2500)
        pg.evaluate("(document.querySelector('#app [data-bkadd],#app [data-pfadd],#app .bkadd,#app [data-stadd]')||{click(){}}).click()");pg.wait_for_timeout(1200)
        if not pg.evaluate("!!document.querySelector('#intm [data-kind=arcade]')"):
            pg.evaluate("[...document.querySelectorAll('#app button')].find(b=>/^＋?\\s*Add/.test(b.textContent.trim())).click()");pg.wait_for_timeout(1200)
        pg.evaluate("document.querySelector('#intm [data-kind=arcade]').click()");pg.wait_for_timeout(400)
        pg.evaluate("[...document.querySelectorAll('#intm [data-mk]')][2].click()");pg.wait_for_timeout(1800)
        q0=pg.evaluate("(document.querySelector('#fdq')||{}).value")
        pg.evaluate("(document.querySelector('#fdres [data-i],#fdres button,#fdres a')).click()");pg.wait_for_timeout(1500)
        pg.evaluate("document.querySelector('[data-asback]').click()");pg.wait_for_timeout(1800)
        qb=pg.evaluate("(document.querySelector('#fdq')||{}).value")
        pg.evaluate("(document.querySelector('#fdres [data-i],#fdres button,#fdres a')).click()");pg.wait_for_timeout(1500)
        pg.evaluate("document.querySelector('#asgo').click()");pg.wait_for_timeout(1800)
        v=pg.evaluate("[(document.querySelector('#mkright .mkph span')||{}).textContent,document.querySelectorAll('#intm .adbr .bksr').length]")
        print('ph' if ph else 'd','finder q',q0,'after back',qb,'after add',v)
        if not q0 or qb!=q0 or v[0]!='Arcade machines' or v[1]!=1:F.append((ph,q0,qb,v))
        print('errs',[e for e in errs if 'ERR_FAILED' not in e][:3]);ctx.close()
    br.close()
print('FAILS',len(F),F)
