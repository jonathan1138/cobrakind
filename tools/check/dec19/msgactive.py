# Dec 19 (JD): coming back to Messages, or tapping the Messages tab, always opens on Active. Switching tabs inside Messages still works.
import sys,os;exec(open('/home/claude/cobrakind/tools/audit/buttons.py').read().split('out={}')[0])
F=0
ON="[...document.querySelectorAll('#app .arcsw button')].filter(b=>b.classList.contains('on')).map(b=>b.textContent.replace(/\\d+/g,'').trim()).join()"
with sync_playwright() as pw:
    br=pw.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--no-sandbox'])
    for ph in (False,True):
        ctx,pg,errs=page(br,ph,True,INIT);gfonts.use(pg)
        if not ph:pg.set_viewport_size({'width':1227,'height':900})
        sel='#tabbar' if ph else '#dtabs'
        pg.goto(BASE+'#home');pg.wait_for_timeout(900);go(pg,'#messages',2500)
        pg.evaluate("[...document.querySelectorAll('#app .arcsw button')].find(b=>/Done/.test(b.textContent)).click()");pg.wait_for_timeout(900);a=pg.evaluate(ON)
        go(pg,'#games',2500);pg.evaluate(f"document.querySelector('{sel} [data-tab=messages]').click()");pg.wait_for_timeout(2500);b=pg.evaluate(ON)
        pg.evaluate("[...document.querySelectorAll('#app .arcsw button')].find(b=>/Archived/.test(b.textContent)).click()");pg.wait_for_timeout(900);c=pg.evaluate(ON)
        pg.evaluate(f"document.querySelector('{sel} [data-tab=messages]').click()");pg.wait_for_timeout(1500);d=pg.evaluate(ON)
        print('phone' if ph else 'desk','picked',a,'| back',b,'| picked',c,'| tab again',d)
        if a!='Done Deals' or b!='Active' or c!='Archived' or d!='Active':F+=1
        F+=len([e for e in errs if 'ERR_FAILED' not in e]);ctx.close()
    br.close()
print('FAILS',F)
